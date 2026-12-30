"""Token economics wiring (measured, labelled, never estimated).

Role -> agent_id mapping is recorded in the evidence store at dispatch
(one record per incarnation, so a slot rehydrated into a fresh session
keeps both agent ids). At verdict, the operator queries the runtime's
per-agent/per-message token usage table read-only (see
token_usage_sql) and feeds the rows to build_economics_records, which
totals per role slot and per run.

Honest limits (token probe, 2026-12-30): input tokens include fixed
per-session context overhead, which dominates small sessions — totals
are honest, marginal comparisons must state overhead inclusion. The
usage source has no cached/reasoning split, so any dollar conversion
is an upper bound and is only produced when the caller supplies a
rate with a named source. An agent with no usage rows is
"unavailable", never zero. Counts are runtime-recorded, assumed
exact as recorded; completeness is not independently verifiable from
inside. No economically-proven claim is made here; the pricing
threshold is the goal-giver's.
"""

from __future__ import annotations

import re

from .store import ROLES

TOKEN_USAGE_SOURCE = "agent.agent_message_token_usage"
OVERHEAD_NOTE = "input includes fixed per-session context overhead"
_AGENT_ID_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]*$")


class EconomicsRefused(Exception):
    pass


# -- mapping records ---------------------------------------------------------

def _validate_mapping_args(role, slot, incarnation, agent_id):
    if role not in ROLES:
        raise EconomicsRefused(f"unknown role: {role!r}")
    if isinstance(slot, bool) or not isinstance(slot, (int, str)) \
            or (isinstance(slot, str) and not slot.strip()) \
            or (isinstance(slot, int) and slot < 1):
        raise EconomicsRefused(f"slot must be a positive int or "
                               f"non-empty string, got {slot!r}")
    if not isinstance(incarnation, int) or isinstance(incarnation, bool) \
            or incarnation < 1:
        raise EconomicsRefused(f"incarnation must be a positive "
                               f"integer, got {incarnation!r}")
    if not isinstance(agent_id, str) or not _AGENT_ID_RE.match(agent_id):
        raise EconomicsRefused(f"agent_id must be a plain identifier, "
                               f"got {agent_id!r}")


def record_agent_mapping(engine, contract, role, slot, incarnation,
                         agent_id):
    """Record role/slot/incarnation -> agent_id at dispatch.

    One record per incarnation; recording the same slot+incarnation
    twice with a different agent_id is refused (attribution must not
    be silently rewritten)."""
    _validate_mapping_args(role, slot, incarnation, agent_id)
    for rec in engine.store.find(contract.contract_id,
                                 "role_agent_mapping"):
        p = rec.payload
        if p.get("slot") == slot and p.get("incarnation") == incarnation:
            if p.get("agent_id") == agent_id and p.get("role") == role:
                return rec  # idempotent re-record
            raise EconomicsRefused(
                f"mapping refused: slot {slot!r} incarnation "
                f"{incarnation} already mapped to agent "
                f"{p.get('agent_id')!r} (role {p.get('role')!r})")
    return engine.store.append(
        contract.contract_id, "role_agent_mapping", "coordinator",
        {"version": contract.version,
         "contract_hash": contract.content_hash(),
         "role": role, "slot": slot, "incarnation": incarnation,
         "agent_id": agent_id},
        engine.clock())


def agent_mapping(engine, contract) -> list:
    """Mapping entries in record order:
    [{role, slot, incarnation, agent_id}, ...]."""
    return [{"role": r.payload["role"], "slot": r.payload["slot"],
             "incarnation": r.payload["incarnation"],
             "agent_id": r.payload["agent_id"]}
            for r in engine.store.find(contract.contract_id,
                                       "role_agent_mapping")]


# -- query helper --------------------------------------------------------------

def token_usage_sql(mapping) -> str:
    """Read-only SELECT totalling usage per agent for the mapping's
    agent ids. Run through the runtime's read-only DB surface; the
    engine core itself makes no database or network calls."""
    ids = []
    for entry in mapping:
        agent_id = entry["agent_id"]
        if not isinstance(agent_id, str) or not _AGENT_ID_RE.match(agent_id):
            raise EconomicsRefused(f"agent_id must be a plain "
                                   f"identifier, got {agent_id!r}")
        if agent_id not in ids:
            ids.append(agent_id)
    if not ids:
        raise EconomicsRefused("token usage query refused: empty mapping")
    in_list = ", ".join(f"'{i}'" for i in ids)
    return (
        "SELECT agent_id, count(*) AS message_count, "
        "sum(input_tokens) AS input_tokens, "
        "sum(output_tokens) AS output_tokens "
        f"FROM {TOKEN_USAGE_SOURCE} "
        f"WHERE agent_id IN ({in_list}) "
        "GROUP BY agent_id ORDER BY agent_id")


# -- aggregation ---------------------------------------------------------------

def _validate_rate(rate):
    if rate is None:
        return None
    if not isinstance(rate, dict) or not rate.get("source"):
        raise EconomicsRefused(
            "dollar conversion refused: rate must name its source "
            "(no dollar claim without a rate source)")
    for key in ("input_per_million", "output_per_million"):
        value = rate.get(key)
        if not isinstance(value, (int, float)) \
                or isinstance(value, bool) or value < 0:
            raise EconomicsRefused(
                f"dollar conversion refused: rate[{key!r}] must be a "
                f"non-negative number, got {value!r}")
    return rate


def _upper_bound_usd(input_tokens, output_tokens, rate):
    return round((input_tokens * rate["input_per_million"]
                  + output_tokens * rate["output_per_million"]) / 1_000_000,
                 6)


def build_economics_records(mapping, usage_rows, queried_at, rate=None):
    """Per-slot economics records plus a run total.

    mapping: [{role, slot, incarnation, agent_id}] (agent_mapping()).
    usage_rows: iterable of {agent_id, input_tokens, output_tokens}
    (message_count optional), e.g. token_usage_sql() output; raw
    per-message rows also aggregate correctly.
    An agent with no rows is unavailable, never zero: a slot is
    measured only if every incarnation has rows; partial slots and
    run totals carry measured=False with the measured subtotal
    labelled as such."""
    rate = _validate_rate(rate)
    per_agent = {}
    for row in usage_rows:
        agent_id = row["agent_id"]
        agg = per_agent.setdefault(
            agent_id, {"input_tokens": 0, "output_tokens": 0,
                       "message_count": 0})
        agg["input_tokens"] += int(row["input_tokens"])
        agg["output_tokens"] += int(row["output_tokens"])
        agg["message_count"] += int(row.get("message_count", 1))

    slots = {}
    order = []
    for entry in mapping:
        key = (entry["role"], entry["slot"])
        if key not in slots:
            slots[key] = []
            order.append(key)
        slots[key].append(entry)

    records = []
    run_in = run_out = 0
    run_complete = bool(order)
    for role, slot in order:
        entries = sorted(slots[(role, slot)],
                         key=lambda e: e["incarnation"])
        agent_ids = [e["agent_id"] for e in entries]
        present = [a for a in agent_ids if a in per_agent]
        input_tokens = sum(per_agent[a]["input_tokens"] for a in present)
        output_tokens = sum(per_agent[a]["output_tokens"] for a in present)
        measured = len(present) == len(agent_ids)
        if not measured:
            run_complete = False
        record = {
            "role": role, "slot": slot, "agent_ids": agent_ids,
            "incarnations": [e["incarnation"] for e in entries],
            "input_tokens": input_tokens if present else None,
            "output_tokens": output_tokens if present else None,
            "message_count": sum(per_agent[a]["message_count"]
                                 for a in present) if present else None,
            "source": TOKEN_USAGE_SOURCE,
            "measured": measured,
            "availability": ("measured" if measured
                             else "partial" if present else "unavailable"),
            "queried_at": queried_at,
            "note": OVERHEAD_NOTE,
        }
        if rate is not None and present:
            record["usd_upper_bound"] = _upper_bound_usd(
                input_tokens, output_tokens, rate)
            record["usd_rate_source"] = rate["source"]
            record["usd_note"] = ("upper bound only: no cached/reasoning "
                                  "split in usage source")
        records.append(record)
        run_in += input_tokens
        run_out += output_tokens

    total = {
        "role": "run_total", "slot": None,
        "agent_ids": [e["agent_id"] for e in mapping],
        "input_tokens": run_in if records else None,
        "output_tokens": run_out if records else None,
        "source": TOKEN_USAGE_SOURCE,
        "measured": run_complete,
        "availability": "measured" if run_complete else "partial",
        "queried_at": queried_at,
        "note": OVERHEAD_NOTE + ("; total is the measured subtotal "
                                 "only — some slots unavailable"
                                 if not run_complete else ""),
    }
    if rate is not None and records:
        total["usd_upper_bound"] = _upper_bound_usd(run_in, run_out, rate)
        total["usd_rate_source"] = rate["source"]
        total["usd_note"] = ("upper bound only: no cached/reasoning "
                             "split in usage source")
    records.append(total)
    return records


def record_economics(engine, contract, records):
    """Append economics records to the evidence store."""
    appended = []
    for record in records:
        appended.append(engine.store.append(
            contract.contract_id, "economics_token_usage", "coordinator",
            {"version": contract.version,
             "contract_hash": contract.content_hash(), **record},
            engine.clock()))
    return appended
