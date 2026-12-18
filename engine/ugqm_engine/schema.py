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
    criterion passes; no weighted compensation (UGC v0.1)."""

    cid: str
    statement: str
    measurement_method: str
    evidence_requirement: str
    mandatory: bool = True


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
        if not any(c.mandatory for c in self.criteria):
            problems.append("no mandatory criterion")
        if self.boundary is None:
            problems.append("no boundary-proof declaration")
        for a in self.ambiguities:
            if a.load_bearing and not a.resolved:
                problems.append(f"ambiguity {a.aid} unresolved (load-bearing)")
        return problems
