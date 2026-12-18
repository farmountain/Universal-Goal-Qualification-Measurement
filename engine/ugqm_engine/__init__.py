"""UGQM engine Phases 1–2: contract-as-data, state machine, evidence
store, qualification harness.

Stdlib only. No network calls. See README.md for scope and limits.
"""

from .schema import (
    AmbiguityItem,
    BoundaryDeclaration,
    ConstitutionalConstraint,
    Contract,
    Criterion,
    GoalTuple,
    Intervention,
    Prerequisite,
    QualificationQuestion,
    Status,
    NINE_QUESTIONS,
)
from .store import EvidenceStore, Record, AccessRefused, ChainBroken
from .engine import Engine, TransitionRefused, FrozenContractError, ValidationFailed
from .views import render_contract, render_cover, render_verdict
from .qualify import (
    BaselineEntry,
    CheckResult,
    LintFinding,
    QualificationHarness,
    QualificationResult,
    SessionBrief,
    lint_criteria,
)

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
    "Intervention",
    "Prerequisite",
    "BaselineEntry",
    "CheckResult",
    "LintFinding",
    "QualificationHarness",
    "QualificationResult",
    "SessionBrief",
    "lint_criteria",
]
