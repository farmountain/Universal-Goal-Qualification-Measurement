"""Fix-phase tests (plan engine-fix-proof2-plan-v0-1 §1, §4).

Fix 1 proof: replay proof run 1's exact G2 defect (I21, page
40dce9e895418191b80ff1cee50759ff) — rehearsal with generated traps
rejects the defective placement pre-write, accepts the corrected
start-of-body fallback. Heading fixture is the page's recorded heading
structure (verifier fetch, proof records); the defective substring
matcher is reproduced as a fixture, never re-run against Notion.

Fix 2 proof: blind no-regression re-derivation to a determinate
judgement from presentation data alone. Honest fixture caveat: proof
run 1 records do NOT contain exact baseline content for the 40 pages
(baseline was hashes/timestamps only — that was the defect), so this
proof uses a synthetic contracted set; proof run 1's G3 remains
inconclusive historically and is never re-decided.

Fix 3 proof: simulated access stop mid-verification, save + reload in
a fresh process, resume under the same recorded identity, verdict
entered, session count unchanged, blindness refusals both sides.

Fix 4 fixture: sweep parser never counts rate-limited/error/unavailable
responses as checked (proof run 1 sweep defect).
"""

import json
import os
import subprocess
import sys
import tempfile
import unittest

from ugqm_engine import (
    AmbiguityItem, BoundaryDeclaration, Contract, Criterion, Engine,
    ExecutionInterface, GoalTuple, PlannedAction, Status,
    VerificationHarness,
)
from ugqm_engine.boundary import NOTION_BLIND_SPOTS
from ugqm_engine.engine import TransitionRefused, ValidationFailed
from ugqm_engine.persist import load_engine, save_engine
from ugqm_engine.placement import (
    PlacementRule, check_placement_claim, generate_cases, parse_headings,
    rehearse_placement, resolve_placement,
)
from ugqm_engine.qualify import BaselineEntry, QualificationHarness
from ugqm_engine.store import AccessRefused
from ugqm_engine.sweep import classify_version_changes_response
from ugqm_engine.verify import derive_no_regression, presentation_hash

GOAL_RULE = PlacementRule(
    rule_id="glossary-link", anchor_text="Goal", anchor_level=2,
    match_mode="exact_heading", uniqueness="unique",
    fallback="start_of_body",
    description="immediately after unique Goal heading line; "
                "else start of body")

# Recorded heading structure of proof run 1 page
# 40dce9e895418191b80ff1cee50759ff ("6. Agentic AI evaluation metrics",
# verifier-fetches record). No "## Goal" heading exists on the page;
# "### 3.2 Goal Condition Accuracy" is a metric subsection.
I21_BODY = """# Learning Module — Session 6: Agentic AI Evaluation Metrics

## 1. Session objective: evaluate execution, not just answers

### Learning outcomes

## 2. Start with a task contract

### 2.1 Task contract

## 3. Task outcome metrics

### 3.1 Task Success Rate

### 3.2 Goal Condition Accuracy

Metric text.

### 3.3 Budget-constrained success
"""


def defective_substring_matcher(rule, body):
    """Proof run 1 executor matcher, reproduced as fixture: first
    heading line containing the target word as substring."""
    for level, text, _i in parse_headings(body):
        if rule.anchor_text in text:
            return {"kind": "anchor", "level": level, "heading": text}
    return {"kind": "fallback"}


def correct_placement(rule, body):
    resolved = resolve_placement(rule, body)
    if resolved["kind"] == "anchor":
        return {"kind": "anchor", "level": resolved["level"],
                "heading": resolved["heading"]}
    if resolved["kind"] == "ambiguous":
        return {"kind": "stop"}
    return {"kind": "fallback"}


def make_contract(cid="fix-proof", placement_rules=None,
                  baseline_content_spec=None):
    c = Contract(
        contract_id=cid, title="Fix proof contract",
        goal=GoalTuple("v", "b", "t", "m", "c", "e", "d"),
        criteria=[Criterion("G2", "links placed per rule",
                            "section placement check", "before/after"),
                  Criterion("G3", "no regression: removed lines zero, "
                            "properties unchanged",
                            "baseline content diff", "baseline + fetch")],
        ambiguities=[AmbiguityItem(
            "A1", "scope?", options=["a"], recommendation="a",
            clarity_check="load-bearing", resolution="a")],
        boundary=BoundaryDeclaration(
            universe="synthetic pages", adapter="notion",
            blind_spots=list(NOTION_BLIND_SPOTS)),
        placement_rules=placement_rules or [],
        baseline_content_spec=baseline_content_spec)
    for q in c.questions:
        q.answer = f"answer {q.qid}"
        q.evidence_citations = [f"ev-{q.qid}"]
    return c


def frozen_engine(contract):
    eng = Engine()
    c = eng.register(contract)
    eng.begin_qualification(c)
    eng.submit_gate1(c)
    eng.approve_gate1(c, approver="goal-giver")
    return eng, c


class Fix1PlacementTest(unittest.TestCase):
    def test_proof_run1_g2_defect_rejected_corrected_accepted(self):
        # Defective planned action as recorded (I21): anchor claimed
        # after '### 3.2 Goal Condition Accuracy'.
        defective_claim = {"kind": "anchor", "level": 3,
                           "heading": "3.2 Goal Condition Accuracy"}
        self.assertFalse(
            check_placement_claim(GOAL_RULE, I21_BODY, defective_claim))
        # Corrected action: start-of-body fallback (no Goal heading).
        self.assertTrue(check_placement_claim(
            GOAL_RULE, I21_BODY, {"kind": "fallback"}))
        self.assertEqual(resolve_placement(GOAL_RULE, I21_BODY)["kind"],
                         "fallback")

    def test_generated_traps_catch_defective_matcher(self):
        failures = rehearse_placement(GOAL_RULE, defective_substring_matcher)
        self.assertTrue(failures)
        self.assertTrue(any("target-word-in-subsection-title" in f
                            for f in failures))
        self.assertEqual(rehearse_placement(GOAL_RULE, correct_placement), [])

    def test_generated_case_set_covers_plan_mutations(self):
        good, bad = generate_cases(GOAL_RULE)
        names = {c.name for c in good + bad}
        self.assertTrue({
            "target-word-in-subsection-title",
            "same-level-heading-extra-words", "multiple-candidates",
            "no-candidate-fallback", "fallback-overuse",
            "anchor-inside-code-block"} <= names)

    def test_rehearsal_gate_rejects_defective_placement_fn(self):
        eng, c = frozen_engine(make_contract(placement_rules=[GOAL_RULE]))
        iface = ExecutionInterface(eng)
        actions = [PlannedAction("I21", "I21",
                                 "40dce9e895418191b80ff1cee50759ff",
                                 planned_text="Glossary: link")]
        result = iface.rehearse(c, actions, [],
                                placement_fn=defective_substring_matcher)
        self.assertFalse(result.passed)
        with self.assertRaises(TransitionRefused):
            iface.begin(c)
        result = iface.rehearse(c, actions, [],
                                placement_fn=correct_placement)
        self.assertTrue(result.passed, result.failures)
        iface.begin(c)
        self.assertEqual(c.status, Status.EXECUTING)

    def test_placement_rules_without_fn_cannot_qualify(self):
        eng, c = frozen_engine(make_contract(placement_rules=[GOAL_RULE]))
        result = ExecutionInterface(eng).rehearse(c, [], [])
        self.assertFalse(result.passed)

    def test_underspecified_and_substring_rules_fail_qualification(self):
        for rule in (PlacementRule("r1", anchor_text="Goal"),
                     PlacementRule("r2", anchor_text="Goal", anchor_level=2,
                                   match_mode="substring",
                                   uniqueness="unique",
                                   fallback="start_of_body")):
            c = make_contract(placement_rules=[rule])
            problems = c.qualification_problems()
            self.assertTrue(any("placement rule" in p for p in problems),
                            problems)


class Fix2BaselineContentTest(unittest.TestCase):
    SPEC = {"size_bound_bytes": 100000, "reduced_form": True,
            "not_blindly_derivable": []}

    def _contract_with_baseline(self, entries, spec=None):
        c = make_contract(baseline_content_spec=spec or self.SPEC)
        eng = Engine()
        c = eng.register(c)
        eng.begin_qualification(c)
        harness = QualificationHarness(
            eng, tier1_session=lambda b: {}, tier2_session=lambda b: {},
            baseline_provider=lambda contract: entries)
        harness.freeze_baseline(c)
        return eng, c

    def test_g3_rederivation_determinate_from_presentation_alone(self):
        # Synthetic contracted set (see module docstring caveat).
        baseline_body = "# Page\n\n## Goal\n\nOriginal line.\nKeep me.\n"
        entries = [BaselineEntry(
            item_id="p1", content_hash="h1", timestamp="2026-12-18T00:00:00Z",
            body_text=baseline_body,
            properties={"Status": "In progress", "Visibility": "Private"},
            outline=["# Page", "## Goal"])]
        eng, c = self._contract_with_baseline(entries)
        eng.submit_gate1(c)
        eng.approve_gate1(c, approver="goal-giver")
        ExecutionInterface(eng).rehearse(c, [], [])
        eng.begin_execution(c)
        eng.begin_verification(c)
        presentation = VerificationHarness(eng).blind_presentation(c)
        entry = presentation.baseline["entries"][0]
        after_ok = {"body_text": baseline_body + "\nGlossary: link\n",
                    "properties": {"Status": "In progress",
                                   "Visibility": "Private"}}
        derived = derive_no_regression(entry, after_ok)
        self.assertEqual(derived["judgement"], "pass")
        self.assertEqual(derived["removed_lines"], 0)
        after_bad = {"body_text": "# Page\n\n## Goal\n\nOriginal line.\n",
                     "properties": {"Status": "Published",
                                    "Visibility": "Private"}}
        derived = derive_no_regression(entry, after_bad)
        self.assertEqual(derived["judgement"], "fail")
        self.assertGreaterEqual(derived["removed_lines"], 1)
        self.assertIn("Status", derived["property_changes"])

    def test_hashes_only_baseline_blocks_gate1(self):
        entries = [BaselineEntry(item_id="p1", content_hash="h1",
                                 timestamp="2026-12-18T00:00:00Z")]
        _eng, c = self._contract_with_baseline(entries)
        self.assertTrue(any("hashes only" in p
                            for p in c.qualification_problems()))

    def test_volume_guard_reduced_form_and_declaration(self):
        big = "x" * 5000
        entries = [BaselineEntry(item_id="p1", content_hash="h1",
                                 timestamp="t", body_text=big,
                                 properties={"Status": "In progress"})]
        spec = {"size_bound_bytes": 100, "reduced_form": True,
                "not_blindly_derivable": []}
        _eng, c = self._contract_with_baseline(entries, spec)
        self.assertEqual(c.baseline_freeze["form"], "reduced")
        self.assertTrue(c.baseline_freeze["entries"][0]["line_hashes"])
        self.assertEqual(c.baseline_freeze["entries"][0]["body_text"], "")
        # Without reduced form or declaration: blocks.
        entries = [BaselineEntry(item_id="p1", content_hash="h1",
                                 timestamp="t", body_text=big,
                                 properties={"Status": "In progress"})]
        spec = {"size_bound_bytes": 100, "reduced_form": False,
                "not_blindly_derivable": []}
        _eng, c = self._contract_with_baseline(entries, spec)
        self.assertTrue(any("volume guard" in p
                            for p in c.qualification_problems()))

    def test_baseline_executor_fields_refused_in_presentation(self):
        entries = [BaselineEntry(
            item_id="p1", content_hash="h1", timestamp="t",
            body_text="# Page\n", properties={"Status": "In progress"})]
        eng, c = self._contract_with_baseline(entries)
        eng.submit_gate1(c)
        eng.approve_gate1(c, approver="goal-giver")
        ExecutionInterface(eng).rehearse(c, [], [])
        eng.begin_execution(c)
        c.baseline_freeze["entries"][0]["executor_claim"] = "all good"
        with self.assertRaises(ValidationFailed):
            VerificationHarness(eng).blind_presentation(c)

    def test_baseline_captured_after_executing_refused(self):
        entries = [BaselineEntry(
            item_id="p1", content_hash="h1", timestamp="t",
            body_text="# Page\n", properties={"Status": "In progress"})]
        eng, c = self._contract_with_baseline(entries)
        eng.submit_gate1(c)
        eng.approve_gate1(c, approver="goal-giver")
        ExecutionInterface(eng).rehearse(c, [], [])
        eng.begin_execution(c)
        c.baseline_freeze["frozen_at"] = "2999-01-01T00:00:00+00:00"
        with self.assertRaises(ValidationFailed):
            VerificationHarness(eng).blind_presentation(c)


def passing_session(presentation):
    return {"findings": [
                {"cid": crit["cid"], "judgement": "pass",
                 "citations": [f"primary-{crit['cid']}"], "note": "blind"}
                for crit in presentation.criteria if crit["mandatory"]],
            "claims": ["contracted state achieved"],
            "non_claims": ["reader outcomes not claimed"]}


class Fix3ResumableVerifierTest(unittest.TestCase):
    def _verifying(self):
        eng, c = frozen_engine(make_contract())
        ExecutionInterface(eng).rehearse(c, [], [])
        eng.begin_execution(c)
        eng.record_executor_evidence(c, {"intervention_id": "I1",
                                         "verified": True})
        eng.begin_verification(c)
        return eng, c

    def test_access_stop_resume_same_session_verdict_entered(self):
        eng, c = self._verifying()
        harness = VerificationHarness(eng, verifier_session=passing_session)
        presentation = harness.blind_presentation(c)
        harness.issue_presentation(c, presentation, "verifier-A")
        harness.checkpoint(c, "verifier-A",
                           {"fetches_completed": ["p1", "p2"],
                            "draft": "partial"})
        # Blindness before suspension.
        with self.assertRaises(AccessRefused):
            eng.store.read("verifier", c.contract_id, "executor_evidence")
        with self.assertRaises(AccessRefused):
            eng.store.read("executor", c.contract_id, "verifier_checkpoint")
        harness.suspend(c, "verifier-A", "access stop: Deny grant")
        sessions_before = len(eng.store.find(c.contract_id, "session_invoked"))
        with tempfile.TemporaryDirectory() as td:
            path = os.path.join(td, "state.json")
            save_engine(eng, path)
            # Reload in a fresh process: chain + resume identity check.
            code = (
                "import sys; sys.path.insert(0, %r)\n"
                "from ugqm_engine.persist import load_engine\n"
                "from ugqm_engine import VerificationHarness\n"
                "eng = load_engine(%r)\n"
                "c = eng.get(%r, 1)\n"
                "h = VerificationHarness(eng)\n"
                "p = h.blind_presentation(c)\n"
                "r = h.resume(c, p, 'verifier-A')\n"
                "print(r['progress']['fetches_completed'])\n"
                "print(len(eng.store.find(c.contract_id, 'session_invoked')))\n"
            ) % (os.getcwd(), path, c.contract_id)
            out = subprocess.run([sys.executable, "-c", code],
                                 capture_output=True, text=True, timeout=60)
            self.assertEqual(out.returncode, 0, out.stderr)
            self.assertIn("['p1', 'p2']", out.stdout)
            self.assertIn(str(sessions_before), out.stdout)
            eng2 = load_engine(path)
        c2 = eng2.get(c.contract_id, 1)
        harness2 = VerificationHarness(eng2, verifier_session=passing_session)
        presentation2 = harness2.blind_presentation(c2)
        self.assertEqual(presentation_hash(presentation2),
                         presentation_hash(presentation))
        resumed = harness2.resume(c2, presentation2, "verifier-A")
        self.assertEqual(resumed["progress"]["fetches_completed"],
                         ["p1", "p2"])
        # Blindness after resume, before freeze.
        with self.assertRaises(AccessRefused):
            eng2.store.read("verifier", c2.contract_id, "executor_evidence")
        findings, claims, non_claims = harness2.run_verifier(
            c2, presentation2, verifier_identity="verifier-A")
        harness2.freeze(c2, findings, claims, non_claims)
        divergences = harness2.reconcile(c2)
        record = harness2.verdict(c2, findings, claims, non_claims,
                                  divergences)
        self.assertEqual(record.verdict, "PASS")
        self.assertEqual(
            len(eng2.store.find(c2.contract_id, "session_invoked")),
            sessions_before)

    def test_second_identity_refused_without_abandonment(self):
        eng, c = self._verifying()
        harness = VerificationHarness(eng, verifier_session=passing_session)
        presentation = harness.blind_presentation(c)
        harness.issue_presentation(c, presentation, "verifier-A")
        with self.assertRaises(TransitionRefused):
            harness.issue_presentation(c, presentation, "verifier-B")
        with self.assertRaises(TransitionRefused):
            harness.resume(c, presentation, "verifier-B")
        harness.abandon_verifier(c, "verifier-A", approver="goal-giver",
                                reason="session unrecoverable")
        harness.issue_presentation(c, presentation, "verifier-B")
        from ugqm_engine.verify import cost_metrics
        metrics = cost_metrics(eng, c)
        self.assertEqual(metrics["agent_sessions"], 2)
        self.assertGreaterEqual(metrics["goal_giver_decisions"], 2)

    def test_resume_altered_presentation_refused(self):
        eng, c = self._verifying()
        harness = VerificationHarness(eng, verifier_session=passing_session)
        presentation = harness.blind_presentation(c)
        harness.issue_presentation(c, presentation, "verifier-A")
        harness.suspend(c, "verifier-A", "access stop")
        altered = harness.blind_presentation(
            c, current_state={"boundary": "different"})
        with self.assertRaises(TransitionRefused):
            harness.resume(c, altered, "verifier-A")

    def test_persistence_round_trip_every_lifecycle_state(self):
        for target in (Status.DRAFT, Status.QUALIFYING,
                       Status.GATE1_PENDING, Status.FROZEN,
                       Status.EXECUTING, Status.VERIFYING):
            eng = Engine()
            c = eng.register(make_contract(
                cid=f"rt-{target.value}",
                placement_rules=[GOAL_RULE]))
            if target != Status.DRAFT:
                eng.begin_qualification(c)
            if target not in (Status.DRAFT, Status.QUALIFYING):
                eng.submit_gate1(c)
            if target in (Status.FROZEN, Status.EXECUTING, Status.VERIFYING):
                eng.approve_gate1(c, approver="goal-giver")
            if target in (Status.EXECUTING, Status.VERIFYING):
                ExecutionInterface(eng).rehearse(
                    c, [], [], placement_fn=correct_placement)
                eng.begin_execution(c)
            if target == Status.VERIFYING:
                eng.begin_verification(c)
            with tempfile.TemporaryDirectory() as td:
                path = os.path.join(td, "state.json")
                save_engine(eng, path)
                loaded = load_engine(path)
            c2 = loaded.get(c.contract_id, 1)
            self.assertEqual(c2.status, target)
            self.assertEqual(c2.content_hash(), c.content_hash())
            self.assertEqual(c2.placement_rules[0].anchor_text, "Goal")
            self.assertTrue(loaded.store.verify_chain())


class Fix4SweepParserTest(unittest.TestCase):
    def test_rate_limited_never_checked(self):
        shapes = [
            {"ok": False, "error": "rate limit exceeded, quota used"},
            {"error": "429 too many requests"},
            {"structured_content": {"error": "usage quota exhausted"}},
            "rate limit: resets in 50 minutes",
            {"content": [{"text": json.dumps(
                {"error": "quota limit reached"})}]},
        ]
        for raw in shapes:
            res = classify_version_changes_response(raw)
            self.assertEqual(res["status"], "rate_limited", raw)
            self.assertIsNone(res["changes"])

    def test_error_and_unavailable_never_checked(self):
        for raw, status in [
                ({"ok": False, "error": "approval_denied"}, "error"),
                ({"structured_content": {"type": "unavailable",
                                         "reason": "no history"}},
                 "unavailable"),
                ({"nonsense": True}, "error"),
                ("not json at all", "error")]:
            res = classify_version_changes_response(raw)
            self.assertEqual(res["status"], status, raw)
            self.assertIsNone(res["changes"])

    def test_well_formed_changes_checked(self):
        raw = {"ok": True, "structured_content": {
            "type": "changes", "authors": [{"name": "Keong"}],
            "changes": [{"type": "content", "action": "update",
                         "first_edit_time": "2026-12-15T00:00:00Z",
                         "last_edit_time": "2026-12-15T00:00:00Z"}]}}
        res = classify_version_changes_response(raw)
        self.assertEqual(res["status"], "checked")
        self.assertEqual(res["changes"], 1)
        raw0 = {"content": [{"text": json.dumps(
            {"type": "changes", "authors": [], "changes": []})}]}
        res = classify_version_changes_response(raw0)
        self.assertEqual((res["status"], res["changes"]), ("checked", 0))


if __name__ == "__main__":
    unittest.main()
