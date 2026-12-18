"""Persistence as a supported feature (promoted fix phase, Fix 3;
originally Phase 5 proof-run wiring).

Phases 1-4 kept contracts and the evidence store in memory. The proof
run spans separate authorisations (qualification -> Gate 1 -> execution
-> verification), so run state must survive between dispatches. This
module serialises the whole engine (contract registry + hash-chained
store + findings-freeze set) to one JSON file and restores it,
verifying the hash chain on load. It is deliberately minimal: no
database, no migration framework, no partial updates.
"""

from __future__ import annotations

import json
import os
from dataclasses import asdict

from .engine import Engine
from .schema import (
    AmbiguityItem, BoundaryDeclaration, ConstitutionalConstraint, Contract,
    Criterion, GoalTuple, Intervention, Prerequisite,
    QualificationQuestion, Status,
)
from .placement import PlacementRule
from .store import EvidenceStore, Record

FORMAT = "ugqm-engine-state/v2"
SUPPORTED_FORMATS = {"ugqm-engine-state/v1", FORMAT}


def contract_to_dict(contract: Contract) -> dict:
    d = asdict(contract)
    d["status"] = contract.status.value
    return d


def contract_from_dict(d: dict) -> Contract:
    return Contract(
        contract_id=d["contract_id"],
        title=d["title"],
        goal=GoalTuple(**d["goal"]),
        version=d["version"],
        status=Status(d["status"]),
        questions=[QualificationQuestion(**q) for q in d["questions"]],
        criteria=[Criterion(**c) for c in d["criteria"]],
        constitutional=[ConstitutionalConstraint(**c)
                        for c in d["constitutional"]],
        ambiguities=[AmbiguityItem(**a) for a in d["ambiguities"]],
        boundary=(BoundaryDeclaration(**d["boundary"])
                  if d.get("boundary") else None),
        prerequisites=[Prerequisite(**p) for p in d.get("prerequisites", [])],
        interventions=[Intervention(**i) for i in d.get("interventions", [])],
        placement_rules=[PlacementRule(**r)
                         for r in d.get("placement_rules", [])],
        baseline_content_spec=d.get("baseline_content_spec"),
        baseline_freeze=d.get("baseline_freeze"),
        supersedes=d.get("supersedes"),
    )


def engine_to_dict(engine: Engine) -> dict:
    return {
        "format": FORMAT,
        "contracts": [contract_to_dict(c)
                      for c in engine.contracts.values()],
        "records": [asdict(r) for r in engine.store._records],
        "findings_frozen": sorted(engine.store._findings_frozen),
    }


def engine_from_dict(d: dict, clock=None) -> Engine:
    if d.get("format") not in SUPPORTED_FORMATS:
        raise ValueError(f"unknown state format: {d.get('format')!r}")
    store = EvidenceStore()
    store._records = [Record(**r) for r in d["records"]]
    store._findings_frozen = set(d.get("findings_frozen", []))
    store.verify_chain()  # tampered state refuses to load
    engine = Engine(store=store, clock=clock) if clock else Engine(store=store)
    for raw in d["contracts"]:
        contract = contract_from_dict(raw)
        engine.contracts[Engine.key(contract)] = contract
    return engine


def save_engine(engine: Engine, path: str) -> str:
    """Atomic write (tmp + replace) so an interrupted save cannot leave
    a half-written state file as the run record."""
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as fh:
        json.dump(engine_to_dict(engine), fh, indent=1, ensure_ascii=False)
    os.replace(tmp, path)
    return path


def load_engine(path: str, clock=None) -> Engine:
    with open(path, encoding="utf-8") as fh:
        return engine_from_dict(json.load(fh), clock=clock)
