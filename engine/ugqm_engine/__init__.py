"""UGQM engine Phases 1–4 + fix phase (placement traps, blind
baseline content, resumable verifier, sweep parser): contract-as-data, state machine, evidence
store, qualification harness, execution interface + rehearsal gate,
verification harness + boundary-proof adapters.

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
from .boundary import (
    BoundaryResult,
    ManifestEntry,
    NotionBoundaryAdapter,
    WorkspaceFileAdapter,
    NOTION_BLIND_SPOTS,
    WORKSPACE_FILE_BLIND_SPOTS,
    blind_spot_problems,
    import_pilot_manifest,
    manifest_metadata,
)
from .verify import (
    BlindPresentation,
    CriterionFinding,
    VerificationHarness,
    VerdictRecord,
    compute_verdict,
    cost_metrics,
    findings_hash,
)
from .persist import load_engine, save_engine
from .placement import (
    PlacementRule, check_placement_claim, generate_cases, parse_headings,
    rehearse_placement, resolve_placement,
)
from .sweep import classify_version_changes_response
from .verify import derive_no_regression, presentation_hash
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
from .session_resume import ResumeRefused, SessionResume, slot_accounting
from .economics import (
    EconomicsRefused, agent_mapping, build_economics_records,
    record_agent_mapping, record_economics, token_usage_sql,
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
    "BoundaryResult",
    "ManifestEntry",
    "NotionBoundaryAdapter",
    "WorkspaceFileAdapter",
    "NOTION_BLIND_SPOTS",
    "WORKSPACE_FILE_BLIND_SPOTS",
    "blind_spot_problems",
    "import_pilot_manifest",
    "manifest_metadata",
    "BlindPresentation",
    "CriterionFinding",
    "VerificationHarness",
    "VerdictRecord",
    "compute_verdict",
    "cost_metrics",
    "findings_hash",
    "load_engine",
    "save_engine",
    "PlacementRule",
    "check_placement_claim",
    "generate_cases",
    "parse_headings",
    "rehearse_placement",
    "resolve_placement",
    "classify_version_changes_response",
    "derive_no_regression",
    "presentation_hash",
    "ResumeRefused",
    "SessionResume",
    "slot_accounting",
    "EconomicsRefused",
    "agent_mapping",
    "build_economics_records",
    "record_agent_mapping",
    "record_economics",
    "token_usage_sql",
]
