"""Contract-as-data schema (plan §1).

One structured record per goal version. Status is a field, never rendered
text. The content hash covers everything except status/version metadata, so
a Gate 1 approval can bind to the exact frozen content.
"""

from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass, field, asdict
from enum import Enum


class Status(str, Enum):
    DRAFT = "DRAFT"
    QUALIFYING = "QUALIFYING"
    GATE1_PENDING = "GATE1-PENDING"
    FROZEN = "FROZEN"
    EXECUTING = "EXECUTING"
    VERIFYING = "VERIFYING"
    VERDICT = "VERDICT"
    UNQUALIFIABLE = "UNQUALIFIABLE"  # terminal
    SUPERSEDED = "SUPERSEDED"        # terminal


TERMINAL = {Status.VERDICT, Status.UNQUALIFIABLE, Status.SUPERSEDED}
# Statuses in which contract content may still be edited in place.
EDITABLE = {Status.DRAFT, Status.QUALIFYING, Status.GATE1_PENDING}

# The nine qualification questions (UGC v0.1), fixed text, three groups.
NINE_QUESTIONS = (
    ("Q1", "Intent", "What value is intended?"),
    ("Q2", "Intent", "For whom?"),
    ("Q3", "Intent", "What are the boundaries / authorised limits?"),
    ("Q4", "Formalisation", "What is the target state?"),
    ("Q5", "Formalisation", "How is success measured?"),
    ("Q6", "Formalisation", "Under what conditions?"),
    ("Q7", "Validation", "How is achievability known?"),
    ("Q8", "Validation", "How is sustainability known?"),
    ("Q9", "Validation", "How does independent verification work?"),
)


@dataclass
class GoalTuple:
    """G = (I, B, T, M, C, E, D)."""

    intended_value: str        # I
    baseline: str              # B
    target_state: str          # T
    measurement: str           # M (summary; typed criteria carry the detail)
    constraints: str           # C (summary; constitutional list carries detail)
    evidence_requirements: str # E
    deadline_conditions: str   # D


@dataclass
class QualificationQuestion:
    qid: str                   # Q1..Q9
    answer: str = ""
    evidence_citations: list = field(default_factory=list)

    @property
    def answered(self) -> bool:
        return bool(self.answer.strip()) and bool(self.evidence_citations)


@dataclass
class Criterion:
    """Typed binary mandatory criterion. A(G)=1 only if every mandatory
    criterion passes; no weighted compensation (UGC v0.1).

    Phase 2 fields (baseline/target/metric shape) are optional so Phase 1
    contracts keep working; when present they are validated in code
    (Target = Baseline rejection, metric lint — see qualify.py)."""

    cid: str
    statement: str
    measurement_method: str
    evidence_requirement: str
    mandatory: bool = True
    baseline_value: object = None   # measured baseline, if quantified
    target_value: object = None     # quantified target, if any
    metric_kind: str = ""           # e.g. "section_presence", "ratio", "count"
    denominator: float | None = None  # for ratio/percentage metrics
    aggregation: str = "binary_all"   # "weighted_average" is linted/blocked


@dataclass
class ConstitutionalConstraint:
    statement: str
    immutable_by_agent: bool = True  # changeable only by the goal giver,
                                     # via a new contract version


@dataclass
class AmbiguityItem:
    aid: str
    question: str
    options: list = field(default_factory=list)
    recommendation: str = ""
    clarity_check: str = ""
    load_bearing: bool = True
    resolution: str = ""       # goal giver's decision; empty = unresolved

    @property
    def resolved(self) -> bool:
        return bool(self.resolution.strip())


@dataclass
class BoundaryDeclaration:
    universe: str              # declared object set
    adapter: str               # e.g. "notion", "workspace-files"
    blind_spots: list = field(default_factory=list)


@dataclass
class Prerequisite:
    """Something the contract depends on existing (data, access, material).
    Verified to exist, with evidence citation, before Gate 1 — the Run 1
    lesson mechanised. Status is set only by a registered checker."""

    pid: str
    description: str
    checker_id: str = ""       # registered checker that verifies existence
    status: str = "unverified"  # unverified|verified|absent|unverifiable
    evidence_citation: str = ""


@dataclass
class Intervention:
    """One contracted unit of work (scope accounting)."""

    iid: str
    target: str                # contracted object, e.g. a page/file id
    description: str = ""


@dataclass
class Contract:
    contract_id: str
    title: str
    goal: GoalTuple
    version: int = 1
    status: Status = Status.DRAFT
    questions: list = field(default_factory=list)      # QualificationQuestion
    criteria: list = field(default_factory=list)       # Criterion
    constitutional: list = field(default_factory=list) # ConstitutionalConstraint
    ambiguities: list = field(default_factory=list)    # AmbiguityItem
    boundary: BoundaryDeclaration | None = None
    prerequisites: list = field(default_factory=list)  # Prerequisite (Phase 2)
    interventions: list = field(default_factory=list)  # Intervention (Phase 2)
    placement_rules: list = field(default_factory=list)  # PlacementRule
    # (fix phase Fix 1): structured placement data; underspecified or
    # substring-matching rules fail qualification.
    baseline_content_spec: dict | None = None  # fix phase Fix 2:
    # {size_bound_bytes, reduced_form: bool,
    #  not_blindly_derivable: [cid,...]} — declared at Gate 1; baseline
    # content bounded by contracted criteria, volume-guarded.
    baseline_freeze: dict | None = None  # per-run freeze record (Phase 2):
    # {frozen_at, entries:[{item_id, content_hash, timestamp, meets_target}],
    #  flagged:[item_id,...]} — set by the qualification harness only.
    supersedes: str | None = None  # "contract_id@version" this fork replaces

    def __post_init__(self):
        if not self.questions:
            self.questions = [QualificationQuestion(qid=q[0]) for q in NINE_QUESTIONS]

    # -- content identity -------------------------------------------------
    def content_dict(self) -> dict:
        """Everything the Gate 1 approval binds to. Status excluded: status
        changes are lifecycle, not content changes."""
        d = asdict(self)
        d.pop("status")
        return d

    def content_hash(self) -> str:
        canonical = json.dumps(self.content_dict(), sort_keys=True,
                               ensure_ascii=False, separators=(",", ":"))
        return hashlib.sha256(canonical.encode("utf-8")).hexdigest()

    # -- validation for GATE1-PENDING --------------------------------------
    def qualification_problems(self) -> list:
        problems = []
        by_id = {q.qid: q for q in self.questions}
        for qid, _group, _text in NINE_QUESTIONS:
            q = by_id.get(qid)
            if q is None or not q.answered:
                problems.append(f"{qid} unanswered or missing evidence citation")
        if not self.criteria:
            problems.append("no criteria defined")
        for c in self.criteria:
            if not c.measurement_method.strip():
                problems.append(f"criterion {c.cid}: no measurement method")
            if not c.evidence_requirement.strip():
                problems.append(f"criterion {c.cid}: no evidence requirement")
            # Target = Baseline: contracting work already done would
            # "pass" by doing nothing (pilot series-09 catch, mechanised).
            if (c.baseline_value is not None and c.target_value is not None
                    and c.baseline_value == c.target_value):
                problems.append(
                    f"criterion {c.cid}: target equals baseline "
                    f"({c.target_value!r}) — invalid metric, fails "
                    "qualification")
        for p in self.prerequisites:
            if p.status != "verified":
                problems.append(
                    f"prerequisite {p.pid} not verified "
                    f"(status: {p.status}) — {p.description}")
            elif not p.evidence_citation.strip():
                problems.append(
                    f"prerequisite {p.pid} verified without evidence "
                    "citation")
        # Blocking metric-lint findings (qualify.py). Lazy import: lint
        # reads schema types; schema must not import it at module load.
        from .qualify import lint_criteria
        for f in lint_criteria(self.criteria):
            if f.severity == "blocking":
                problems.append(f"metric lint [{f.rule}] {f.message}")
        if not any(c.mandatory for c in self.criteria):
            problems.append("no mandatory criterion")
        if self.boundary is None:
            problems.append("no boundary-proof declaration")
        else:
            # Blind spots declared at Gate 1, priced before execution,
            # never discovered at verification (plan §1, Phase 4).
            from .boundary import blind_spot_problems
            problems += blind_spot_problems(self.boundary)
        for r in self.placement_rules:
            problems += r.problems()
        problems += self._baseline_content_problems()
        for a in self.ambiguities:
            if a.load_bearing and not a.resolved:
                problems.append(f"ambiguity {a.aid} unresolved (load-bearing)")
        return problems

    def _baseline_content_problems(self) -> list:
        # Fix 2 volume guard + content presence, priced at Gate 1:
        # over-bound baseline content needs a declared reduced form
        # (line-hash sets + properties) or the no-regression criterion
        # declared not-blindly-derivable (INCONCLUSIVE by design) —
        # stated before execution, never discovered at verification.
        spec = self.baseline_content_spec
        if not spec or not self.baseline_freeze:
            return []
        problems = []
        freeze = self.baseline_freeze
        bound = spec.get("size_bound_bytes")
        total = freeze.get("content_bytes", 0)
        if bound is not None and total > bound \
                and freeze.get("form") != "reduced" \
                and not spec.get("not_blindly_derivable"):
            problems.append(
                f"baseline content {total} bytes exceeds declared bound "
                f"{bound} with no reduced form and no "
                "not-blindly-derivable declaration (Fix 2 volume guard)")
        if not spec.get("not_blindly_derivable"):
            for e in freeze.get("entries", []):
                if not (e.get("body_text") or e.get("line_hashes")
                        or e.get("properties")):
                    problems.append(
                        f"baseline entry {e.get('item_id')}: hashes only, "
                        "no content — no-regression diffs not "
                        "re-derivable blind (Fix 2); capture content or "
                        "declare the criterion not-blindly-derivable")
                    break
        return problems
