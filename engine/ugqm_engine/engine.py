"""State machine: transitions are the only way contract state changes, and
each transition checks its preconditions in code (plan §1, §5).

Gates enforced here, by construction:
- EXECUTING unreachable without a Gate 1 approval record bound to the
  exact frozen contract hash.
- FROZEN (and later) contract content is write-once; change forks a new
  version in DRAFT and supersedes the old, returning the goal to Gate 1.
- Verifier findings must be frozen (hash-recorded) before reconciliation;
  the evidence store lifts the verifier blind only at that freeze.
- VERDICT requires frozen findings + a reconciliation record; PASS is
  refused unless every mandatory criterion is judged pass (binary gating,
  no weighted compensation — UGC v0.1 semantics unchanged).
"""

from __future__ import annotations

import copy
from datetime import datetime, timezone

from .schema import Contract, Status, EDITABLE, TERMINAL
from .store import EvidenceStore


class TransitionRefused(Exception):
    pass


class FrozenContractError(Exception):
    pass


class ValidationFailed(Exception):
    pass


def _utcnow() -> str:
    return datetime.now(timezone.utc).isoformat()


class Engine:
    def __init__(self, store: EvidenceStore | None = None, clock=_utcnow):
        self.store = store or EvidenceStore()
        self.clock = clock
        self.contracts: dict[str, Contract] = {}  # "id@version" -> Contract

    # -- registry ------------------------------------------------------------
    @staticmethod
    def key(contract: Contract) -> str:
        return f"{contract.contract_id}@v{contract.version}"

    def register(self, contract: Contract, actor_role: str = "coordinator") -> Contract:
        k = self.key(contract)
        if k in self.contracts:
            raise ValidationFailed(f"contract already registered: {k}")
        self.contracts[k] = contract
        self.store.append(contract.contract_id, "contract_registered",
                          actor_role,
                          {"version": contract.version,
                           "content_hash": contract.content_hash(),
                           "status": contract.status.value},
                          self.clock())
        return contract

    def get(self, contract_id: str, version: int) -> Contract:
        return self.contracts[f"{contract_id}@v{version}"]

    # -- content editing / forking --------------------------------------------
    def update_content(self, contract: Contract, mutate, actor_role: str) -> Contract:
        """In-place edit, allowed only while EDITABLE. Frozen content refuses."""
        if contract.status not in EDITABLE:
            raise FrozenContractError(
                f"{self.key(contract)} is {contract.status.value}; content is "
                "write-once — fork a new version (returns to Gate 1)")
        mutate(contract)
        self.store.append(contract.contract_id, "content_updated", actor_role,
                          {"version": contract.version,
                           "content_hash": contract.content_hash()},
                          self.clock())
        return contract

    def fork(self, contract: Contract, mutate, actor_role: str) -> Contract:
        """Change a frozen/later contract: new version in DRAFT, old version
        SUPERSEDED. The new version must pass Gate 1 again."""
        new = copy.deepcopy(contract)
        new.version = contract.version + 1
        new.status = Status.DRAFT
        new.supersedes = self.key(contract)
        mutate(new)
        if contract.status not in TERMINAL:
            self._set_status(contract, Status.SUPERSEDED, actor_role,
                             {"superseded_by": self.key(new)})
        return self.register(new, actor_role)

    # -- transitions ------------------------------------------------------------
    def _set_status(self, contract: Contract, status: Status,
                    actor_role: str, extra: dict | None = None) -> None:
        old = contract.status
        contract.status = status
        payload = {"version": contract.version, "from": old.value,
                   "to": status.value, "content_hash": contract.content_hash()}
        if extra:
            payload.update(extra)
        self.store.append(contract.contract_id, "transition", actor_role,
                          payload, self.clock())

    def _require(self, contract: Contract, allowed: set, action: str) -> None:
        if contract.status not in allowed:
            raise TransitionRefused(
                f"{action} refused: {self.key(contract)} is "
                f"{contract.status.value}, requires "
                f"{'/'.join(sorted(s.value for s in allowed))}")

    def begin_qualification(self, contract: Contract, actor_role: str = "qualifier"):
        self._require(contract, {Status.DRAFT}, "begin_qualification")
        self._set_status(contract, Status.QUALIFYING, actor_role)
        return contract

    def mark_unqualifiable(self, contract: Contract, reason: str,
                           actor_role: str = "qualifier"):
        self._require(contract, {Status.DRAFT, Status.QUALIFYING,
                                 Status.GATE1_PENDING}, "mark_unqualifiable")
        if not reason.strip():
            raise ValidationFailed("UNQUALIFIABLE requires a recorded reason")
        self._set_status(contract, Status.UNQUALIFIABLE, actor_role,
                         {"reason": reason})
        return contract

    def submit_gate1(self, contract: Contract, actor_role: str = "qualifier"):
        self._require(contract, {Status.QUALIFYING}, "submit_gate1")
        problems = contract.qualification_problems()
        if problems:
            raise ValidationFailed(
                "not ready for Gate 1: " + "; ".join(problems))
        self._set_status(contract, Status.GATE1_PENDING, actor_role)
        return contract

    def approve_gate1(self, contract: Contract, approver: str):
        """Goal giver approval, bound to the exact content hash; freezes."""
        self._require(contract, {Status.GATE1_PENDING}, "approve_gate1")
        self.store.append(contract.contract_id, "gate1_approval", "goal_giver",
                          {"version": contract.version, "approver": approver,
                           "content_hash": contract.content_hash()},
                          self.clock())
        self._set_status(contract, Status.FROZEN, "goal_giver")
        return contract

    def record_rehearsal(self, contract: Contract, passed: bool,
                         failures: list, checks: list | None = None,
                         actions: list | None = None,
                         actor_role: str = "coordinator"):
        """No-write rehearsal result (clause 1), bound to the exact frozen
        hash. EXECUTING requires the latest rehearsal for that hash to
        have passed — a later failed rehearsal re-blocks execution."""
        self._require(contract, {Status.FROZEN}, "record_rehearsal")
        return self.store.append(
            contract.contract_id,
            "rehearsal_passed" if passed else "rehearsal_failed",
            actor_role,
            {"version": contract.version,
             "content_hash": contract.content_hash(),
             "failures": list(failures),
             "checks": checks or [], "actions": actions or []},
            self.clock())

    def begin_execution(self, contract: Contract, actor_role: str = "executor"):
        self._require(contract, {Status.FROZEN}, "begin_execution")
        approvals = [r for r in self.store.find(contract.contract_id,
                                                "gate1_approval")
                     if r.payload.get("version") == contract.version
                     and r.payload.get("content_hash") == contract.content_hash()]
        if not approvals:
            raise TransitionRefused(
                "execution refused: no Gate 1 approval bound to the exact "
                f"frozen hash of {self.key(contract)}")
        rehearsals = [r for r in self.store.find(contract.contract_id,
                                                 "rehearsal_passed")
                      + self.store.find(contract.contract_id,
                                        "rehearsal_failed")
                      if r.payload.get("version") == contract.version
                      and r.payload.get("content_hash")
                      == contract.content_hash()]
        if contract.baseline_content_spec:
            # Fix 2: baseline content must be captured before EXECUTING,
            # recorded in the store during qualification — a baseline
            # captured after execution starts is not a before picture.
            if not contract.baseline_freeze or not self.store.find(
                    contract.contract_id, "baseline_freeze"):
                raise TransitionRefused(
                    "execution refused: baseline content spec declared "
                    "but no baseline freeze captured before EXECUTING "
                    "(Fix 2 capture-before-executing)")
        rehearsals.sort(key=lambda r: r.seq)
        if not rehearsals or rehearsals[-1].kind != "rehearsal_passed":
            raise TransitionRefused(
                "execution refused: no passed no-write rehearsal bound to "
                f"the exact frozen hash of {self.key(contract)} "
                "(tooling qualification, clause 1)")
        self._set_status(contract, Status.EXECUTING, actor_role)
        return contract

    def record_executor_evidence(self, contract: Contract, payload: dict,
                                 actor_role: str = "executor"):
        self._require(contract, {Status.EXECUTING}, "record_executor_evidence")
        return self.store.append(contract.contract_id, "executor_evidence",
                                 actor_role, payload, self.clock())

    def begin_verification(self, contract: Contract, actor_role: str = "verifier"):
        self._require(contract, {Status.EXECUTING}, "begin_verification")
        self._set_status(contract, Status.VERIFYING, actor_role)
        return contract

    def freeze_findings(self, contract: Contract, findings: dict,
                        actor_role: str = "verifier",
                        detail: dict | None = None):
        """findings: {criterion_id: "pass"|"fail"|"inconclusive", ...} plus
        any narrative under other keys. detail (Phase 4): structured
        findings, claims/non-claims, and their hash, recorded with the
        freeze so tampering afterwards is detectable. Hash-recorded;
        lifts verifier blind."""
        self._require(contract, {Status.VERIFYING}, "freeze_findings")
        if self.store.findings_frozen(contract.contract_id):
            raise TransitionRefused("findings already frozen for "
                                    f"{contract.contract_id}")
        payload = {"version": contract.version, "findings": findings}
        if detail is not None:
            payload["detail"] = detail
        rec = self.store.append(contract.contract_id, "findings_frozen",
                                actor_role, payload, self.clock())
        self.store.register_findings_freeze(contract.contract_id)
        return rec

    def reconcile(self, contract: Contract, divergences: list,
                  actor_role: str = "verifier"):
        self._require(contract, {Status.VERIFYING}, "reconcile")
        if not self.store.findings_frozen(contract.contract_id):
            raise TransitionRefused(
                "reconciliation refused: findings not frozen for "
                f"{contract.contract_id}")
        return self.store.append(contract.contract_id, "reconciliation",
                                 actor_role,
                                 {"version": contract.version,
                                  "divergences": divergences},
                                 self.clock())

    def enter_verdict(self, contract: Contract, verdict: str,
                      actor_role: str = "verifier"):
        self._require(contract, {Status.VERIFYING}, "enter_verdict")
        if verdict not in {"PASS", "FAIL", "INCONCLUSIVE"}:
            raise ValidationFailed(f"invalid verdict: {verdict}")
        frozen = self.store.find(contract.contract_id, "findings_frozen")
        recon = self.store.find(contract.contract_id, "reconciliation")
        if not frozen or not recon:
            raise TransitionRefused(
                "verdict refused: requires frozen findings and a "
                "reconciliation record")
        # Clause 2: unratified landed-but-unrecorded work caps the
        # verdict at INCONCLUSIVE.
        ratified = {r.payload.get("intervention_id") for r in
                    self.store.find(contract.contract_id, "ratification")}
        unratified = [r.payload.get("intervention_id") for r in
                       self.store.find(contract.contract_id,
                                       "landed_unrecorded")
                       if r.payload.get("intervention_id") not in ratified]
        if unratified and verdict != "INCONCLUSIVE":
            raise TransitionRefused(
                f"{verdict} refused: unratified landed-but-unrecorded work "
                f"on {unratified} caps the verdict at INCONCLUSIVE "
                "(ratification, clause 2)")
        if verdict == "PASS":
            findings = frozen[-1].payload["findings"]
            not_pass = [c.cid for c in contract.criteria if c.mandatory
                        and findings.get(c.cid) != "pass"]
            if not_pass:
                raise TransitionRefused(
                    "PASS refused: mandatory criteria not judged pass: "
                    + ", ".join(not_pass)
                    + " (binary gating; no compensation)")
        self.store.append(contract.contract_id, "verdict", actor_role,
                          {"version": contract.version, "verdict": verdict},
                          self.clock())
        self._set_status(contract, Status.VERDICT, actor_role,
                         {"verdict": verdict})
        return contract
