"""Execution interface + no-write rehearsal gate (plan §1, §2, §5 Phase 3).

Execution stays agent-operated inside the frozen contract; the engine does
not perform domain writes itself. What the engine mechanises:

- Scoped executor briefs generated from the frozen contract. Session
  invocation is a callable interface (brief -> list of action reports);
  no model client is embedded, tests use scripted fakes.
- Tooling qualification / no-write rehearsal (clause 1): before EXECUTING,
  every executor check is rehearsed against the frozen planned actions —
  planned-good must be accepted, planted-bad must be rejected, a check
  that crashes fails rehearsal. The result is an evidence record bound to
  the frozen contract hash; the state machine refuses EXECUTING without a
  passed rehearsal as the latest rehearsal record for that hash. The two
  pilot stop defects are the design cases: a rendering artifact in planned
  text (Chinese bold labels with fullwidth colon landing as literal
  escaped asterisks) and a check crashing on single-paragraph planned
  text (the old body_present probe). Both are deterministically reachable
  from the planned texts, so rehearsal catches them before any write.
- Per-action evidence capture + drift checks: every action is recorded in
  the hash-chained store with before/after references; an action without
  evidence capture, outside the contracted universe/interventions, or
  violating a constitutional constraint is a breach — the run is held and
  an escalation record written. Escalation is a state, not an
  improvisation; resume needs a recorded goal-giver authorisation.
- Rendering/output quality (clause 3): each action's rendered result is
  re-read via a checker callable and checked for markup artifacts; an
  artifact stops the run before repetition.
- Ratification (clause 2): landed-but-unrecorded work is ratified only as
  an explicitly RECONSTRUCTED record, hash-bound to saved evidence, with
  unknown fields recorded as null — never invented. Unratified landed
  work caps the verdict at INCONCLUSIVE (enforced in the state machine).
"""

from __future__ import annotations

import hashlib
import re
from dataclasses import dataclass, field

from .engine import TransitionRefused, ValidationFailed
from .placement import rehearse_placement
from .schema import Contract, Status


class BreachError(Exception):
    """Protocol breach during execution: run held, escalation recorded."""


# ---------------------------------------------------------------------------
# Planned actions and executor checks
# ---------------------------------------------------------------------------

@dataclass
class PlannedAction:
    """One planned executor action, frozen before rehearsal. Planned text
    is executor tooling/planning, not contracted content: fixing it to
    pass rehearsal is permitted; changing contracted content is not
    (clause 1)."""
    action_id: str
    intervention_id: str
    target: str                # contracted object (page/file id)
    planned_text: str = ""     # exact text to be written, if textual
    description: str = ""


@dataclass
class ExecutorCheck:
    """A check the executor will rely on after each write.

    fn(action, rendered_text) -> bool: True = outcome acceptable.
    bad_cases: (action, rendered_text) planted-bad outcomes of the kind
    the check exists to catch; rehearsal requires fn to reject each.
    A check with no planted-bad case cannot be qualified (clause 1c)."""
    name: str
    fn: object                 # callable(PlannedAction, str) -> bool
    bad_cases: list = field(default_factory=list)


@dataclass
class RehearsalResult:
    passed: bool
    failures: list = field(default_factory=list)  # human-readable, recorded
    checks_run: int = 0
    actions_rehearsed: int = 0


@dataclass
class ExecutorBrief:
    """Scoped brief generated from the frozen contract."""
    role: str                  # "executor"
    contract_id: str
    contract_version: int
    content_hash: str
    instructions: str
    interventions: list        # [{iid, target, description}]
    universe: str
    blind_spots: list
    constitutional: list       # [statement]
    evidence_requirements: list  # per-criterion evidence requirement
    stop_rules: list
    output_schema: dict


EXECUTOR_OUTPUT_SCHEMA = {
    "actions": [{
        "action_id": "str, from the brief's planned actions",
        "intervention_id": "str",
        "target": "str, contracted object written",
        "before_ref": "str, hash/reference of state before the write",
        "after_ref": "str, hash/reference of state after the write",
        "diff_summary": "str",
    }],
}

STOP_RULES = [
    "Write only to contracted targets, only the contracted interventions.",
    "Record before/after evidence for every action as it lands; an action "
    "without evidence capture is a breach.",
    "Re-read the rendered result after every write; a markup/rendering "
    "artifact stops the run before repetition — do not repair unasked.",
    "Any check failure, out-of-scope need, or landed-but-unrecorded work "
    "stops the run and escalates; never improvise around the contract.",
    "Constitutional constraints are immutable by agent; no trade-off "
    "against them is authorised.",
]


# ---------------------------------------------------------------------------
# Rendering model + artifact check (clause 3)
# ---------------------------------------------------------------------------

# Pilot-observed renderer behaviour (2026-12-14, intervention 10): a bold
# label whose closing ** follows a fullwidth colon (**就绪检查：**) failed
# to parse and landed as literal escaped asterisks (\*\*就绪检查：\*\*),
# while **Concept:** rendered cleanly. The simulation encodes exactly that
# observed failure mode so rehearsal rejects such planned text pre-write.
_BOLD = re.compile(r"\*\*(.+?)\*\*", re.DOTALL)


def simulate_render(planned_text: str) -> str:
    """No-write simulation of the rendered form of planned text."""
    def _render(m: re.Match) -> str:
        inner = m.group(1)
        if inner.endswith("："):  # fullwidth colon: pilot artifact mode
            return "\\*\\*" + inner + "\\*\\*"
        return "<b>" + inner + "</b>"
    return _BOLD.sub(_render, planned_text)


def rendering_artifact_check(action: PlannedAction, rendered: str) -> bool:
    """Clause 3 check: rendered result carries no markup artifact —
    no literal escaped asterisks, no unrendered bold markers."""
    return "\\*\\*" not in rendered and "**" not in rendered


def _artifact_bad_case() -> tuple:
    bad = PlannedAction("planted-bad-artifact", "-", "-",
                        planned_text="**检查：**planted bad")
    return (bad, simulate_render(bad.planned_text))


BUILTIN_CHECKS = [
    ExecutorCheck("rendering_artifact", rendering_artifact_check,
                  bad_cases=[_artifact_bad_case()]),
]


def _text_hash(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


# ---------------------------------------------------------------------------
# Execution interface
# ---------------------------------------------------------------------------

class ExecutionInterface:
    """Drives one executor session inside a frozen contract.

    executor_session: callable(ExecutorBrief) -> {"actions": [report, ...]}
    render_checker: callable(action_report) -> rendered text re-read after
        the write (clause 3). If None, the report's own "rendered_text"
        field is used; if neither is available the action is a breach —
        a write returning success is not evidence the output is correct.
    constitutional_checker: optional callable(contract, report) -> list of
        violated constitutional statements (semantic judgement stays with
        the checker; the engine enforces the stop).
    """

    def __init__(self, engine, executor_session=None, render_checker=None,
                 constitutional_checker=None):
        self.engine = engine
        self.executor_session = executor_session
        self.render_checker = render_checker
        self.constitutional_checker = constitutional_checker
        self._held: set = set()  # contract keys with a held run

    # -- brief ----------------------------------------------------------------
    def executor_brief(self, contract: Contract) -> ExecutorBrief:
        if contract.status not in (Status.FROZEN, Status.EXECUTING):
            raise TransitionRefused(
                f"executor brief refused: {contract.contract_id} is "
                f"{contract.status.value}, requires FROZEN")
        return ExecutorBrief(
            role="executor",
            contract_id=contract.contract_id,
            contract_version=contract.version,
            content_hash=contract.content_hash(),
            instructions=(
                "Execute only the contracted interventions, inside the "
                "declared universe, under the stop rules. Return one "
                "action report per write with before/after evidence "
                "references, in output_schema. Stop and escalate on any "
                "breach condition; never improvise around the contract."),
            interventions=[{"iid": i.iid, "target": i.target,
                            "description": i.description}
                           for i in contract.interventions],
            universe=contract.boundary.universe if contract.boundary else "",
            blind_spots=(list(contract.boundary.blind_spots)
                         if contract.boundary else []),
            constitutional=[c.statement for c in contract.constitutional],
            evidence_requirements=[f"{c.cid}: {c.evidence_requirement}"
                                   for c in contract.criteria],
            stop_rules=list(STOP_RULES),
            output_schema=EXECUTOR_OUTPUT_SCHEMA)

    # -- rehearsal gate (clause 1) ---------------------------------------------
    def rehearse(self, contract: Contract, actions: list,
                 checks: list, placement_fn=None) -> RehearsalResult:
        """No-write rehearsal of executor checks against frozen planned
        actions. Planned-good must be accepted, planted-bad rejected, a
        crashing check fails. Result recorded bound to the contract hash;
        EXECUTING requires the latest rehearsal for that hash to pass."""
        if contract.status != Status.FROZEN:
            raise TransitionRefused(
                f"rehearsal refused: {contract.contract_id} is "
                f"{contract.status.value}, requires FROZEN (Gate 1 first)")
        failures = []
        # Fix 1: generated placement traps. A contract declaring
        # placement rules cannot qualify executor tooling without a
        # placement function rehearsed against the generated trap set.
        for rule in contract.placement_rules:
            if placement_fn is None:
                failures.append(
                    f"placement rule {rule.rule_id}: no placement "
                    "function supplied for generated-trap rehearsal — "
                    "cannot be qualified (fix phase Fix 1)")
            else:
                failures += rehearse_placement(rule, placement_fn)
        all_checks = list(checks) + BUILTIN_CHECKS
        for check in all_checks:
            if not check.bad_cases:
                failures.append(
                    f"check {check.name}: no planted-bad case — cannot be "
                    "qualified (clause 1c)")
            for action in actions:
                rendered = simulate_render(action.planned_text)
                try:
                    accepted = check.fn(action, rendered)
                except Exception as exc:  # crash in rehearsal = defect found
                    failures.append(
                        f"check {check.name} crashed on planned action "
                        f"{action.action_id}: {type(exc).__name__}: {exc}")
                    continue
                if not accepted:
                    failures.append(
                        f"check {check.name} rejected planned action "
                        f"{action.action_id} (planned-good must be accepted; "
                        "fix the planned text/tooling, not the contract)")
            for bad_action, bad_rendered in check.bad_cases:
                try:
                    accepted = check.fn(bad_action, bad_rendered)
                except Exception as exc:
                    failures.append(
                        f"check {check.name} crashed on planted-bad case "
                        f"{bad_action.action_id}: {type(exc).__name__}: {exc}")
                    continue
                if accepted:
                    failures.append(
                        f"check {check.name} accepted planted-bad case "
                        f"{bad_action.action_id} — misjudges the defect it "
                        "exists to catch")
        result = RehearsalResult(passed=not failures, failures=failures,
                                 checks_run=len(all_checks),
                                 actions_rehearsed=len(actions))
        self.engine.record_rehearsal(contract, result.passed, failures,
                                     checks=[c.name for c in all_checks],
                                     actions=[a.action_id for a in actions])
        return result

    def begin(self, contract: Contract) -> Contract:
        """EXECUTING transition; state machine enforces Gate 1 approval +
        passed rehearsal, both bound to the exact frozen hash."""
        return self.engine.begin_execution(contract)

    # -- per-action capture, drift checks, stop-on-breach -----------------------
    def record_action(self, contract: Contract, report: dict) -> object:
        """Ingest one executor action report. Drift/evidence/rendering
        breach holds the run, writes breach + escalation records, and
        raises BreachError. Returns the evidence record on success."""
        if contract.status != Status.EXECUTING:
            raise TransitionRefused(
                f"record_action refused: {contract.contract_id} is "
                f"{contract.status.value}, requires EXECUTING")
        key = self.engine.key(contract)
        if key in self._held:
            raise BreachError(
                f"run held for {key}: resume requires recorded goal-giver "
                "authorisation")
        problems = self._drift_problems(contract, report)
        if problems:
            self._breach(contract, report, problems)
        # Clause 3: re-read rendered result, artifact stops the run.
        rendered = None
        if self.render_checker is not None:
            rendered = self.render_checker(report)
        elif report.get("rendered_text") is not None:
            rendered = report["rendered_text"]
        if rendered is None:
            self._breach(contract, report, [
                "no rendered re-read available — a write returning success "
                "is not evidence the output is correct (clause 3)"])
        probe = PlannedAction(report.get("action_id", "?"),
                              report.get("intervention_id", "?"),
                              report.get("target", "?"))
        if not rendering_artifact_check(probe, rendered):
            self._breach(contract, report, [
                "rendering artifact in re-read result (literal escaped "
                "asterisks / unrendered markup) — stop before repetition "
                "(clause 3)"])
        return self.engine.store.append(
            contract.contract_id, "executor_action", "executor",
            {"version": contract.version,
             "action_id": report.get("action_id"),
             "intervention_id": report.get("intervention_id"),
             "target": report.get("target"),
             "before_ref": report.get("before_ref"),
             "after_ref": report.get("after_ref"),
             "diff_summary": report.get("diff_summary", ""),
             "rendered_hash": _text_hash(rendered)},
            self.engine.clock())

    def _drift_problems(self, contract: Contract, report: dict) -> list:
        problems = []
        # Evidence capture is mandatory per action.
        for ref in ("before_ref", "after_ref"):
            if not str(report.get(ref, "")).strip():
                problems.append(
                    f"action {report.get('action_id')}: no {ref} — action "
                    "without evidence capture is a breach")
        # Inside contracted universe / interventions.
        by_iid = {i.iid: i for i in contract.interventions}
        iid = report.get("intervention_id")
        if iid not in by_iid:
            problems.append(
                f"action {report.get('action_id')}: intervention {iid!r} "
                "is not contracted — outside the contracted universe")
        elif report.get("target") != by_iid[iid].target:
            problems.append(
                f"action {report.get('action_id')}: target "
                f"{report.get('target')!r} != contracted target "
                f"{by_iid[iid].target!r} for {iid} — write outside "
                "contracted universe")
        # Constitutional constraints.
        declared = report.get("violates_constitutional") or []
        if declared:
            problems.append(
                "constitutional constraint violation declared: "
                + "; ".join(declared))
        if self.constitutional_checker is not None:
            for statement in self.constitutional_checker(contract, report):
                problems.append(
                    f"constitutional constraint violated: {statement}")
        return problems

    def _breach(self, contract: Contract, report: dict, problems: list):
        self._held.add(self.engine.key(contract))
        self.engine.store.append(
            contract.contract_id, "breach", "coordinator",
            {"version": contract.version,
             "action_id": report.get("action_id"),
             "intervention_id": report.get("intervention_id"),
             "target": report.get("target"),
             "problems": problems},
            self.engine.clock())
        self.engine.store.append(
            contract.contract_id, "escalation", "coordinator",
            {"version": contract.version,
             "reason": "protocol breach; run held pending goal-giver "
                       "decision",
             "problems": problems},
            self.engine.clock())
        raise BreachError(
            f"breach on {self.engine.key(contract)}: " + "; ".join(problems))

    def authorise_resume(self, contract: Contract, approver: str,
                         note: str) -> None:
        """Goal-giver authorisation to resume a held run (e.g. repair as
        completion of the same intervention, clause 3). Recorded."""
        key = self.engine.key(contract)
        if key not in self._held:
            raise ValidationFailed(f"run not held for {key}")
        self.engine.store.append(
            contract.contract_id, "resume_authorisation", "goal_giver",
            {"version": contract.version, "approver": approver,
             "note": note},
            self.engine.clock())
        self._held.discard(key)

    def run_session(self, contract: Contract) -> list:
        """Issue the scoped brief to the executor session callable and
        ingest its action reports one by one (breach stops ingestion)."""
        if self.executor_session is None:
            raise ValidationFailed("no executor session callable configured")
        brief = self.executor_brief(contract)
        output = self.executor_session(brief)
        if not isinstance(output, dict) or not isinstance(
                output.get("actions"), list):
            raise ValidationFailed(
                "executor session returned malformed output (expected "
                "{'actions': [...]})")
        records = []
        for report in output["actions"]:
            records.append(self.record_action(contract, report))
        return records

    # -- ratification (clause 2) --------------------------------------------------
    def report_landed_unrecorded(self, contract: Contract,
                                 intervention_id: str, detail: str):
        """Record that work landed but was not recorded. Until ratified,
        the verdict is capped at INCONCLUSIVE (state machine enforces)."""
        return self.engine.store.append(
            contract.contract_id, "landed_unrecorded", "coordinator",
            {"version": contract.version,
             "intervention_id": intervention_id, "detail": detail},
            self.engine.clock())

    def ratify(self, contract: Contract, intervention_id: str,
               evidence_refs: list, unknown_fields: list,
               known_fields: dict | None = None,
               reconstructed: bool = True,
               authorisation: str = ""):
        """Ratify landed-but-unrecorded work from saved primary evidence.
        Only as an explicitly RECONSTRUCTED record, hash-bound to that
        evidence; unknown fields recorded as null, never invented. A
        known field must cite one of the evidence refs; an unknown field
        carrying a value is an invented unknown and is refused."""
        if reconstructed is not True:
            raise ValidationFailed(
                "ratification refused: record must be explicitly marked "
                "RECONSTRUCTED (clause 2)")
        if not evidence_refs:
            raise ValidationFailed(
                "ratification refused: no saved primary evidence to bind to")
        for ref in evidence_refs:
            if not isinstance(ref, dict) or not ref.get("ref") \
                    or not ref.get("sha256"):
                raise ValidationFailed(
                    "ratification refused: each evidence ref needs ref + "
                    f"sha256 (hash-bound), got {ref!r}")
        known = known_fields or {}
        overlap = set(known) & set(unknown_fields)
        if overlap:
            raise ValidationFailed(
                f"ratification refused: fields both known and unknown: "
                f"{sorted(overlap)}")
        ref_ids = {r["ref"] for r in evidence_refs}
        for fname, fval in known.items():
            if not isinstance(fval, dict) or fval.get("evidence_ref") \
                    not in ref_ids:
                raise ValidationFailed(
                    f"ratification refused: known field {fname!r} does not "
                    "cite saved evidence — unknowns are recorded as null, "
                    "never invented")
        if not authorisation.strip():
            raise ValidationFailed(
                "ratification refused: goal-giver decision item unless the "
                "contract pre-authorises the exact conditions — record the "
                "authorisation")
        return self.engine.store.append(
            contract.contract_id, "ratification", "coordinator",
            {"version": contract.version,
             "intervention_id": intervention_id,
             "reconstructed": True,
             "evidence_refs": evidence_refs,
             "known_fields": known,
             "unknown_fields": {f: None for f in unknown_fields},
             "authorisation": authorisation},
            self.engine.clock())
