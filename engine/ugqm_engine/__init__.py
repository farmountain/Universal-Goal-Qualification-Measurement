"""UGQM engine Phase 1: contract-as-data, state machine, evidence store.

Stdlib only. No network calls. See README.md for scope and limits.
"""

from .schema import (
    AmbiguityItem,
    BoundaryDeclaration,
    ConstitutionalConstraint,
    Contract,
    Criterion,
    GoalTuple,
    QualificationQuestion,
    Status,
    NINE_QUESTIONS,
)
from .store import EvidenceStore, Record, AccessRefused, ChainBroken
from .engine import Engine, TransitionRefused, FrozenContractError, ValidationFailed
from .views import render_contract, render_cover, render_verdict

__all__ = [
    "AmbiguityItem",
    "BoundaryDeclaration",
    "ConstitutionalConstraint",
    "Contract",
    "Criterion",
    "GoalTuple",
    "QualificationQuestion",
    "Status",
    "NINE_QUESTIONS",
    "EvidenceStore",
    "Record",
    "AccessRefused",
    "ChainBroken",
    "Engine",
    "TransitionRefused",
    "FrozenContractError",
    "ValidationFailed",
    "render_contract",
    "render_cover",
    "render_verdict",
]
