"""Phase 1 tests: pilot-shaped round-trip on synthetic data + negative tests.

Run: python3 -m unittest discover -s tests -v   (from ~/workspace/ugc-engine)
Synthetic data only; no Notion, no real goal.
"""

import unittest

from ugqm_engine import (
    AmbiguityItem, BoundaryDeclaration, ConstitutionalConstraint, Contract,
    Criterion, Engine, GoalTuple, Status,
    render_contract, render_cover, render_verdict,
)
from ugqm_engine.engine import FrozenContractError, TransitionRefused, ValidationFailed
from ugqm_engine.store import AccessRefused, ChainBroken


def pilot_shaped_contract() -> Contract:
    """Shape of the live pilot: 10 contracted pages, 22 interventions,
    272-page universe — synthetic stand-ins, no real pages."""
    criteria = [
        Criterion("M1", "Goal sections present on 5/5 contracted overviews",
                  "section-presence check per page", "before/after fetch records"),
        Criterion("M2", "Why sections present on 9/9 contracted overviews",
                  "section-presence check per page", "before/after fetch records"),
        Criterion("M3", "Verify sections (readiness+completion) on 6/6 overviews",
                  "labelled-check rubric", "rendered re-read records"),
        Criterion("M6", "Zero edits outside the 10 contracted pages",
                  "pre/post universe sweep diff", "sweep manifests"),
        Criterion("M9", "No regression: protected sections intact, 0 removed lines",
                  "diff removed-line count", "per-intervention diffs"),
    ]
    c = Contract(
        contract_id="synthetic-pilot",
        title="Synthetic pilot-shaped contract (10 pages / 22 interventions)",
        goal=GoalTuple(
            intended_value="Close residual section gaps on contracted pages",
            baseline="Goal 5 missing, why 9 missing, verify 6 missing (synthetic)",
            target_state="22/22 interventions applied, 0 edits elsewhere",
            measurement="M1-M3, M6, M9 binary criteria",
            constraints="10 contracted pages only; no publishing changes",
            evidence_requirements="per-intervention before/after + sweep manifests",
            deadline_conditions="5 days from Gate 1 approval",
        ),
        criteria=criteria,
        constitutional=[ConstitutionalConstraint(
            "No fabricated content; missing evidence blocks, never invented")],
        ambiguities=[AmbiguityItem(
            "A1", "Do overviews carry the full section standard?",
            options=["apply adapted standard", "exempt overviews"],
            recommendation="apply adapted standard",
            clarity_check="exempting evaporates 21/22 interventions",
            resolution="apply adapted standard")],
        boundary=BoundaryDeclaration(
            universe="272 synthetic pages",
            adapter="notion",
            blind_spots=["outside-universe creations/edits invisible", "comments", "moves", "trash/restore", "sharing changes", "edit-and-revert", "shared-account attribution"]),
    )
    for q in c.questions:
        q.answer = f"synthetic answer for {q.qid}"
        q.evidence_citations = [f"synthetic-evidence-{q.qid}"]
    return c


def qualified_engine():
    """Engine with the synthetic contract frozen at Gate 1 and tooling
    qualified by a passed no-write rehearsal (Phase 3 gate)."""
    eng = Engine()
    c = eng.register(pilot_shaped_contract())
    eng.begin_qualification(c)
    eng.submit_gate1(c)
    eng.approve_gate1(c, approver="goal-giver")
    eng.record_rehearsal(c, passed=True, failures=[],
                         checks=["synthetic-check"], actions=["synthetic"])
    return eng, c


class RoundTripTest(unittest.TestCase):
    def test_pilot_shaped_round_trip(self):
        eng, c = qualified_engine()
        self.assertEqual(c.status, Status.FROZEN)
        frozen_hash = c.content_hash()

        eng.begin_execution(c)
        for i in range(1, 23):  # 22 synthetic interventions
            eng.record_executor_evidence(
                c, {"intervention": i, "diff": "+4/-0", "verified": True})
        eng.begin_verification(c)

        findings = {crit.cid: "pass" for crit in c.criteria}
        eng.freeze_findings(c, findings)
        eng.reconcile(c, divergences=[])
        eng.enter_verdict(c, "PASS")

        self.assertEqual(c.status, Status.VERDICT)
        self.assertEqual(c.content_hash(), frozen_hash)
        self.assertTrue(eng.store.verify_chain())
        # Generated views render from data, status read from the field.
        self.assertIn("Status: VERDICT", render_cover(c))
        self.assertIn("M6", render_contract(c))
        self.assertIn("Verdict: PASS",
                      render_verdict(c, "PASS", findings, []))

    def test_unqualifiable_is_terminal_with_reason(self):
        eng = Engine()
        c = eng.register(pilot_shaped_contract())
        eng.begin_qualification(c)
        eng.mark_unqualifiable(c, "prerequisite does not exist (synthetic)")
        self.assertEqual(c.status, Status.UNQUALIFIABLE)
        with self.assertRaises(TransitionRefused):
            eng.begin_execution(c)

    def test_gate1_blocked_by_unresolved_ambiguity(self):
        eng = Engine()
        c = eng.register(pilot_shaped_contract())
        c.ambiguities[0].resolution = ""
        eng.begin_qualification(c)
        with self.assertRaises(ValidationFailed):
            eng.submit_gate1(c)


class NegativeTests(unittest.TestCase):
    """Plan §5 negative tests, Phase 1 scope: each refused in code."""

    def test_execution_before_gate1_refused(self):
        eng = Engine()
        c = eng.register(pilot_shaped_contract())
        with self.assertRaises(TransitionRefused):
            eng.begin_execution(c)            # DRAFT
        eng.begin_qualification(c)
        with self.assertRaises(TransitionRefused):
            eng.begin_execution(c)            # QUALIFYING
        eng.submit_gate1(c)
        with self.assertRaises(TransitionRefused):
            eng.begin_execution(c)            # GATE1-PENDING, not approved

    def test_edit_frozen_contract_refused_and_forks(self):
        eng, c = qualified_engine()
        with self.assertRaises(FrozenContractError):
            eng.update_content(c, lambda x: setattr(x, "title", "changed"),
                               actor_role="executor")
        new = eng.fork(c, lambda x: setattr(x, "title", "changed v2"),
                       actor_role="qualifier")
        self.assertEqual(c.status, Status.SUPERSEDED)
        self.assertEqual(new.status, Status.DRAFT)
        self.assertEqual(new.version, 2)
        self.assertNotEqual(new.content_hash(), c.content_hash())
        # Fork must pass Gate 1 again; execution refused meanwhile.
        with self.assertRaises(TransitionRefused):
            eng.begin_execution(new)

    def test_verifier_blinded_until_findings_freeze(self):
        eng, c = qualified_engine()
        eng.begin_execution(c)
        eng.record_executor_evidence(c, {"intervention": 1})
        eng.begin_verification(c)
        with self.assertRaises(AccessRefused):
            eng.store.read("verifier", c.contract_id, "executor_evidence")
        with self.assertRaises(AccessRefused):
            eng.store.read("verifier", c.contract_id)  # unfiltered read too
        eng.freeze_findings(c, {crit.cid: "pass" for crit in c.criteria})
        records = eng.store.read("verifier", c.contract_id,
                                 "executor_evidence")
        self.assertEqual(len(records), 1)

    def test_reconciliation_before_findings_freeze_refused(self):
        eng, c = qualified_engine()
        eng.begin_execution(c)
        eng.begin_verification(c)
        with self.assertRaises(TransitionRefused):
            eng.reconcile(c, divergences=[])
        with self.assertRaises(TransitionRefused):
            eng.enter_verdict(c, "PASS")

    def test_tampered_evidence_record_detected(self):
        eng, c = qualified_engine()
        eng.begin_execution(c)
        eng.record_executor_evidence(c, {"intervention": 1, "diff": "+4/-0"})
        self.assertTrue(eng.store.verify_chain())
        # Tamper: rewrite history in place (no API allows this; simulate
        # an attacker with raw access to the record list).
        eng.store._records[-1].payload["diff"] = "+4/-99"
        with self.assertRaises(ChainBroken):
            eng.store.verify_chain()

    def test_pass_refused_when_mandatory_criterion_not_pass(self):
        eng, c = qualified_engine()
        eng.begin_execution(c)
        eng.begin_verification(c)
        findings = {crit.cid: "pass" for crit in c.criteria}
        findings["M6"] = "fail"
        eng.freeze_findings(c, findings)
        eng.reconcile(c, divergences=["M6 boundary breach (synthetic)"])
        with self.assertRaises(TransitionRefused):
            eng.enter_verdict(c, "PASS")   # binary gating, no compensation
        eng.enter_verdict(c, "FAIL")
        self.assertEqual(c.status, Status.VERDICT)


if __name__ == "__main__":
    unittest.main()
