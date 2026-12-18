"""Phase 3 tests: execution interface + rehearsal gate.

Done criterion (plan §5): rehearsal catches both pilot stop defects when
replayed against the pilot's frozen planned texts. The planned texts for
interventions 10 and 12 below are the exact frozen texts from the pilot
records (~/workspace/ugc-live-pilot/evidence/execution/execute.py
INTERVENTIONS, read-only source; also 05-overview/10-verify-added.md and
06-overview/12-lead-in-added.md). The buggy body_present probe is the
pilot's original expression, added.split('\\n\\n')[1], which crashes with
IndexError on the single-paragraph intervention 12; the fixed probe is
the pilot's rehearsal fix. Synthetic contract/session otherwise; no
Notion, no real goal.
"""

import unittest

from ugqm_engine import (
    BoundaryDeclaration, ConstitutionalConstraint, Contract, Criterion,
    Engine, GoalTuple, Intervention, Status,
)
from ugqm_engine.engine import TransitionRefused, ValidationFailed
from ugqm_engine.execution import (
    BreachError, ExecutionInterface, ExecutorCheck, PlannedAction,
    simulate_render,
)

# Exact pilot frozen planned text, intervention 10 (05-overview verify).
# Chinese bold labels with fullwidth colon: landed as literal escaped
# asterisks on the public page; write returned ok, re-fetch caught it.
PILOT_10_TEXT = (
    "### 验收：就绪与完成\n\n"
    "**就绪检查：**你能说清 function calling 与 MCP 的区别（前置阅读中已说明），"
    "并能举出一个你想暴露给 Agent 的内部系统或第三方工具。\n\n"
    "**完成检查：**你能画出 Host、Client、Server 与 Tools、Resources、Prompts "
    "的关系，并指出你的企业 MCP 方案中安全架构与实施路线各自落在哪一步；"
    "可用本系列的 MCP 掌握程度自测逐项核对。")

# The authorised repair form (plain labels), as used at intervention 21.
PILOT_10_REPAIRED_TEXT = (
    "### 验收：就绪与完成\n\n"
    "就绪检查：你能说清 function calling 与 MCP 的区别（前置阅读中已说明），"
    "并能举出一个你想暴露给 Agent 的内部系统或第三方工具。\n\n"
    "完成检查：你能画出 Host、Client、Server 与 Tools、Resources、Prompts "
    "的关系，并指出你的企业 MCP 方案中安全架构与实施路线各自落在哪一步；"
    "可用本系列的 MCP 掌握程度自测逐项核对。")

# Exact pilot frozen planned text, intervention 12 (06-overview lead-in).
# Single paragraph: the original body_present probe crashed on it after
# the write landed, leaving the intervention landed-but-unrecorded.
PILOT_12_TEXT = (
    "**Concept:** Read the diagram top to bottom. A user goal enters "
    "Hermes Agent, where reasoning, planning, memory, skills, tool "
    "selection and delegation decide the next step; Hermes then acts "
    "through files, shell, GitHub, browser and MCP tools on the real "
    "world. That loop is why Hermes is presented here as an autonomous "
    "agent, not merely an IDE completion engine.")


def buggy_body_present(action, rendered):
    """Pilot's original probe: crashes IndexError on single-paragraph
    planned text (intervention 12)."""
    probe = action.planned_text.split("\n\n")[1][:40].replace("**", "")
    return probe in rendered.replace("<b>", "").replace("</b>", "")


def fixed_body_present(action, rendered):
    """Pilot's rehearsal fix: whole text when no blank-line split."""
    parts = action.planned_text.split("\n\n", 1)
    probe = (parts[1] if len(parts) > 1 else parts[0])[:40].replace("**", "")
    return probe in rendered.replace("<b>", "").replace("</b>", "")


def body_present_check(fn):
    bad = PlannedAction("planted-bad-missing-body", "-", "-",
                        planned_text="### Heading\n\nExpected body text.")
    return ExecutorCheck("body_present", fn,
                         bad_cases=[(bad, "### Heading\n\nOther text.")])


def frozen_contract():
    c = Contract(
        contract_id="synthetic-exec",
        title="Synthetic execution contract",
        goal=GoalTuple("v", "b", "t", "m", "c", "e", "d"),
        criteria=[Criterion("M1", "sections present", "section check",
                            "before/after records")],
        constitutional=[ConstitutionalConstraint(
            "No fabricated content; missing evidence blocks")],
        boundary=BoundaryDeclaration(universe="2 synthetic pages",
                                     adapter="notion",
                                     blind_spots=["outside-universe creations/edits invisible", "comments", "moves", "trash/restore", "sharing changes", "edit-and-revert", "shared-account attribution"]),
        interventions=[
            Intervention("I10", "page-05", "add verify section"),
            Intervention("I12", "page-06", "add concept lead-in"),
        ],
    )
    for q in c.questions:
        q.answer = f"answer {q.qid}"
        q.evidence_citations = [f"ev-{q.qid}"]
    eng = Engine()
    eng.register(c)
    eng.begin_qualification(c)
    eng.submit_gate1(c)
    eng.approve_gate1(c, approver="goal-giver")
    return eng, c


def pilot_actions(text10=PILOT_10_TEXT):
    return [
        PlannedAction("A10", "I10", "page-05", planned_text=text10),
        PlannedAction("A12", "I12", "page-06", planned_text=PILOT_12_TEXT),
    ]


def good_report(**over):
    report = {"action_id": "A12", "intervention_id": "I12",
              "target": "page-06", "before_ref": "sha-before",
              "after_ref": "sha-after", "diff_summary": "+2/-0",
              "rendered_text": simulate_render(PILOT_12_TEXT)}
    report.update(over)
    return report


class RehearsalPilotReplayTest(unittest.TestCase):
    """Plan §5 done criterion: both pilot stop defects caught in
    rehearsal, before any write, EXECUTING blocked."""

    def test_rehearsal_catches_both_pilot_defects(self):
        eng, c = frozen_contract()
        iface = ExecutionInterface(eng)
        result = iface.rehearse(
            c, pilot_actions(), [body_present_check(buggy_body_present)])
        self.assertFalse(result.passed)
        joined = "\n".join(result.failures)
        # Defect 1: rendering artifact in planned text #10 rejected.
        self.assertIn("rendering_artifact", joined)
        self.assertIn("A10", joined)
        # Defect 2: buggy check crashes on single-paragraph #12.
        self.assertIn("body_present crashed on planned action A12", joined)
        self.assertIn("IndexError", joined)
        # EXECUTING blocked; failure recorded bound to frozen hash.
        with self.assertRaises(TransitionRefused):
            iface.begin(c)
        self.assertEqual(c.status, Status.FROZEN)
        rec = eng.store.find(c.contract_id, "rehearsal_failed")
        self.assertEqual(len(rec), 1)
        self.assertEqual(rec[0].payload["content_hash"], c.content_hash())

    def test_fixed_tooling_and_repaired_text_pass_rehearsal(self):
        eng, c = frozen_contract()
        iface = ExecutionInterface(eng)
        result = iface.rehearse(
            c, pilot_actions(text10=PILOT_10_REPAIRED_TEXT),
            [body_present_check(fixed_body_present)])
        self.assertTrue(result.passed, result.failures)
        iface.begin(c)
        self.assertEqual(c.status, Status.EXECUTING)

    def test_executing_without_rehearsal_refused(self):
        eng, c = frozen_contract()
        with self.assertRaises(TransitionRefused):
            eng.begin_execution(c)  # Gate 1 approved, no rehearsal

    def test_failed_rehearsal_after_pass_reblocks(self):
        eng, c = frozen_contract()
        iface = ExecutionInterface(eng)
        ok = iface.rehearse(c, pilot_actions(PILOT_10_REPAIRED_TEXT),
                            [body_present_check(fixed_body_present)])
        self.assertTrue(ok.passed)
        bad = iface.rehearse(c, pilot_actions(),
                             [body_present_check(buggy_body_present)])
        self.assertFalse(bad.passed)
        with self.assertRaises(TransitionRefused):
            iface.begin(c)

    def test_planted_bad_accepted_fails_rehearsal(self):
        eng, c = frozen_contract()
        iface = ExecutionInterface(eng)
        lax = ExecutorCheck("lax", lambda a, r: True,
                            bad_cases=[(PlannedAction("bad", "-", "-"),
                                        "anything")])
        result = iface.rehearse(c, pilot_actions(PILOT_10_REPAIRED_TEXT),
                                [lax])
        self.assertFalse(result.passed)
        self.assertIn("accepted planted-bad", "\n".join(result.failures))

    def test_check_without_planted_bad_cannot_qualify(self):
        eng, c = frozen_contract()
        iface = ExecutionInterface(eng)
        bare = ExecutorCheck("bare", lambda a, r: True)
        result = iface.rehearse(c, pilot_actions(PILOT_10_REPAIRED_TEXT),
                                [bare])
        self.assertFalse(result.passed)
        self.assertIn("no planted-bad case", "\n".join(result.failures))


class ExecutionDriftTest(unittest.TestCase):
    def executing(self, **iface_kw):
        eng, c = frozen_contract()
        iface = ExecutionInterface(eng, **iface_kw)
        result = iface.rehearse(c, pilot_actions(PILOT_10_REPAIRED_TEXT),
                                [body_present_check(fixed_body_present)])
        assert result.passed, result.failures
        iface.begin(c)
        return eng, c, iface

    def test_scoped_brief_and_session_run(self):
        def fake_session(brief):
            assert brief.role == "executor"
            assert brief.content_hash
            assert {i["iid"] for i in brief.interventions} == {"I10", "I12"}
            assert brief.stop_rules and brief.constitutional
            return {"actions": [good_report()]}
        eng, c, iface = self.executing(executor_session=fake_session)
        records = iface.run_session(c)
        self.assertEqual(len(records), 1)
        self.assertEqual(records[0].kind, "executor_action")
        self.assertTrue(eng.store.verify_chain())

    def test_write_outside_universe_stopped_and_escalated(self):
        eng, c, iface = self.executing()
        with self.assertRaises(BreachError):
            iface.record_action(c, good_report(target="page-99"))
        kinds = [r.kind for r in eng.store.find(c.contract_id, "breach")]
        self.assertEqual(kinds, ["breach"])
        self.assertEqual(
            len(eng.store.find(c.contract_id, "escalation")), 1)
        # Run held: further actions refused until authorised resume.
        with self.assertRaises(BreachError):
            iface.record_action(c, good_report())
        iface.authorise_resume(c, "goal-giver", "repair authorised")
        iface.record_action(c, good_report())  # resumes cleanly

    def test_uncontracted_intervention_is_breach(self):
        eng, c, iface = self.executing()
        with self.assertRaises(BreachError):
            iface.record_action(c, good_report(intervention_id="I99"))

    def test_action_without_evidence_capture_is_breach(self):
        eng, c, iface = self.executing()
        with self.assertRaises(BreachError):
            iface.record_action(c, good_report(after_ref=""))
        self.assertEqual(
            len(eng.store.find(c.contract_id, "executor_action")), 0)

    def test_rendering_artifact_stops_run(self):
        eng, c, iface = self.executing()
        artifact = simulate_render(PILOT_10_TEXT)
        self.assertIn("\\*\\*", artifact)  # pilot artifact form
        with self.assertRaises(BreachError):
            iface.record_action(c, good_report(
                action_id="A10", intervention_id="I10", target="page-05",
                rendered_text=artifact))

    def test_missing_rendered_reread_is_breach(self):
        eng, c, iface = self.executing()
        report = good_report()
        del report["rendered_text"]
        with self.assertRaises(BreachError):
            iface.record_action(c, report)

    def test_constitutional_violation_is_breach(self):
        eng, c, iface = self.executing(
            constitutional_checker=lambda contract, report:
            ["No fabricated content; missing evidence blocks"])
        with self.assertRaises(BreachError):
            iface.record_action(c, good_report())


class RatificationTest(unittest.TestCase):
    def executing(self):
        eng, c = frozen_contract()
        iface = ExecutionInterface(eng)
        assert iface.rehearse(
            c, pilot_actions(PILOT_10_REPAIRED_TEXT),
            [body_present_check(fixed_body_present)]).passed
        iface.begin(c)
        return eng, c, iface

    def test_ratification_reconstructed_hash_bound_null_unknowns(self):
        eng, c, iface = self.executing()
        iface.report_landed_unrecorded(
            c, "I12", "write landed, check crashed before record (pilot #12)")
        rec = iface.ratify(
            c, "I12",
            evidence_refs=[{"ref": "12-lead-in-after.json",
                            "sha256": "cb5f197e"},
                           {"ref": "12-lead-in-diff.txt",
                            "sha256": "d50244a1"}],
            unknown_fields=["write_started_at", "write_finished_at"],
            known_fields={"diff": {"value": "+2/-0",
                                   "evidence_ref": "12-lead-in-diff.txt"}},
            authorisation="goal-giver ratification decision")
        self.assertTrue(rec.payload["reconstructed"])
        self.assertEqual(rec.payload["unknown_fields"],
                         {"write_started_at": None,
                          "write_finished_at": None})

    def test_ratification_without_reconstructed_marking_refused(self):
        eng, c, iface = self.executing()
        with self.assertRaises(ValidationFailed):
            iface.ratify(c, "I12",
                         evidence_refs=[{"ref": "x", "sha256": "y"}],
                         unknown_fields=[], reconstructed=False,
                         authorisation="goal-giver")

    def test_ratification_invented_unknown_refused(self):
        eng, c, iface = self.executing()
        # Known field not citing saved evidence = invented unknown.
        with self.assertRaises(ValidationFailed):
            iface.ratify(c, "I12",
                         evidence_refs=[{"ref": "x", "sha256": "y"}],
                         unknown_fields=[],
                         known_fields={"write_started_at":
                                       {"value": "2026-12-14T09:00:00Z"}},
                         authorisation="goal-giver")
        # No evidence to bind to.
        with self.assertRaises(ValidationFailed):
            iface.ratify(c, "I12", evidence_refs=[], unknown_fields=[],
                         authorisation="goal-giver")

    def test_unratified_landed_work_caps_verdict_at_inconclusive(self):
        eng, c, iface = self.executing()
        iface.report_landed_unrecorded(c, "I12", "landed, unrecorded")
        eng.begin_verification(c)
        eng.freeze_findings(c, {"M1": "pass"})
        eng.reconcile(c, divergences=[])
        with self.assertRaises(TransitionRefused):
            eng.enter_verdict(c, "PASS")
        eng.enter_verdict(c, "INCONCLUSIVE")
        self.assertEqual(c.status, Status.VERDICT)

    def test_ratified_work_lifts_cap(self):
        eng, c, iface = self.executing()
        iface.report_landed_unrecorded(c, "I12", "landed, unrecorded")
        iface.ratify(c, "I12",
                     evidence_refs=[{"ref": "after.json", "sha256": "abc"}],
                     unknown_fields=["write_started_at"],
                     authorisation="goal-giver ratification decision")
        eng.begin_verification(c)
        eng.freeze_findings(c, {"M1": "pass"})
        eng.reconcile(c, divergences=[])
        eng.enter_verdict(c, "PASS")
        self.assertEqual(c.status, Status.VERDICT)


if __name__ == "__main__":
    unittest.main()
