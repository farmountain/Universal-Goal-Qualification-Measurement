"""Phase 2 tests: qualification harness.

Done criterion (plan §5): re-qualifying the pilot goal from its original
statement reproduces a contract equivalent in scope (10 pages / 22
interventions / M1-M10), with decision items generated, not hand-written.
Scripted fake sessions only; synthetic data; no Notion, no real sessions.

Run: python3 -m unittest discover -s tests -v   (from ~/workspace/ugc-engine)
"""

import hashlib
import unittest

from ugqm_engine import (
    BaselineEntry, CheckResult, Contract, Criterion, Engine, GoalTuple,
    QualificationHarness, Status, lint_criteria,
)
from ugqm_engine.engine import TransitionRefused, ValidationFailed

PAGES = [f"overview-{n:02d}" for n in range(2, 11)] + ["lab-0"]  # 10 pages


def pilot_interventions():
    """22 interventions over the 10 contracted pages (pilot shape)."""
    kinds = (["why"] * 9 + ["goal"] * 5 + ["verify"] * 6
             + ["lab-verify", "concept-lead-in"])
    assert len(kinds) == 22
    return [{"iid": f"I{n + 1}", "target": PAGES[n % 10],
             "description": f"add {k} section"} for n, k in enumerate(kinds)]


def pilot_criteria():
    rows = [
        ("M1", "Goal sections on 5/5 contracted overviews", 0, 5),
        ("M2", "Why sections on 9/9 contracted overviews", 0, 9),
        ("M3", "Verify sections on 6/6 contracted overviews", 0, 6),
        ("M4", "Lab 0 verify section with decidable checks", 0, 1),
        ("M5", "Concept lead-in before series-06 diagram", 0, 1),
        ("M6", "Zero edits outside the 10 contracted pages", None, 0),
        ("M7", "Page properties unchanged on contracted pages", None, 10),
        ("M8", "Zero invented percentage/version claims", None, 0),
        ("M9", "No regression: 0 removed lines", None, 0),
        ("M10", "Evidence complete for 22/22 interventions", 0, 22),
    ]
    return [{"cid": cid, "statement": stmt,
             "measurement_method": "section-presence check with rubric",
             "evidence_requirement": "before/after fetch records",
             "mandatory": True, "baseline_value": base,
             "target_value": target, "metric_kind": "count",
             "denominator": None, "aggregation": "binary_all"}
            for cid, stmt, base, target in rows]


def tier1_output(**overrides):
    out = {
        "outcome": "qualified",
        "goal_tuple": {
            "intended_value": "Close residual section gaps on contracted pages",
            "baseline": "Goal 5 missing, why 9 missing, verify 6 missing",
            "target_state": "22/22 interventions applied, 0 edits elsewhere",
            "measurement": "M1-M10 binary criteria",
            "constraints": "10 contracted pages only; no publishing changes",
            "evidence_requirements": "per-intervention before/after + sweep",
            "deadline_conditions": "5 days from Gate 1 approval",
        },
        "questions": {f"Q{n}": {"answer": f"answer {n}",
                                "citations": [f"record-{n}"]}
                      for n in range(1, 10)},
        "constitutional": ["No fabricated content; missing evidence blocks"],
        "ambiguities": [{
            "question": "Do overviews carry the full section standard?",
            "options": ["apply adapted standard", "exempt overviews"],
            "recommendation": "apply adapted standard",
            "clarity_check": "exempting evaporates 21/22 interventions",
            "load_bearing": True}],
    }
    out.update(overrides)
    return out


def tier2_output(**overrides):
    out = {
        "outcome": "qualified",
        "criteria": pilot_criteria(),
        "prerequisites": [
            {"pid": "P1", "description": "10 contracted pages exist",
             "checker_id": "page-exists"},
            {"pid": "P2", "description": "272-page universe enumerable",
             "checker_id": "universe-enumerable"}],
        "interventions": pilot_interventions(),
        "boundary": {"universe": "272 pages", "adapter": "notion",
                     "blind_spots": ["outside-universe creations/edits invisible", "comments", "moves", "trash/restore", "sharing changes", "edit-and-revert", "shared-account attribution"]},
        "ambiguities": [{
            "question": "Verify variant: readiness, completion, or both?",
            "options": ["readiness", "completion", "both"],
            "recommendation": "both",
            "clarity_check": "either alone weakens M3",
            "load_bearing": True}],
    }
    out.update(overrides)
    return out


def fake_checkers():
    return {
        "page-exists": lambda p: CheckResult(
            "verified", "baseline/ fetch records, 10/10 resolve"),
        "universe-enumerable": lambda p: CheckResult(
            "verified", "universe manifest, 272 pages"),
    }


def fake_baseline(flagged=()):
    def provider(contract):
        return [BaselineEntry(
            item_id=page,
            content_hash=hashlib.sha256(page.encode()).hexdigest(),
            timestamp="2026-12-14T16:32:11+08:00",
            meets_target=page in flagged) for page in PAGES]
    return provider


def make_harness(t1=None, t2=None, checkers=None, baseline=None):
    engine = Engine()
    contract = Contract(
        contract_id="pilot-requal", title="Pilot goal re-qualification",
        goal=GoalTuple(*[""] * 7))
    engine.register(contract)
    harness = QualificationHarness(
        engine,
        tier1_session=lambda brief: t1 if t1 is not None else tier1_output(),
        tier2_session=lambda brief: t2 if t2 is not None else tier2_output(),
        checkers=checkers if checkers is not None else fake_checkers(),
        baseline_provider=baseline if baseline is not None else fake_baseline())
    return engine, contract, harness


GOAL = ("Fix the Notion blog series: close the residual Goal/why/verify "
        "gaps on the contracted overview pages.")


class TestRequalifyPilot(unittest.TestCase):
    """Plan §5 Phase 2 done criterion."""

    def test_reproduces_pilot_scope_to_gate1_pending(self):
        engine, contract, harness = make_harness()
        result = harness.qualify(contract, GOAL)

        # Scope equivalence with the frozen pilot contract.
        self.assertEqual(len(contract.interventions), 22)
        self.assertEqual(len({i.target for i in contract.interventions}), 10)
        self.assertEqual([c.cid for c in contract.criteria],
                         [f"M{n}" for n in range(1, 11)])
        self.assertTrue(all(c.mandatory for c in contract.criteria))

        # Decision items generated by the harness (ids assigned here,
        # sourced from both tiers' ambiguity fields), not hand-written.
        self.assertEqual([i.aid for i in result.decision_items], ["A1", "A2"])
        self.assertTrue(all(not i.resolved for i in result.decision_items))

        # Prerequisite verification recorded with citations.
        checks = engine.store.find(contract.contract_id, "prerequisite_check")
        self.assertEqual(len(checks), 2)
        self.assertTrue(all(r.payload["status"] == "verified"
                            and r.payload["evidence_citation"]
                            for r in checks))

        # Baseline frozen: hashes + timestamps, in store and on contract.
        freeze = engine.store.find(contract.contract_id, "baseline_freeze")
        self.assertEqual(len(freeze), 1)
        self.assertEqual(freeze[0].payload["entry_count"], 10)
        self.assertEqual(len(contract.baseline_freeze["entries"]), 10)
        self.assertTrue(all(e["content_hash"] and e["timestamp"]
                            for e in contract.baseline_freeze["entries"]))
        self.assertEqual(result.baseline_flagged, [])

        # Unresolved load-bearing decision items block Gate 1...
        self.assertEqual(result.outcome, "blocked")
        with self.assertRaises(ValidationFailed):
            harness.submit(contract)

        # ...until the goal giver resolves them; then GATE1-PENDING.
        def resolve(c):
            for item in c.ambiguities:
                item.resolution = item.recommendation
        engine.update_content(contract, resolve, "goal_giver")
        harness.submit(contract)
        self.assertEqual(contract.status, Status.GATE1_PENDING)
        self.assertTrue(engine.store.verify_chain())


class TestNegative(unittest.TestCase):
    def test_target_equals_baseline_rejected(self):
        criteria = pilot_criteria()
        criteria[0]["baseline_value"] = 5  # Goal already 5/5: series-09 trap
        _e, contract, harness = make_harness(
            t2=tier2_output(criteria=criteria, ambiguities=[]),
            t1=tier1_output(ambiguities=[]))
        result = harness.qualify(contract, GOAL)
        self.assertEqual(result.outcome, "blocked")
        self.assertTrue(any("target equals baseline" in p
                            for p in result.problems))
        with self.assertRaises(ValidationFailed):
            harness.submit(contract)

    def test_unverified_prerequisite_blocks_gate1(self):
        for status in ("absent", "unverifiable"):
            checkers = fake_checkers()
            checkers["page-exists"] = lambda p, s=status: CheckResult(
                s, detail="checked, not there" if s == "absent" else "no route")
            engine, contract, harness = make_harness(
                checkers=checkers,
                t1=tier1_output(ambiguities=[]),
                t2=tier2_output(ambiguities=[]))
            result = harness.qualify(contract, GOAL)
            self.assertEqual(result.outcome, "blocked", status)
            self.assertTrue(any("P1 not verified" in p
                                for p in result.problems), status)
            with self.assertRaises(ValidationFailed):
                harness.submit(contract)
            # Recorded, never silently passed.
            rec = [r for r in engine.store.find(contract.contract_id,
                                                "prerequisite_check")
                   if r.payload["pid"] == "P1"][0]
            self.assertEqual(rec.payload["status"], status)

    def test_missing_checker_blocks_gate1(self):
        _e, contract, harness = make_harness(
            checkers={}, t1=tier1_output(ambiguities=[]),
            t2=tier2_output(ambiguities=[]))
        result = harness.qualify(contract, GOAL)
        self.assertEqual(result.outcome, "blocked")
        self.assertTrue(all(p.status == "unverifiable"
                            for p in contract.prerequisites))
        with self.assertRaises(ValidationFailed):
            harness.submit(contract)

    def test_gameable_metrics_linted_and_blocked(self):
        cases = {
            "substring-presence": {"metric_kind": "substring_presence",
                                   "measurement_method": "substring search"},
            "weighted-compensation": {"aggregation": "weighted_average"},
            "zero-denominator": {"metric_kind": "ratio", "denominator": 0},
            "undeclared-denominator": {"metric_kind": "percentage",
                                       "denominator": None},
            "no-measurement-method": {"measurement_method": ""},
            "no-evidence-requirement": {"evidence_requirement": ""},
        }
        for rule, patch in cases.items():
            criteria = pilot_criteria()
            criteria[0].update(patch)
            _e, contract, harness = make_harness(
                t1=tier1_output(ambiguities=[]),
                t2=tier2_output(criteria=criteria, ambiguities=[]))
            result = harness.qualify(contract, GOAL)
            blocking = [f for f in result.lint_findings
                        if f.rule == rule and f.severity == "blocking"]
            self.assertTrue(blocking, f"{rule} not linted as blocking")
            self.assertEqual(result.outcome, "blocked", rule)
            with self.assertRaises(ValidationFailed, msg=rule):
                harness.submit(contract)

    def test_optional_criterion_defect_warns_not_blocks(self):
        c = Criterion("X1", "nice to have", "substring search", "log",
                      mandatory=False, metric_kind="substring_presence")
        findings = lint_criteria([c])
        self.assertEqual([(f.rule, f.severity) for f in findings],
                         [("substring-presence", "warning")])

    def test_unqualifiable_terminal(self):
        engine, contract, harness = make_harness(t1={
            "outcome": "unqualifiable",
            "failed_questions": ["Q3", "Q5", "Q7", "Q9"],
            "reasons": ["no payment channel", "no authorised spend"]})
        result = harness.qualify(contract, "Generate S$10,000 monthly revenue")
        self.assertEqual(result.outcome, "unqualifiable")
        self.assertEqual(contract.status, Status.UNQUALIFIABLE)
        rec = engine.store.find(contract.contract_id,
                                "unqualifiable_conclusion")
        self.assertEqual(rec[0].payload["failed_questions"],
                         ["Q3", "Q5", "Q7", "Q9"])
        # Terminal: no path back into the lifecycle, no execution.
        with self.assertRaises(TransitionRefused):
            engine.begin_qualification(contract)
        with self.assertRaises(TransitionRefused):
            engine.begin_execution(contract)
        with self.assertRaises(TransitionRefused):
            harness.submit(contract)

    def test_baseline_flag_generates_decision_item(self):
        _e, contract, harness = make_harness(
            baseline=fake_baseline(flagged=("overview-09",)),
            t1=tier1_output(ambiguities=[]),
            t2=tier2_output(ambiguities=[]))
        result = harness.qualify(contract, GOAL)
        self.assertEqual(result.baseline_flagged, ["overview-09"])
        self.assertEqual(len(result.decision_items), 1)
        self.assertIn("overview-09", result.decision_items[0].question)
        self.assertEqual(result.outcome, "blocked")  # load-bearing, unresolved

    def test_malformed_session_output_rejected(self):
        _e, contract, harness = make_harness(t1={"outcome": "qualified",
                                                 "surprise": 1})
        with self.assertRaises(ValidationFailed):
            harness.qualify(contract, GOAL)
        _e2, contract2, harness2 = make_harness(
            t1={"outcome": "unqualifiable"})  # bare refusal: no reasons
        with self.assertRaises(ValidationFailed):
            harness2.qualify(contract2, GOAL)


if __name__ == "__main__":
    unittest.main()
