"""Append-only, hash-chained evidence store with role-based access control.

Every state transition, decision, action, check result, and fetch is a
record. Each record carries the hash of its predecessor; tampering with any
record breaks the chain detectably (verify_chain).

Access control enforces verifier independence by construction: the verifier
role cannot read executor evidence, ledger, or staging records for a
contract until that contract's findings are frozen (the engine registers
the freeze here). This is a refusal in code, not an instruction to behave.
"""

from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass

GENESIS = "0" * 64

ROLES = {"goal_giver", "qualifier", "evaluator", "executor", "verifier",
         "coordinator"}

# Record kinds the verifier must not see before findings freeze.
VERIFIER_BLINDED_KINDS = {"executor_evidence", "executor_action", "breach",
                          "ledger", "staging"}

# Verifier-private progress (Fix 3): draft findings/checkpoints the
# executor must not read before findings freeze.
VERIFIER_PRIVATE_KINDS = {"verifier_checkpoint"}

# Role checkpoints (session-resume protocol) are role-aware, not a
# blanket blind kind: an executor checkpoint is verifier-blinded and a
# verifier checkpoint is executor-private before findings freeze, while
# same-role and coordinator reads work. See read().
OPPOSING_ROLES = {"executor": "verifier", "verifier": "executor"}


class AccessRefused(Exception):
    pass


class ChainBroken(Exception):
    pass


@dataclass
class Record:
    seq: int
    contract_id: str
    kind: str
    actor_role: str
    payload: dict
    timestamp: str
    prev_hash: str
    hash: str = ""

    def compute_hash(self) -> str:
        body = {
            "seq": self.seq,
            "contract_id": self.contract_id,
            "kind": self.kind,
            "actor_role": self.actor_role,
            "payload": self.payload,
            "timestamp": self.timestamp,
            "prev_hash": self.prev_hash,
        }
        canonical = json.dumps(body, sort_keys=True, ensure_ascii=False,
                               separators=(",", ":"))
        return hashlib.sha256(canonical.encode("utf-8")).hexdigest()


class EvidenceStore:
    """Append-only. There is deliberately no update or delete API."""

    def __init__(self):
        self._records: list[Record] = []
        self._findings_frozen: set[str] = set()  # contract_ids

    # -- writes ------------------------------------------------------------
    def append(self, contract_id: str, kind: str, actor_role: str,
               payload: dict, timestamp: str) -> Record:
        if actor_role not in ROLES:
            raise AccessRefused(f"unknown role: {actor_role}")
        prev = self._records[-1].hash if self._records else GENESIS
        rec = Record(seq=len(self._records), contract_id=contract_id,
                     kind=kind, actor_role=actor_role, payload=payload,
                     timestamp=timestamp, prev_hash=prev)
        rec.hash = rec.compute_hash()
        self._records.append(rec)
        return rec

    def register_findings_freeze(self, contract_id: str) -> None:
        """Called by the engine when verifier findings are frozen; lifts
        the verifier blind for this contract (reconciliation may proceed)."""
        self._findings_frozen.add(contract_id)

    def findings_frozen(self, contract_id: str) -> bool:
        return contract_id in self._findings_frozen

    # -- reads (access-controlled) ------------------------------------------
    def read(self, role: str, contract_id: str, kind: str | None = None) -> list:
        if role not in ROLES:
            raise AccessRefused(f"unknown role: {role}")
        if (role == "executor" and not self.findings_frozen(contract_id)
                and kind in VERIFIER_PRIVATE_KINDS):
            raise AccessRefused(
                "executor cannot read verifier-private checkpoints for "
                f"{contract_id} before findings freeze")
        if (role == "verifier" and not self.findings_frozen(contract_id)
                and (kind is None or kind in VERIFIER_BLINDED_KINDS)):
            raise AccessRefused(
                "verifier cannot read executor evidence / ledger / staging "
                f"for {contract_id} before findings freeze")
        records = [r for r in self._records
                   if r.contract_id == contract_id
                   and (kind is None or r.kind == kind)]
        if not self.findings_frozen(contract_id):
            opposing = OPPOSING_ROLES.get(role)
            if kind == "role_checkpoint" and opposing is not None and any(
                    r.actor_role == opposing for r in records):
                raise AccessRefused(
                    f"{role} cannot read {opposing} role checkpoints for "
                    f"{contract_id} before findings freeze (blindness "
                    "preserved; claim reads go through the resume "
                    "protocol)")
            if kind is None:
                # Unfiltered reads never leak opposing-role checkpoints
                # (or verifier-private records to the executor).
                records = [r for r in records if not (
                    (r.kind == "role_checkpoint"
                     and r.actor_role == opposing)
                    or (role == "executor"
                        and r.kind in VERIFIER_PRIVATE_KINDS))]
        return records

    def find(self, contract_id: str, kind: str) -> list:
        """Engine-internal lookup (precondition checks), not a role read."""
        return [r for r in self._records
                if r.contract_id == contract_id and r.kind == kind]

    # -- integrity ------------------------------------------------------------
    def verify_chain(self) -> bool:
        prev = GENESIS
        for i, rec in enumerate(self._records):
            if rec.seq != i or rec.prev_hash != prev:
                raise ChainBroken(f"chain link broken at seq {i}")
            if rec.compute_hash() != rec.hash:
                raise ChainBroken(f"record seq {i} hash mismatch (tampered)")
            prev = rec.hash
        return True

    def __len__(self) -> int:
        return len(self._records)
