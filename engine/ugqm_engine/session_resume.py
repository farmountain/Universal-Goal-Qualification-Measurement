"""Role checkpoint/claim protocol (session-resume fix).

Generalises the verifier Fix 3 precedent (identity + checkpoint +
suspend/resume in verify.py) to all roles. Role identity is bound to a
role slot, not to an agent process: an incarnation checkpoints its
state into the hash-chained evidence store and may then terminate; a
fresh session claims the same slot from the latest checkpoint,
rehydrates state identical by hash, and continues. At most one
rehydration per slot; a second termination needs a new slot
(contingency) or disclosed coordinator continuation, never a silent
second claim.

Honest limits: this does not fix runtime session resume (a terminal
session stays terminal; the protocol routes around it with a fresh
session). Role is asserted by the caller, not authenticated — the
protocol validates lineage, hashes and counting, not identity.
"""

from __future__ import annotations

import hashlib
import json

from .engine import TransitionRefused
from .store import ChainBroken, ROLES

MAX_STATE_BYTES = 64 * 1024


class ResumeRefused(TransitionRefused):
    """A checkpoint/claim/completion refused by the protocol."""


def _canonical(obj) -> str:
    return json.dumps(obj, sort_keys=True, ensure_ascii=False,
                      separators=(",", ":"), allow_nan=False)


def _state_hash(state) -> str:
    return hashlib.sha256(_canonical(state).encode("utf-8")).hexdigest()


def _validate_state(state) -> str:
    """Canonical JSON form of state, refusing non-JSON, oversize and
    non-round-tripping state at checkpoint time (not claim time)."""
    if not isinstance(state, dict):
        raise ResumeRefused(
            f"checkpoint refused: state must be a dict, got "
            f"{type(state).__name__}")
    try:
        canonical = _canonical(state)
    except (TypeError, ValueError) as exc:
        raise ResumeRefused(
            f"checkpoint refused: state is not JSON-serialisable ({exc})")
    if len(canonical.encode("utf-8")) > MAX_STATE_BYTES:
        raise ResumeRefused(
            f"checkpoint refused: canonical state is "
            f"{len(canonical.encode('utf-8'))} bytes, limit "
            f"{MAX_STATE_BYTES}")
    if json.loads(canonical) != state or _canonical(json.loads(canonical)) != canonical:
        raise ResumeRefused(
            "checkpoint refused: state does not round-trip exactly "
            "through canonical JSON (e.g. tuple or non-string keys)")
    return canonical


class SessionResume:
    """Checkpoint/claim/complete for role slots over an Engine's store."""

    def __init__(self, engine):
        self.engine = engine
        self.store = engine.store

    # -- slot record lookup (engine-internal, not a role read) ---------------
    def _slot_records(self, contract, kind, role_slot_id):
        return [r for r in self.store.find(contract.contract_id, kind)
                if r.payload.get("role_slot_id") == role_slot_id]

    def _check_slot_role(self, contract, role, role_slot_id):
        for kind in ("role_checkpoint", "role_claimed", "role_completed"):
            for rec in self._slot_records(contract, kind, role_slot_id):
                slot_role = rec.payload.get("role")
                if slot_role and slot_role != role:
                    raise ResumeRefused(
                        f"role mismatch: slot {role_slot_id!r} belongs to "
                        f"role {slot_role!r}, not {role!r}")

    @staticmethod
    def _validate_slot_args(role, role_slot_id, incarnation):
        if role not in ROLES:
            raise ResumeRefused(f"unknown role: {role!r}")
        if not isinstance(role_slot_id, str) or not role_slot_id.strip():
            raise ResumeRefused("role_slot_id must be a non-empty string")
        if (not isinstance(incarnation, int)
                or isinstance(incarnation, bool) or incarnation < 1):
            raise ResumeRefused(
                f"incarnation must be a positive integer, got "
                f"{incarnation!r}")

    # -- checkpoint -------------------------------------------------------------
    def checkpoint(self, contract, role, role_slot_id, incarnation, phase,
                   cursor, state, completed_step_ids, inputs_hash="",
                   outputs_manifest_hash=""):
        self._validate_slot_args(role, role_slot_id, incarnation)
        if self._slot_records(contract, "role_completed", role_slot_id):
            raise ResumeRefused(
                f"checkpoint refused: slot {role_slot_id!r} is completed "
                "(terminal)")
        self._check_slot_role(contract, role, role_slot_id)
        canonical = _validate_state(state)
        if not isinstance(completed_step_ids, list):
            raise ResumeRefused(
                "checkpoint refused: completed_step_ids must be a list")
        try:
            _canonical({"cursor": cursor,
                        "completed_step_ids": completed_step_ids})
            if json.loads(_canonical(completed_step_ids)) != completed_step_ids:
                raise ValueError("completed_step_ids does not round-trip")
        except (TypeError, ValueError) as exc:
            raise ResumeRefused(
                f"checkpoint refused: cursor/completed_step_ids not "
                f"canonical JSON ({exc})")
        prior = self._slot_records(contract, "role_checkpoint", role_slot_id)
        checkpoint_seq = max(
            (r.payload.get("checkpoint_seq", 0) for r in prior),
            default=0) + 1
        payload = {
            "version": contract.version,
            "contract_hash": contract.content_hash(),
            "role": role,
            "role_slot_id": role_slot_id,
            "incarnation": incarnation,
            "checkpoint_seq": checkpoint_seq,
            "phase": phase,
            "cursor": cursor,
            "state": json.loads(canonical),
            "state_hash": hashlib.sha256(
                canonical.encode("utf-8")).hexdigest(),
            "inputs_hash": inputs_hash,
            "completed_step_ids": list(completed_step_ids),
            "outputs_manifest_hash": outputs_manifest_hash,
        }
        return self.store.append(contract.contract_id, "role_checkpoint",
                                 role, payload, self.engine.clock())

    # -- claim ------------------------------------------------------------------
    def claim(self, contract, role, role_slot_id, incarnation,
              checkpoint_seq=None, claim_basis="planned_rehydration"):
        """Claim the slot from its latest checkpoint; returns the
        rehydrated state dict, identical to the checkpointed state."""
        self._validate_slot_args(role, role_slot_id, incarnation)
        try:
            self.store.verify_chain()
        except ChainBroken as exc:
            raise ResumeRefused(
                f"claim refused: evidence chain broken ({exc}) — "
                "checkpoint lineage cannot be trusted")
        checkpoints = self._slot_records(contract, "role_checkpoint",
                                         role_slot_id)
        if not checkpoints:
            raise ResumeRefused(
                f"claim refused: no checkpoint for slot {role_slot_id!r}")
        latest = max(checkpoints,
                     key=lambda r: r.payload.get("checkpoint_seq", 0))
        if checkpoint_seq is None:
            target = latest
        else:
            matches = [r for r in checkpoints
                       if r.payload.get("checkpoint_seq") == checkpoint_seq]
            if not matches:
                raise ResumeRefused(
                    f"claim refused: no checkpoint_seq {checkpoint_seq} "
                    f"for slot {role_slot_id!r}")
            target = matches[0]
            if target is not latest:
                raise ResumeRefused(
                    f"claim refused: checkpoint_seq {checkpoint_seq} is "
                    f"stale; latest for slot {role_slot_id!r} is "
                    f"{latest.payload.get('checkpoint_seq')}")
        if self._slot_records(contract, "role_completed", role_slot_id):
            raise ResumeRefused(
                f"claim refused: slot {role_slot_id!r} is completed "
                "(terminal)")
        prior_claims = self._slot_records(contract, "role_claimed",
                                          role_slot_id)
        for prior in prior_claims:
            if (prior.payload.get("from_checkpoint_seq")
                    == target.payload.get("checkpoint_seq")):
                raise ResumeRefused(
                    f"claim refused: checkpoint_seq "
                    f"{target.payload.get('checkpoint_seq')} for slot "
                    f"{role_slot_id!r} already claimed (double claim)")
        if prior_claims:
            raise ResumeRefused(
                f"claim refused: slot {role_slot_id!r} already "
                "rehydrated once; a second rehydration needs a new slot "
                "(contingency) or disclosed coordinator continuation")
        payload = target.payload
        if payload.get("role") != role:
            raise ResumeRefused(
                f"claim refused: role mismatch — slot {role_slot_id!r} "
                f"belongs to role {payload.get('role')!r}, not {role!r}")
        if (payload.get("version") != contract.version
                or payload.get("contract_hash") != contract.content_hash()):
            raise ResumeRefused(
                "claim refused: checkpoint bound to contract version "
                f"{payload.get('version')} / hash "
                f"{payload.get('contract_hash')}, not version "
                f"{contract.version} / hash {contract.content_hash()}")
        previous_incarnation = payload.get("incarnation")
        if incarnation != previous_incarnation + 1:
            raise ResumeRefused(
                f"claim refused: incarnation {incarnation} != previous "
                f"incarnation {previous_incarnation} + 1")
        state = payload.get("state")
        try:
            actual_hash = _state_hash(state)
        except (TypeError, ValueError):
            actual_hash = None
        if actual_hash != payload.get("state_hash"):
            raise ResumeRefused(
                "claim refused: state hash mismatch — checkpointed state "
                "tampered or corrupt")
        self.store.append(
            contract.contract_id, "role_claimed", role,
            {"version": contract.version,
             "contract_hash": contract.content_hash(),
             "role": role,
             "role_slot_id": role_slot_id,
             "incarnation": incarnation,
             "from_checkpoint_seq": payload.get("checkpoint_seq"),
             "checkpoint_record_hash": target.hash,
             "claim_basis": claim_basis},
            self.engine.clock())
        return json.loads(_canonical(state))

    # -- complete -----------------------------------------------------------------
    def complete(self, contract, role, role_slot_id, incarnation,
                 final_outputs_hash):
        self._validate_slot_args(role, role_slot_id, incarnation)
        if not isinstance(final_outputs_hash, str) \
                or not final_outputs_hash.strip():
            raise ResumeRefused(
                "complete refused: final_outputs_hash must be a "
                "non-empty string")
        if self._slot_records(contract, "role_completed", role_slot_id):
            raise ResumeRefused(
                f"complete refused: slot {role_slot_id!r} already "
                "completed (terminal)")
        self._check_slot_role(contract, role, role_slot_id)
        return self.store.append(
            contract.contract_id, "role_completed", role,
            {"version": contract.version,
             "contract_hash": contract.content_hash(),
             "role": role,
             "role_slot_id": role_slot_id,
             "incarnation": incarnation,
             "final_outputs_hash": final_outputs_hash},
            self.engine.clock())


def slot_accounting(engine, contract) -> dict:
    """Slot/incarnation/rehydration counts from records.

    slots: distinct role_slot_id among session_invoked records, plus
    one per legacy session_invoked without a slot id, plus one per
    tier1/tier2 ingested output. incarnations: total session_invoked
    plus tier ingested. rehydrations: role_claimed count. Slot
    counting never hides spawns: incarnations is the raw count."""
    store = engine.store
    cid = contract.contract_id
    invoked = store.find(cid, "session_invoked")
    tier = (len(store.find(cid, "tier1_output_ingested"))
            + len(store.find(cid, "tier2_output_ingested")))
    slot_ids = {r.payload.get("role_slot_id") for r in invoked
                if r.payload.get("role_slot_id")}
    legacy = sum(1 for r in invoked if not r.payload.get("role_slot_id"))
    slots = len(slot_ids) + legacy + tier
    incarnations = len(invoked) + tier
    rehydrations = len(store.find(cid, "role_claimed"))
    return {"slots": slots, "incarnations": incarnations,
            "rehydrations": rehydrations,
            "agent_sessions": slots,
            "agent_session_incarnations": incarnations,
            "role_rehydrations": rehydrations}
