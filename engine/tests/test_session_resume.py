"""Session-resume protocol tests: role checkpoint/claim/complete.

Every claim-validation refusal in the fix design is named here:
stale checkpoint, double claim, completed slot (claim and checkpoint
after completion), tampered state, wrong contract version/hash, role
mismatch, incarnation-sequence skip, second rehydration, oversize /
non-JSON / non-round-tripping state at checkpoint time, and
opposing-role checkpoint reads before findings freeze. Plus the
planned-good claim returning identical state and slot/incarnation
counting (legacy records included).
"""

import unittest

from ugqm_engine import (
    Contract, Criterion, Engine, GoalTuple, ResumeRefused, SessionResume,
    cost_metrics, slot_accounting,
)
from ugqm_engine.store import AccessRefused


def make_contract(cid="synthetic-resume", version=1, title="Resume"):
    return Contract(
        contract_id=cid, title=title, version=version,
        goal=GoalTuple("v", "b", "t", "m", "c", "e", "d"),
        criteria=[Criterion("C1", "s", "m", "e")])


class SessionResumeTest(unittest.TestCase):
    def setUp(self):
        self.eng = Engine()
        self.contract = make_contract()
        self.resume = SessionResume(self.eng)

    def checkpoint(self, state=None, incarnation=1, role="executor",
                   slot="executor-1", cursor=6, completed=(1, 2, 3, 4, 5)):
        return self.resume.checkpoint(
            self.contract, role, slot, incarnation, phase="drill",
            cursor=cursor,
            state={"current_hash": "h5", "next_step": 6}
            if state is None else state,
            completed_step_ids=list(completed))

    # -- planned good ---------------------------------------------------------
    def test_planned_good_claim_returns_identical_state(self):
        state = {"current_hash": "abc", "next_step": 6,
                 "outputs": [{"step": 1, "payload": "p"}], "nested": {"a": [1, 2]}}
        rec = self.checkpoint(state=state)
        self.assertEqual(rec.payload["checkpoint_seq"], 1)
        claimed = self.resume.claim(self.contract, "executor",
                                    "executor-1", 2)
        self.assertEqual(claimed, state)
        claims = self.eng.store.find(self.contract.contract_id, "role_claimed")
        self.assertEqual(len(claims), 1)
        self.assertEqual(claims[0].payload["from_checkpoint_seq"], 1)
        self.assertEqual(claims[0].payload["checkpoint_record_hash"],
                         rec.hash)
        self.assertTrue(self.eng.store.verify_chain())

    def test_checkpoint_seq_monotonic_per_slot(self):
        first = self.checkpoint()
        second = self.checkpoint(cursor=7)
        other = self.checkpoint(slot="executor-2")
        self.assertEqual(first.payload["checkpoint_seq"], 1)
        self.assertEqual(second.payload["checkpoint_seq"], 2)
        self.assertEqual(other.payload["checkpoint_seq"], 1)

    def test_complete_after_claim_is_terminal_record(self):
        self.checkpoint()
        self.resume.claim(self.contract, "executor", "executor-1", 2)
        rec = self.resume.complete(self.contract, "executor",
                                   "executor-1", 2, "final-hash")
        self.assertEqual(rec.kind, "role_completed")
        self.assertEqual(rec.payload["final_outputs_hash"], "final-hash")

    # -- claim refusals ---------------------------------------------------------
    def test_stale_checkpoint_claim_refused(self):
        self.checkpoint()
        self.checkpoint(cursor=7)
        with self.assertRaises(ResumeRefused):
            self.resume.claim(self.contract, "executor", "executor-1", 2,
                              checkpoint_seq=1)

    def test_double_claim_refused(self):
        self.checkpoint()
        self.resume.claim(self.contract, "executor", "executor-1", 2)
        with self.assertRaises(ResumeRefused):
            self.resume.claim(self.contract, "executor", "executor-1", 2)

    def test_completed_slot_claim_refused(self):
        self.checkpoint()
        self.resume.complete(self.contract, "executor", "executor-1", 1,
                             "final-hash")
        with self.assertRaises(ResumeRefused):
            self.resume.claim(self.contract, "executor", "executor-1", 2)

    def test_checkpoint_after_completion_refused(self):
        self.checkpoint()
        self.resume.complete(self.contract, "executor", "executor-1", 1,
                             "final-hash")
        with self.assertRaises(ResumeRefused):
            self.checkpoint(cursor=7)

    def test_tampered_state_refused(self):
        rec = self.checkpoint()
        rec.payload["state"]["current_hash"] = "tampered"
        with self.assertRaises(ResumeRefused):
            self.resume.claim(self.contract, "executor", "executor-1", 2)

    def test_state_hash_mismatch_refused(self):
        # Planted checkpoint whose recorded state_hash does not match
        # its state (chain itself intact).
        self.eng.store.append(
            self.contract.contract_id, "role_checkpoint", "executor",
            {"version": self.contract.version,
             "contract_hash": self.contract.content_hash(),
             "role": "executor", "role_slot_id": "executor-1",
             "incarnation": 1, "checkpoint_seq": 1, "phase": "drill",
             "cursor": 6, "state": {"current_hash": "h5"},
             "state_hash": "0" * 64, "inputs_hash": "",
             "completed_step_ids": [1, 2, 3, 4, 5],
             "outputs_manifest_hash": ""},
            self.eng.clock())
        with self.assertRaises(ResumeRefused):
            self.resume.claim(self.contract, "executor", "executor-1", 2)

    def test_wrong_contract_hash_claim_refused(self):
        self.checkpoint()
        other = make_contract(title="Different content, same id/version")
        with self.assertRaises(ResumeRefused):
            self.resume.claim(other, "executor", "executor-1", 2)

    def test_wrong_contract_version_claim_refused(self):
        self.checkpoint()
        other = make_contract(version=2)
        with self.assertRaises(ResumeRefused):
            self.resume.claim(other, "executor", "executor-1", 2)

    def test_role_mismatch_claim_refused(self):
        self.checkpoint(role="executor")
        with self.assertRaises(ResumeRefused):
            self.resume.claim(self.contract, "verifier", "executor-1", 2)

    def test_incarnation_sequence_skip_refused(self):
        self.checkpoint(incarnation=1)
        with self.assertRaises(ResumeRefused):
            self.resume.claim(self.contract, "executor", "executor-1", 3)

    def test_same_incarnation_claim_refused(self):
        self.checkpoint(incarnation=1)
        with self.assertRaises(ResumeRefused):
            self.resume.claim(self.contract, "executor", "executor-1", 1)

    def test_second_rehydration_in_one_slot_refused(self):
        self.checkpoint(incarnation=1)
        self.resume.claim(self.contract, "executor", "executor-1", 2)
        self.checkpoint(incarnation=2, cursor=9)
        with self.assertRaises(ResumeRefused):
            self.resume.claim(self.contract, "executor", "executor-1", 3)

    def test_claim_without_checkpoint_refused(self):
        with self.assertRaises(ResumeRefused):
            self.resume.claim(self.contract, "executor", "executor-1", 2)

    # -- checkpoint-time state validation ---------------------------------------
    def test_oversize_state_refused_at_checkpoint(self):
        with self.assertRaises(ResumeRefused):
            self.checkpoint(state={"blob": "x" * (64 * 1024)})

    def test_non_json_state_refused_at_checkpoint(self):
        with self.assertRaises(ResumeRefused):
            self.checkpoint(state={"bad": {1, 2, 3}})

    def test_non_round_trip_state_refused_at_checkpoint(self):
        with self.assertRaises(ResumeRefused):
            self.checkpoint(state={"pair": (1, 2)})
        with self.assertRaises(ResumeRefused):
            self.checkpoint(state={1: "int key"})

    # -- blindness ----------------------------------------------------------------
    def test_opposing_role_checkpoint_read_refused_pre_freeze(self):
        self.checkpoint(role="executor", slot="executor-1")
        with self.assertRaises(AccessRefused):
            self.eng.store.read("verifier", self.contract.contract_id,
                                "role_checkpoint")

    def test_verifier_checkpoint_executor_private_pre_freeze(self):
        self.checkpoint(role="verifier", slot="verifier-1")
        with self.assertRaises(AccessRefused):
            self.eng.store.read("executor", self.contract.contract_id,
                                "role_checkpoint")

    def test_same_role_and_coordinator_checkpoint_reads_allowed(self):
        self.checkpoint(role="executor", slot="executor-1")
        own = self.eng.store.read("executor", self.contract.contract_id,
                                  "role_checkpoint")
        coord = self.eng.store.read("coordinator",
                                    self.contract.contract_id,
                                    "role_checkpoint")
        self.assertEqual(len(own), 1)
        self.assertEqual(len(coord), 1)

    def test_opposing_role_read_allowed_post_freeze(self):
        self.checkpoint(role="executor", slot="executor-1")
        self.eng.store.register_findings_freeze(self.contract.contract_id)
        records = self.eng.store.read("verifier",
                                      self.contract.contract_id,
                                      "role_checkpoint")
        self.assertEqual(len(records), 1)

    def test_unfiltered_read_does_not_leak_opposing_checkpoint(self):
        self.checkpoint(role="verifier", slot="verifier-1")
        records = self.eng.store.read("executor",
                                      self.contract.contract_id)
        self.assertEqual(
            [r for r in records if r.kind == "role_checkpoint"], [])

    # -- counting -------------------------------------------------------------------
    def test_counting_slots_vs_incarnations_with_legacy(self):
        cid = self.contract.contract_id
        clock = self.eng.clock
        # One slot, two incarnations.
        self.eng.store.append(cid, "session_invoked", "coordinator",
                              {"version": 1, "role": "executor",
                               "role_slot_id": "executor-1",
                               "incarnation": 1}, clock())
        self.eng.store.append(cid, "session_invoked", "coordinator",
                              {"version": 1, "role": "executor",
                               "role_slot_id": "executor-1",
                               "incarnation": 2}, clock())
        # Legacy record without a slot id counts one slot.
        self.eng.store.append(cid, "session_invoked", "coordinator",
                              {"version": 1, "role": "verifier"}, clock())
        # Tier ingested outputs count one slot + one incarnation each.
        self.eng.store.append(cid, "tier1_output_ingested", "qualifier",
                              {"output_hash": "a"}, clock())
        self.eng.store.append(cid, "tier2_output_ingested", "evaluator",
                              {"output_hash": "b"}, clock())
        self.checkpoint()
        self.resume.claim(self.contract, "executor", "executor-1", 2)

        accounting = slot_accounting(self.eng, self.contract)
        self.assertEqual(accounting["slots"], 4)
        self.assertEqual(accounting["incarnations"], 5)
        self.assertEqual(accounting["rehydrations"], 1)

        metrics = cost_metrics(self.eng, self.contract)
        self.assertEqual(metrics["agent_sessions"], 4)
        self.assertEqual(metrics["agent_session_incarnations"], 5)
        self.assertEqual(metrics["role_rehydrations"], 1)


if __name__ == "__main__":
    unittest.main()
