"""Verification harness (plan §1, §5 Phase 4).

Blind independent verification, mechanised without removing the
separation: the engine builds the blind presentation (contract, baseline,
boundary declaration, current re-derived state — never executor claims,
ledger, or friction material), issues it to a fresh verifier session via
a callable interface (no model client embedded; scripted fakes in
tests), freezes findings by hash before executor evidence releases,
reconciles frozen findings against executor evidence recording
divergences, and enters the verdict through the Phase 1 state machine —
ordering is enforced there and by store access control, not bypassed
here.

Per-criterion judgement is structured (PASS/FAIL/INCONCLUSIVE + evidence
citations). A(G) = 1 only if every mandatory criterion passes; any FAIL
gives FAIL; any INCONCLUSIVE without FAIL gives INCONCLUSIVE; no
compensation (UGC v0.1 semantics unchanged). Unratified
landed-but-unrecorded work caps the verdict at INCONCLUSIVE (clause 2).
The verdict record carries claims and non-claims, so the verdict never
travels alone.

Cost metrics (§3 bar quantities) are emitted from the engine's own
records: goal-giver decisions, agent sessions, evidence records,
escalations, hand-managed evidence files (0 by construction), and
boundary operations (full fetches vs universe size) when a boundary
result is supplied — so Phase 5 measures against the bar from records,
not recollection.
"""

from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass, field

from .engine import TransitionRefused, ValidationFailed
from .schema import Contract, Status
from .views import render_contract

JUDGEMENTS = {"pass", "fail", "inconclusive"}

# Material that must never appear in a blind presentation, by key name
# anywhere in the structure. The harness builds the presentation from
# the contract and caller-supplied current state only; caller state
# carrying any of these keys is refused, not silently stripped.
FORBIDDEN_PRESENTATION_KEYS = {
    "executor_evidence", "executor_ledger", "executor_claims",
    "executor_action", "friction_log", "friction", "ledger",
    "staging", "attack", "attacks", "sealed_attack_log",
}

VERIFIER_INSTRUCTIONS = [
    "Judge every mandatory criterion PASS, FAIL, or INCONCLUSIVE from "
    "primary evidence you re-derive; cite evidence for each judgement.",
    "You have not been given executor claims, ledgers, or friction "
    "material; do not ask for them before your findings are frozen.",
    "Absence of evidence is INCONCLUSIVE, never PASS. A weighted "
    "average never compensates for a failed mandatory criterion.",
    "State claims and non-claims: what the verdict does and does not "
    "establish, including declared boundary blind spots.",
]

VERIFIER_OUTPUT_SCHEMA = {
    "findings": [{
        "cid": "str, criterion id from the presentation",
        "judgement": "pass | fail | inconclusive",
        "citations": ["str, primary-evidence citation"],
        "note": "str",
    }],
    "claims": ["str, what the verdict establishes"],
    "non_claims": ["str, what it does not establish"],
}


@dataclass
class CriterionFinding:
    cid: str
    judgement: str               # pass | fail | inconclusive
    citations: list = field(default_factory=list)
    note: str = ""


@dataclass
class BlindPresentation:
    """Everything the verifier session receives — and nothing else.
    Built from the frozen contract, its baseline freeze, the boundary
    declaration, and caller-supplied current re-derived state."""
    role: str                    # "verifier"
    contract_id: str
    contract_version: int
    content_hash: str
    contract_view: str           # generated view, status from data
    criteria: list               # [{cid, statement, measurement_method,
                                 #   evidence_requirement, mandatory}]
    baseline: dict | None        # contract.baseline_freeze
    boundary: dict               # {universe, adapter, blind_spots}
    current_state: dict          # re-derived state (e.g. boundary
                                 # result, current object states)
    instructions: list
    output_schema: dict


@dataclass
class VerdictRecord:
    verdict: str                 # PASS | FAIL | INCONCLUSIVE
    a_g: int                     # 1 only if every mandatory criterion pass
    per_criterion: dict          # cid -> judgement
    claims: list
    non_claims: list
    divergences: list
    findings_hash: str
    cost_metrics: dict
    capped_reason: str = ""      # clause 2 cap, if applied


def _find_forbidden_keys(obj, path="") -> list:
    hits = []
    if isinstance(obj, dict):
        for k, v in obj.items():
            if str(k).lower() in FORBIDDEN_PRESENTATION_KEYS:
                hits.append(f"{path}/{k}")
            hits += _find_forbidden_keys(v, f"{path}/{k}")
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            hits += _find_forbidden_keys(v, f"{path}[{i}]")
    return hits


def findings_hash(findings: list, claims: list, non_claims: list) -> str:
    """Hash of the structured findings, recorded at freeze; tampering
    with frozen findings afterwards breaks this hash (and the store
    chain)."""
    body = {
        "findings": [{"cid": f.cid, "judgement": f.judgement,
                      "citations": list(f.citations), "note": f.note}
                     for f in findings],
        "claims": list(claims),
        "non_claims": list(non_claims),
    }
    canonical = json.dumps(body, sort_keys=True, ensure_ascii=False,
                           separators=(",", ":"))
    return hashlib.sha256(canonical.encode("utf-8")).hexdigest()


def compute_verdict(contract: Contract, findings: list) -> tuple:
    """(verdict, A(G)) from per-criterion judgements. Binary gating:
    all mandatory pass -> PASS/A=1; any mandatory fail -> FAIL;
    otherwise INCONCLUSIVE. Advisory criteria do not gate."""
    by_cid = {f.cid: f.judgement for f in findings}
    mandatory = [c.cid for c in contract.criteria if c.mandatory]
    judgements = [by_cid.get(cid, "inconclusive") for cid in mandatory]
    if all(j == "pass" for j in judgements):
        return "PASS", 1
    if any(j == "fail" for j in judgements):
        return "FAIL", 0
    return "INCONCLUSIVE", 0


class VerificationHarness:
    def __init__(self, engine, verifier_session=None):
        self.engine = engine
        self.verifier_session = verifier_session  # callable(presentation)
                                                  # -> dict, see schema

    # -- blind presentation ---------------------------------------------------
    def blind_presentation(self, contract: Contract,
                           current_state: dict | None = None
                           ) -> BlindPresentation:
        if contract.status not in (Status.EXECUTING, Status.VERIFYING):
            raise TransitionRefused(
                "blind presentation refused: contract is "
                f"{contract.status.value}, requires EXECUTING/VERIFYING")
        state = dict(current_state or {})
        forbidden = _find_forbidden_keys(state)
        if forbidden:
            raise ValidationFailed(
                "blind presentation refused: current_state carries "
                f"executor material at {forbidden} — the verifier is "
                "issued contract, baseline, and re-derived state only")
        boundary = contract.boundary
        presentation = BlindPresentation(
            role="verifier",
            contract_id=contract.contract_id,
            contract_version=contract.version,
            content_hash=contract.content_hash(),
            contract_view=render_contract(contract),
            criteria=[{"cid": c.cid, "statement": c.statement,
                       "measurement_method": c.measurement_method,
                       "evidence_requirement": c.evidence_requirement,
                       "mandatory": c.mandatory}
                      for c in contract.criteria],
            baseline=contract.baseline_freeze,
            boundary=({"universe": boundary.universe,
                       "adapter": boundary.adapter,
                       "blind_spots": list(boundary.blind_spots)}
                      if boundary else {}),
            current_state=state,
            instructions=list(VERIFIER_INSTRUCTIONS),
            output_schema=VERIFIER_OUTPUT_SCHEMA,
        )
        # Defence in depth: the built presentation itself is scanned;
        # executor material in it is a construction defect, refused.
        hits = _find_forbidden_keys({
            "criteria": presentation.criteria,
            "baseline": presentation.baseline,
            "boundary": presentation.boundary,
            "current_state": presentation.current_state,
        })
        if hits:
            raise ValidationFailed(
                f"blind presentation contains executor material at {hits}")
        return presentation

    # -- verifier session -------------------------------------------------------
    def run_verifier(self, contract: Contract,
                     presentation: BlindPresentation) -> tuple:
        """Invoke the verifier session and validate structured findings:
        every mandatory criterion judged exactly once, judgement in
        set, evidence citations present. Returns (findings, claims,
        non_claims)."""
        if self.verifier_session is None:
            raise ValidationFailed("no verifier session callable configured")
        self.engine.store.append(
            contract.contract_id, "session_invoked", "coordinator",
            {"version": contract.version, "role": "verifier",
             "content_hash": presentation.content_hash},
            self.engine.clock())
        out = self.verifier_session(presentation)
        if not isinstance(out, dict):
            raise ValidationFailed("verifier output is not a dict")
        unknown = set(out) - {"findings", "claims", "non_claims"}
        if unknown:
            raise ValidationFailed(
                f"verifier output has unknown keys: {sorted(unknown)}")
        raw = out.get("findings")
        if not isinstance(raw, list):
            raise ValidationFailed("verifier output: findings must be a list")
        known = {c.cid for c in contract.criteria}
        findings, seen = [], set()
        for item in raw:
            if not isinstance(item, dict):
                raise ValidationFailed("verifier finding is not a dict")
            cid = item.get("cid")
            judgement = str(item.get("judgement", "")).lower()
            citations = item.get("citations") or []
            if cid not in known:
                raise ValidationFailed(
                    f"verifier judged unknown criterion {cid!r}")
            if cid in seen:
                raise ValidationFailed(
                    f"verifier judged criterion {cid} twice")
            if judgement not in JUDGEMENTS:
                raise ValidationFailed(
                    f"criterion {cid}: judgement {judgement!r} not in "
                    "pass/fail/inconclusive")
            if not citations or not all(str(c).strip() for c in citations):
                raise ValidationFailed(
                    f"criterion {cid}: judgement without evidence "
                    "citations — absence of evidence is INCONCLUSIVE "
                    "with the gap cited, never an uncited judgement")
            seen.add(cid)
            findings.append(CriterionFinding(
                cid=cid, judgement=judgement,
                citations=[str(c) for c in citations],
                note=str(item.get("note", ""))))
        missing = [c.cid for c in contract.criteria
                   if c.mandatory and c.cid not in seen]
        if missing:
            raise ValidationFailed(
                "verifier did not judge mandatory criteria: "
                + ", ".join(missing))
        claims = [str(c) for c in (out.get("claims") or [])]
        non_claims = [str(c) for c in (out.get("non_claims") or [])]
        if not non_claims:
            raise ValidationFailed(
                "verifier output carries no non-claims — the verdict "
                "must state what it does not establish")
        return findings, claims, non_claims

    # -- freeze / reconcile / verdict -------------------------------------------
    def freeze(self, contract: Contract, findings: list, claims: list,
               non_claims: list):
        """Freeze structured findings by hash through the state machine;
        only now does the store lift the verifier blind."""
        detail = {
            "structured_findings": [
                {"cid": f.cid, "judgement": f.judgement,
                 "citations": list(f.citations), "note": f.note}
                for f in findings],
            "claims": list(claims),
            "non_claims": list(non_claims),
            "findings_hash": findings_hash(findings, claims, non_claims),
        }
        return self.engine.freeze_findings(
            contract, {f.cid: f.judgement for f in findings},
            actor_role="verifier", detail=detail)

    def verify_frozen_findings(self, contract: Contract) -> bool:
        """Recompute the findings hash from the frozen record; tampering
        after freeze breaks it (and the store chain)."""
        frozen = self.engine.store.find(contract.contract_id,
                                        "findings_frozen")
        if not frozen:
            raise ValidationFailed("no frozen findings record")
        detail = frozen[-1].payload.get("detail") or {}
        findings = [CriterionFinding(
            cid=f["cid"], judgement=f["judgement"],
            citations=f.get("citations", []), note=f.get("note", ""))
            for f in detail.get("structured_findings", [])]
        recomputed = findings_hash(findings, detail.get("claims", []),
                                   detail.get("non_claims", []))
        if recomputed != detail.get("findings_hash"):
            raise ValidationFailed(
                "frozen findings tampered: recomputed hash does not "
                "match the hash recorded at freeze")
        self.engine.store.verify_chain()
        return True

    def reconcile(self, contract: Contract,
                  extra_divergences: list | None = None) -> list:
        """Compare frozen findings against executor evidence (released
        only after freeze; the state machine refuses earlier). Default
        divergence checks: mandatory criterion not judged pass while
        executor evidence claims verified success; contracted
        intervention with no executor evidence record. Caller-supplied
        divergences are merged, never substituted."""
        if not self.engine.store.findings_frozen(contract.contract_id):
            raise TransitionRefused(
                "reconciliation refused: findings not frozen for "
                f"{contract.contract_id}")
        self.verify_frozen_findings(contract)
        frozen = self.engine.store.find(contract.contract_id,
                                        "findings_frozen")[-1]
        judgements = frozen.payload["findings"]
        divergences = []
        actions = (self.engine.store.find(contract.contract_id,
                                          "executor_action")
                   + self.engine.store.find(contract.contract_id,
                                            "executor_evidence"))
        claimed_success = any(
            r.payload.get("verified") is True
            or r.payload.get("diff_summary")
            for r in actions)
        for cid, judgement in sorted(judgements.items()):
            if judgement != "pass" and claimed_success:
                divergences.append(
                    f"criterion {cid} judged {judgement} by the verifier "
                    "while executor evidence claims success")
        if contract.interventions and actions:
            evidenced = {r.payload.get("intervention_id")
                         or r.payload.get("intervention")
                         for r in actions}
            for iv in contract.interventions:
                if iv.iid not in evidenced:
                    divergences.append(
                        f"contracted intervention {iv.iid} has no "
                        "executor evidence record")
        divergences += list(extra_divergences or [])
        self.engine.reconcile(contract, divergences, actor_role="verifier")
        return divergences

    def verdict(self, contract: Contract, findings: list, claims: list,
                non_claims: list, divergences: list,
                boundary_result=None) -> VerdictRecord:
        verdict, a_g = compute_verdict(contract, findings)
        capped_reason = ""
        ratified = {r.payload.get("intervention_id") for r in
                    self.engine.store.find(contract.contract_id,
                                           "ratification")}
        unratified = [r.payload.get("intervention_id") for r in
                       self.engine.store.find(contract.contract_id,
                                              "landed_unrecorded")
                       if r.payload.get("intervention_id") not in ratified]
        if unratified and verdict != "INCONCLUSIVE":
            capped_reason = (
                f"unratified landed-but-unrecorded work on {unratified} "
                "caps the verdict at INCONCLUSIVE (clause 2)")
            verdict, a_g = "INCONCLUSIVE", 0
        self.engine.enter_verdict(contract, verdict, actor_role="verifier")
        metrics = cost_metrics(self.engine, contract, boundary_result)
        self.engine.store.append(
            contract.contract_id, "cost_metrics", "coordinator",
            {"version": contract.version, "metrics": metrics},
            self.engine.clock())
        return VerdictRecord(
            verdict=verdict, a_g=a_g,
            per_criterion={f.cid: f.judgement for f in findings},
            claims=list(claims), non_claims=list(non_claims),
            divergences=list(divergences),
            findings_hash=findings_hash(findings, claims, non_claims),
            cost_metrics=metrics, capped_reason=capped_reason)

    def run(self, contract: Contract, current_state: dict | None = None,
            boundary_result=None,
            extra_divergences: list | None = None) -> VerdictRecord:
        """Full Phase 4 pipeline: begin verification (if EXECUTING),
        blind presentation, verifier session, freeze, reconcile,
        verdict. Ordering enforced by the state machine throughout."""
        if contract.status == Status.EXECUTING:
            self.engine.begin_verification(contract)
        presentation = self.blind_presentation(contract, current_state)
        findings, claims, non_claims = self.run_verifier(contract,
                                                         presentation)
        self.freeze(contract, findings, claims, non_claims)
        divergences = self.reconcile(contract, extra_divergences)
        return self.verdict(contract, findings, claims, non_claims,
                            divergences, boundary_result)


# ---------------------------------------------------------------------------
# Cost metrics (plan §3 bar quantities, from the engine's own records)
# ---------------------------------------------------------------------------

def cost_metrics(engine, contract: Contract, boundary_result=None) -> dict:
    """§3 quantities measured from records, not recollection:
    goal-giver decisions (resolved ambiguity items + Gate 1 approvals +
    ratifications + resume authorisations), agent sessions invoked
    through harnesses, evidence records in the store, escalations
    (breach records), hand-managed evidence files (0 by construction —
    documents are generated views over the store), and boundary
    operations when a boundary result is supplied."""
    store = engine.store
    cid = contract.contract_id

    def count(kind):
        return len(store.find(cid, kind))

    decisions = (
        sum(1 for a in contract.ambiguities if a.resolved)
        + count("gate1_approval") + count("ratification")
        + count("resume_authorisation"))
    sessions = count("session_invoked") + count("tier1_output_ingested") \
        + count("tier2_output_ingested")
    metrics = {
        "goal_giver_decisions": decisions,
        "agent_sessions": sessions,
        "evidence_records": sum(
            1 for r in store._records if r.contract_id == cid),
        "escalations": count("escalation"),
        "hand_managed_evidence_files": 0,
    }
    if boundary_result is not None:
        metrics["boundary"] = {
            "adapter": boundary_result.adapter,
            "universe_size": boundary_result.universe_size,
            "metadata_checks": boundary_result.metadata_checks,
            "full_fetches": boundary_result.full_fetches,
            "full_fetch_ratio": boundary_result.full_fetch_ratio,
        }
    return metrics
