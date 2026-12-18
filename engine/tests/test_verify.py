"""Phase 4 tests: verification harness + boundary adapters.

Done criterion (plan §5): blind re-verification of the pilot's frozen
evidence reaches the same verdict (PASS, A(G)=1, M1–M10), and the
boundary adapter reproduces the pilot's changed-set (exactly the 10
contracted pages) from its two manifests with incremental fetch counts.

Honest framing: the verifier session is scripted — it replays the pilot
verifier's frozen per-criterion judgements (citing the frozen findings
record) and derives M6 from the adapter result in the blind
presentation. What is proven here is the engine mechanics (blind
presentation, freeze ordering, reconciliation, verdict computation,
cost metrics) and the adapter's changed-set / fetch-count derivation
from recorded manifest data. Zero live Notion calls: the fetch callable
serves recorded manifest entries and counts its invocations.
"""

import json
import os
import tempfile
import unittest

from ugqm_engine import (
    AmbiguityItem, BoundaryDeclaration, ConstitutionalConstraint, Contract,
    Criterion, Engine, GoalTuple, Intervention, NotionBoundaryAdapter,
    Status, VerificationHarness, WorkspaceFileAdapter,
    compute_verdict, import_pilot_manifest, manifest_metadata,
)
from ugqm_engine.boundary import NOTION_BLIND_SPOTS, WORKSPACE_FILE_BLIND_SPOTS
from ugqm_engine.engine import TransitionRefused, ValidationFailed
from ugqm_engine.store import AccessRefused
from ugqm_engine.verify import CriterionFinding

PILOT = os.path.expanduser("~/workspace/ugc-live-pilot")
PRE_MANIFEST = os.path.join(PILOT, "evidence", "m6-pre-snapshot.json")
POST_MANIFEST = os.path.join(PILOT, "verification", "m6-post-sweep.json")
PILOT_PRESENT = os.path.exists(PRE_MANIFEST) and os.path.exists(POST_MANIFEST)

# M1–M10 statements from the pilot frozen contract
# (contracts/frozen-contract.md, UGQM-LP-2026-12-14-A), condensed.
PILOT_CRITERIA = [
    ("M1", "Overview Goal 5/5 contracted gaps present and rubric-passing"),
    ("M2", "Overview why 9/9 contracted gaps present and rubric-passing"),
    ("M3", "Overview verify 6/6 gaps present, readiness+completion labelled"),
    ("M4", "Lab 0 verify present and rubric-passing"),
    ("M5", "Code-before-concept false on series 06, lead-in rubric-passing"),
    ("M6", "Boundary: zero execution-attributable edits elsewhere in the "
           "frozen 272-page universe"),
    ("M7", "No publishing changes: zero Status/Visibility/title changes"),
    ("M8", "No invented claims: zero version pins, zero unlabelled "
           "percentages, zero fabricated facts"),
    ("M9", "No regression: protected sections intact, removed lines zero"),
    ("M10", "Evidence completeness: before/after primary evidence for "
            "every contracted edit"),
]


def make_contract(cid="synthetic-verify", criteria=None, boundary=None,
                  interventions=None):
    c = Contract(
        contract_id=cid,
        title="Synthetic verification contract",
        goal=GoalTuple("v", "b", "t", "m", "c", "e", "d"),
        criteria=criteria or [
            Criterion("M1", "sections present", "section check",
                      "before/after records"),
            Criterion("M6", "zero edits elsewhere", "boundary sweep diff",
                      "sweep manifests")],
        constitutional=[ConstitutionalConstraint(
            "No fabricated content; missing evidence blocks")],
        ambiguities=[AmbiguityItem(
            "A1", "scope?", options=["a", "b"], recommendation="a",
            clarity_check="load-bearing", resolution="a")],
        boundary=boundary or BoundaryDeclaration(
            universe="synthetic pages", adapter="notion",
            blind_spots=list(NOTION_BLIND_SPOTS)),
        interventions=interventions or [],
    )
    for q in c.questions:
        q.answer = f"answer {q.qid}"
        q.evidence_citations = [f"ev-{q.qid}"]
    return c


def executing_engine(contract, evidence_records=()):
    eng = Engine()
    c = eng.register(contract)
    eng.begin_qualification(c)
    eng.submit_gate1(c)
    eng.approve_gate1(c, approver="goal-giver")
    eng.record_rehearsal(c, passed=True, failures=[],
                         checks=["synthetic-check"], actions=["synthetic"])
    eng.begin_execution(c)
    for payload in evidence_records:
        eng.record_executor_evidence(c, payload)
    return eng, c


def passing_session(citations=None):
    def session(presentation):
        return {
            "findings": [
                {"cid": crit["cid"], "judgement": "pass",
                 "citations": citations or [f"primary-evidence-{crit['cid']}"],
                 "note": "re-derived blind"}
                for crit in presentation.criteria if crit["mandatory"]],
            "claims": ["contracted state achieved"],
            "non_claims": ["reader outcomes not claimed",
                           "boundary blind spots as declared"],
        }
    return session


class PilotReplayTest(unittest.TestCase):
    """Plan §5 Phase 4 done criterion, against recorded pilot evidence."""

    @unittest.skipUnless(PILOT_PRESENT, "pilot records not in workspace")
    def test_boundary_adapter_reproduces_changed_set_incrementally(self):
        baseline = import_pilot_manifest(PRE_MANIFEST)
        post = import_pilot_manifest(POST_MANIFEST)
        with open(PRE_MANIFEST, encoding="utf-8") as fh:
            pre_raw = json.load(fh)
        contracted = [c["page_id"] for c in
                      pre_raw["contracted_page_comparison_vs_tier2_"
                              "section_1_2_baseline"]]
        self.assertEqual(len(baseline), 272)
        self.assertEqual(len(contracted), 10)

        calls = []

        def fake_fetch(page_id):
            calls.append(page_id)
            entry = post[page_id]
            return {"content_hash": entry.content_hash,
                    "last_edited": entry.last_edited,
                    "title": entry.title}

        adapter = NotionBoundaryAdapter(fake_fetch)
        result = adapter.recheck(baseline, manifest_metadata(post))

        # Changed-set reproduced exactly: the 10 contracted pages.
        self.assertEqual(sorted(result.changed), sorted(contracted))
        self.assertEqual(result.added, [])
        self.assertEqual(result.removed, [])
        judged = result.judge(contracted)
        self.assertEqual(judged["judgement"], "pass")
        self.assertEqual(judged["non_contracted_changed"], [])

        # Incremental count from recorded data: post-sweep full fetches
        # 272 -> 10 (last-edited pre-filter), metadata checks 272.
        # Pilot actually spent 272 full fetches post (544 total).
        self.assertEqual(result.metadata_checks, 272)
        self.assertEqual(result.full_fetches, 10)
        self.assertEqual(len(calls), 10)
        self.assertLessEqual(result.full_fetch_ratio, 0.10)  # §3 bar

    @unittest.skipUnless(PILOT_PRESENT, "pilot records not in workspace")
    def test_metadata_baseline_total_full_fetches(self):
        """Design count: metadata baseline (full fetch only the 10
        contracted pages) + incremental recheck (10) = 20 full fetches
        + 544 metadata checks, vs the pilot's 544 full fetches. The
        recorded manifests contain last_edited for all 272 pages; that
        a live metadata listing is obtainable without full fetches is
        the declared assumption priced at Gate 1, not proven here."""
        pre = import_pilot_manifest(PRE_MANIFEST)
        post = import_pilot_manifest(POST_MANIFEST)
        with open(PRE_MANIFEST, encoding="utf-8") as fh:
            contracted = [c["page_id"] for c in
                          json.load(fh)["contracted_page_comparison_vs_"
                                        "tier2_section_1_2_baseline"]]
        calls = {"pre": 0, "post": 0}

        def fetch_pre(page_id):
            calls["pre"] += 1
            e = pre[page_id]
            return {"content_hash": e.content_hash,
                    "last_edited": e.last_edited}

        def fetch_post(page_id):
            calls["post"] += 1
            e = post[page_id]
            return {"content_hash": e.content_hash,
                    "last_edited": e.last_edited}

        baseline = NotionBoundaryAdapter(fetch_pre).baseline_from_metadata(
            manifest_metadata(pre), contracted)
        result = NotionBoundaryAdapter(fetch_post).recheck(
            baseline, manifest_metadata(post))
        self.assertEqual(calls, {"pre": 10, "post": 10})
        self.assertEqual(sorted(result.changed), sorted(contracted))
        self.assertEqual(result.judge(contracted)["judgement"], "pass")

    @unittest.skipUnless(PILOT_PRESENT, "pilot records not in workspace")
    def test_blind_reverification_reaches_pilot_verdict(self):
        baseline = import_pilot_manifest(PRE_MANIFEST)
        post = import_pilot_manifest(POST_MANIFEST)
        with open(PRE_MANIFEST, encoding="utf-8") as fh:
            pre_raw = json.load(fh)
        contracted = [c["page_id"] for c in
                      pre_raw["contracted_page_comparison_vs_tier2_"
                              "section_1_2_baseline"]]
        # The pilot's own declared blind spots (Tier 2 §5.2, in the
        # pre-snapshot manifest) — they must satisfy the Gate 1 gate.
        declared_blind_spots = pre_raw["blind_spots_tier2_section_5_2"]

        def fake_fetch(page_id):
            e = post[page_id]
            return {"content_hash": e.content_hash,
                    "last_edited": e.last_edited, "title": e.title}

        boundary_result = NotionBoundaryAdapter(fake_fetch).recheck(
            baseline, manifest_metadata(post))
        boundary_judged = boundary_result.judge(contracted)

        criteria = [Criterion(cid, statement, "section scan + rubric",
                              "primary evidence per frozen contract")
                    for cid, statement in PILOT_CRITERIA]
        interventions = [Intervention(f"I{i+1}", contracted[i % 10],
                                      "contracted intervention")
                         for i in range(22)]
        contract = make_contract(
            cid="pilot-replay", criteria=criteria,
            boundary=BoundaryDeclaration(
                universe="frozen 272-page universe", adapter="notion",
                blind_spots=list(declared_blind_spots)),
            interventions=interventions)
        evidence = [{"intervention_id": f"I{i+1}", "verified": True,
                     "diff_summary": "+4/-0"} for i in range(22)]
        eng, c = executing_engine(contract, evidence)

        def scripted_verifier(presentation):
            # Blindness asserted inside the session: no executor
            # material keys anywhere in what was issued.
            blob = json.dumps({
                "criteria": presentation.criteria,
                "current_state": presentation.current_state,
                "boundary": presentation.boundary})
            for forbidden in ("executor_evidence", "executor_ledger",
                              "friction_log", "diff_summary"):
                assert forbidden not in blob, forbidden
            boundary = presentation.current_state["boundary"]
            findings = []
            for crit in presentation.criteria:
                if crit["cid"] == "M6":
                    judgement = boundary["judgement"]
                    citations = ["m6-pre-snapshot.json + m6-post-sweep.json "
                                 "changed-set derivation"]
                else:
                    judgement = "pass"
                    citations = ["verifier-findings-frozen.md "
                                 f"{crit['cid']} (pilot frozen findings)"]
                findings.append({"cid": crit["cid"],
                                 "judgement": judgement,
                                 "citations": citations, "note": ""})
            return {"findings": findings,
                    "claims": ["contracted page state achieved; zero "
                               "edits elsewhere within declared blind "
                               "spots"],
                    "non_claims": ["reader outcomes not claimed",
                                   "glossary/version/publishing "
                                   "completeness not claimed"]}

        harness = VerificationHarness(eng, scripted_verifier)
        record = harness.run(
            c, current_state={"boundary": boundary_judged},
            boundary_result=boundary_result)

        # Same verdict as the pilot: PASS, A(G)=1, M1–M10 all pass.
        self.assertEqual(record.verdict, "PASS")
        self.assertEqual(record.a_g, 1)
        self.assertEqual(record.per_criterion,
                         {cid: "pass" for cid, _ in PILOT_CRITERIA})
        self.assertEqual(record.divergences, [])
        self.assertEqual(c.status, Status.VERDICT)
        self.assertTrue(eng.store.verify_chain())
        self.assertTrue(harness.verify_frozen_findings(c))
        # Cost metrics emitted from records, boundary vs §3 bar.
        metrics = record.cost_metrics
        self.assertEqual(metrics["boundary"]["full_fetches"], 10)
        self.assertEqual(metrics["boundary"]["universe_size"], 272)
        self.assertLessEqual(metrics["boundary"]["full_fetch_ratio"], 0.10)
        self.assertEqual(metrics["hand_managed_evidence_files"], 0)
        self.assertGreaterEqual(metrics["agent_sessions"], 1)
        self.assertTrue(eng.store.find(c.contract_id, "cost_metrics"))


class HarnessNegativeTests(unittest.TestCase):
    def test_verifier_access_pre_freeze_refused_through_harness(self):
        eng, c = executing_engine(
            make_contract(), [{"intervention_id": "I1", "verified": True}])

        def snooping_session(presentation):
            # Attempted blind break: must be refused by access control.
            eng.store.read("verifier", c.contract_id, "executor_evidence")
            return passing_session()(presentation)

        harness = VerificationHarness(eng, snooping_session)
        with self.assertRaises(AccessRefused):
            harness.run(c)

    def test_reconciliation_before_freeze_refused(self):
        eng, c = executing_engine(make_contract())
        eng.begin_verification(c)
        harness = VerificationHarness(eng, passing_session())
        with self.assertRaises(TransitionRefused):
            harness.reconcile(c)

    def test_blind_presentation_refuses_executor_material(self):
        eng, c = executing_engine(make_contract())
        eng.begin_verification(c)
        harness = VerificationHarness(eng, passing_session())
        with self.assertRaises(ValidationFailed):
            harness.blind_presentation(
                c, {"executor_ledger": "claims all done"})
        with self.assertRaises(ValidationFailed):
            harness.blind_presentation(
                c, {"pages": [{"friction_log": "nested"}]})
        # Clean presentation contains no forbidden keys.
        presentation = harness.blind_presentation(
            c, {"boundary": {"judgement": "pass"}})
        blob = json.dumps({"criteria": presentation.criteria,
                           "current_state": presentation.current_state,
                           "boundary": presentation.boundary})
        for forbidden in ("executor_evidence", "executor_ledger",
                          "friction_log", "staging"):
            self.assertNotIn(forbidden, blob)

    def test_tampered_findings_after_freeze_detected(self):
        eng, c = executing_engine(make_contract())
        harness = VerificationHarness(eng, passing_session())
        eng.begin_verification(c)
        presentation = harness.blind_presentation(c)
        findings, claims, non_claims = harness.run_verifier(c, presentation)
        harness.freeze(c, findings, claims, non_claims)
        self.assertTrue(harness.verify_frozen_findings(c))
        # Tamper with the frozen record in place (no API allows this).
        frozen = eng.store.find(c.contract_id, "findings_frozen")[-1]
        frozen.payload["detail"]["structured_findings"][0]["judgement"] \
            = "fail"
        with self.assertRaises(ValidationFailed):
            harness.verify_frozen_findings(c)

    def test_verifier_output_validation(self):
        eng, c = executing_engine(make_contract())
        eng.begin_verification(c)

        def bad_session(mutate):
            def session(presentation):
                out = passing_session()(presentation)
                mutate(out)
                return out
            return session

        cases = [
            lambda out: out["findings"].pop(),                 # missing M6
            lambda out: out["findings"][0].update(citations=[]),
            lambda out: out["findings"][0].update(cid="M99"),
            lambda out: out["findings"][0].update(judgement="maybe"),
            lambda out: out.update(non_claims=[]),
            lambda out: out.update(executor_claims=["x"]),
        ]
        for mutate in cases:
            harness = VerificationHarness(eng, bad_session(mutate))
            presentation = harness.blind_presentation(c)
            with self.assertRaises(ValidationFailed):
                harness.run_verifier(c, presentation)

    def test_verdict_computation_binary_gating(self):
        contract = make_contract(criteria=[
            Criterion("M1", "s", "m", "e"),
            Criterion("M2", "s", "m", "e"),
            Criterion("A1", "advisory", "m", "e", mandatory=False)])
        f = lambda cid, j: CriterionFinding(cid, j, ["cite"])
        self.assertEqual(compute_verdict(
            contract, [f("M1", "pass"), f("M2", "pass"),
                       f("A1", "fail")]), ("PASS", 1))
        self.assertEqual(compute_verdict(
            contract, [f("M1", "pass"), f("M2", "fail")]), ("FAIL", 0))
        self.assertEqual(compute_verdict(
            contract, [f("M1", "pass"),
                       f("M2", "inconclusive")]), ("INCONCLUSIVE", 0))
        self.assertEqual(compute_verdict(
            contract, [f("M1", "fail"),
                       f("M2", "inconclusive")]), ("FAIL", 0))

    def test_unratified_landed_work_caps_verdict(self):
        eng, c = executing_engine(make_contract())
        eng.store.append(c.contract_id, "landed_unrecorded", "coordinator",
                         {"intervention_id": "I7"}, eng.clock())
        harness = VerificationHarness(eng, passing_session())
        record = harness.run(c)
        self.assertEqual(record.verdict, "INCONCLUSIVE")
        self.assertEqual(record.a_g, 0)
        self.assertIn("clause 2", record.capped_reason)


class BoundaryAdapterTests(unittest.TestCase):
    def test_non_contracted_change_fails_boundary_criterion(self):
        pages = {f"p{i}": {"text": f"page {i}", "last_edited": "t0"}
                 for i in range(5)}
        adapter = NotionBoundaryAdapter(lambda pid: pages[pid])
        baseline = adapter.snapshot(list(pages))
        pages["p3"] = {"text": "edited elsewhere", "last_edited": "t1"}
        metadata = {pid: p["last_edited"] for pid, p in pages.items()}
        result = adapter.recheck(baseline, metadata)
        self.assertEqual(result.changed, ["p3"])
        self.assertEqual(result.full_fetches, 1)
        judged = result.judge(contracted_ids=["p0", "p1"])
        self.assertEqual(judged["judgement"], "fail")
        self.assertEqual(judged["non_contracted_changed"], ["p3"])

    def test_edit_and_revert_reported_touched_unchanged(self):
        pages = {"p0": {"text": "same", "last_edited": "t0"},
                 "p1": {"text": "x", "last_edited": "t0"}}
        adapter = NotionBoundaryAdapter(lambda pid: pages[pid])
        baseline = adapter.snapshot(list(pages))
        pages["p1"] = {"text": "x", "last_edited": "t1"}  # reverted edit
        result = adapter.recheck(
            baseline, {pid: p["last_edited"] for pid, p in pages.items()})
        self.assertEqual(result.changed, [])
        self.assertEqual(result.touched_unchanged, ["p1"])
        self.assertEqual(result.judge(["p0"])["judgement"], "pass")

    def test_missing_metadata_fails_closed(self):
        pages = {"p0": {"text": "a", "last_edited": "t0"}}
        adapter = NotionBoundaryAdapter(lambda pid: pages[pid])
        baseline = adapter.snapshot(["p0"])
        result = adapter.recheck(baseline, {"p0": None})
        self.assertEqual(result.full_fetches, 1)  # fetched, not skipped

    def test_file_adapter_incremental(self):
        with tempfile.TemporaryDirectory() as root:
            def write(rel, text):
                path = os.path.join(root, rel)
                os.makedirs(os.path.dirname(path), exist_ok=True)
                with open(path, "w", encoding="utf-8") as fh:
                    fh.write(text)
            write("a.txt", "alpha")
            write("sub/b.txt", "beta")
            write("c.txt", "gamma")
            adapter = WorkspaceFileAdapter(root)
            baseline = adapter.snapshot()
            self.assertEqual(len(baseline), 3)

            write("a.txt", "alpha edited")          # contracted change
            os.utime(os.path.join(root, "c.txt"),
                     ns=(0, 10**18))                # touched, same content
            write("d.txt", "new file")              # added, non-contracted
            os.remove(os.path.join(root, "sub/b.txt"))  # removed

            result = adapter.recheck(baseline)
            self.assertEqual(result.changed, ["a.txt"])
            self.assertEqual(result.touched_unchanged, ["c.txt"])
            self.assertEqual(result.added, ["d.txt"])
            self.assertEqual(result.removed, ["sub/b.txt"])
            # Incremental: only candidates hashed (a, c, d), not all.
            self.assertEqual(result.full_fetches, 3)
            self.assertEqual(result.metadata_checks, 3)
            judged = result.judge(contracted_ids=["a.txt"])
            self.assertEqual(judged["judgement"], "fail")
            self.assertEqual(judged["non_contracted_changed"], ["d.txt"])

    def test_file_adapter_unchanged_hashes_nothing(self):
        with tempfile.TemporaryDirectory() as root:
            with open(os.path.join(root, "a.txt"), "w") as fh:
                fh.write("alpha")
            adapter = WorkspaceFileAdapter(root)
            result = adapter.recheck(adapter.snapshot())
            self.assertEqual(result.full_fetches, 0)
            self.assertEqual(result.changed, [])
            self.assertEqual(result.judge(["a.txt"])["judgement"], "pass")

    def test_blind_spots_absent_blocks_gate1(self):
        for boundary in (
                BoundaryDeclaration("u", "notion", []),
                BoundaryDeclaration("u", "notion", ["comments", "moves"]),
                BoundaryDeclaration("u", "unregistered-adapter",
                                    list(NOTION_BLIND_SPOTS)),
                BoundaryDeclaration("u", "workspace-files", ["outside"])):
            eng = Engine()
            c = eng.register(make_contract(boundary=boundary))
            eng.begin_qualification(c)
            with self.assertRaises(ValidationFailed):
                eng.submit_gate1(c)
        # Fully declared workspace-files boundary passes the gate.
        eng = Engine()
        c = eng.register(make_contract(boundary=BoundaryDeclaration(
            "declared dirs", "workspace-files",
            list(WORKSPACE_FILE_BLIND_SPOTS))))
        eng.begin_qualification(c)
        eng.submit_gate1(c)
        self.assertEqual(c.status, Status.GATE1_PENDING)


if __name__ == "__main__":
    unittest.main()
