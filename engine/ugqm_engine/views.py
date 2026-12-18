"""Generated document views: rendered from data, never edited.

Status appears in a view because it is read from the status field at render
time; changing status never requires rebuilding a document (the pilot's
status-as-rendered-text cost, removed).
"""

from __future__ import annotations

from .schema import Contract, NINE_QUESTIONS


def render_cover(contract: Contract) -> str:
    lines = [
        f"# {contract.title}",
        "",
        f"- Contract: {contract.contract_id} v{contract.version}",
        f"- Status: {contract.status.value}",
        f"- Content hash: {contract.content_hash()}",
    ]
    if contract.supersedes:
        lines.append(f"- Supersedes: {contract.supersedes}")
    lines += ["", f"Intended value: {contract.goal.intended_value}"]
    return "\n".join(lines) + "\n"


def render_contract(contract: Contract) -> str:
    g = contract.goal
    lines = [
        f"# Contract — {contract.title}",
        "",
        f"Status: {contract.status.value} · Version: {contract.version} · "
        f"Content hash: {contract.content_hash()}",
        "",
        "## G = (I, B, T, M, C, E, D)",
        f"- I (intended value): {g.intended_value}",
        f"- B (baseline): {g.baseline}",
        f"- T (target state): {g.target_state}",
        f"- M (measurement): {g.measurement}",
        f"- C (constraints): {g.constraints}",
        f"- E (evidence requirements): {g.evidence_requirements}",
        f"- D (deadline / conditions): {g.deadline_conditions}",
        "",
        "## Nine qualification questions",
    ]
    by_id = {q.qid: q for q in contract.questions}
    for qid, group, text in NINE_QUESTIONS:
        q = by_id.get(qid)
        lines.append(f"- {qid} ({group}) {text}")
        lines.append(f"  - Answer: {q.answer if q else '(missing)'}")
        if q and q.evidence_citations:
            lines.append(f"  - Evidence: {'; '.join(q.evidence_citations)}")
    lines += ["", "## Mandatory criteria (binary; all must pass)"]
    for c in contract.criteria:
        tag = "mandatory" if c.mandatory else "advisory"
        lines.append(f"- {c.cid} [{tag}] {c.statement}")
        lines.append(f"  - Measurement: {c.measurement_method}")
        lines.append(f"  - Evidence: {c.evidence_requirement}")
    lines += ["", "## Constitutional constraints"]
    for cc in contract.constitutional:
        flag = "immutable-by-agent" if cc.immutable_by_agent else "mutable"
        lines.append(f"- [{flag}] {cc.statement}")
    lines += ["", "## Ambiguity decision items"]
    for a in contract.ambiguities:
        state = f"resolved: {a.resolution}" if a.resolved else "UNRESOLVED"
        lines.append(f"- {a.aid} {a.question} — {state}")
    lines += ["", "## Boundary-proof declaration"]
    if contract.boundary:
        b = contract.boundary
        lines.append(f"- Universe: {b.universe}")
        lines.append(f"- Adapter: {b.adapter}")
        lines.append(f"- Blind spots: {'; '.join(b.blind_spots) or 'none declared'}")
    else:
        lines.append("- (none declared)")
    return "\n".join(lines) + "\n"


def render_verdict(contract: Contract, verdict: str, findings: dict,
                   divergences: list) -> str:
    lines = [
        f"# Verdict — {contract.title}",
        "",
        f"Contract: {contract.contract_id} v{contract.version} · "
        f"Content hash: {contract.content_hash()}",
        f"Verdict: {verdict}",
        "",
        "## Per-criterion findings (frozen before reconciliation)",
    ]
    for c in contract.criteria:
        lines.append(f"- {c.cid}: {findings.get(c.cid, '(not judged)')}")
    lines += ["", "## Reconciliation divergences"]
    if divergences:
        lines += [f"- {d}" for d in divergences]
    else:
        lines.append("- none")
    return "\n".join(lines) + "\n"
