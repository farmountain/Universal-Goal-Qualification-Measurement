"""UGQM engine Phases 1–3: contract-as-data, state machine, evidence
store, qualification harness, execution interface + rehearsal gate.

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
from .execution import (
    BreachError,
    ExecutionInterface,
    ExecutorBrief,
    ExecutorCheck,
    PlannedAction,
    RehearsalResult,
    rendering_artifact_check,
    simulate_render,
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
    "BreachError",
    "ExecutionInterface",
    "ExecutorBrief",
    "ExecutorCheck",
    "PlannedAction",
    "RehearsalResult",
    "rendering_artifact_check",
    "simulate_render",
]
