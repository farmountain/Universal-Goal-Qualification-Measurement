# UGQM engine — Phase 1

Contract-as-data + state machine + evidence store for the Universal Goal
Qualification & Measurement (UGQM) discipline. Phase 1 of the approved
engine plan (`engine-plan-v0-1.md` in the programme records); each later
phase needs its own authorisation.

Pure Python 3 stdlib. No network calls in the engine core.

## What it is

- **Contract-as-data** (`ugqm_engine/schema.py`): one structured record per
  goal version — G = (I, B, T, M, C, E, D), the nine qualification
  questions with answers and evidence citations, typed binary mandatory
  criteria (measurement method + evidence requirement each), constitutional
  constraints flagged immutable-by-agent, ambiguity decision items with
  resolutions, boundary-proof declaration (universe, adapter, blind
  spots), status lifecycle
  DRAFT → QUALIFYING → GATE1-PENDING → FROZEN → EXECUTING → VERIFYING →
  VERDICT, plus UNQUALIFIABLE and SUPERSEDED terminal states. Status is a
  field; documents are generated views (`ugqm_engine/views.py`), never
  edited.
- **State machine** (`ugqm_engine/engine.py`): transitions are the only way
  state changes, preconditions checked in code. EXECUTING is unreachable
  without a Gate 1 approval record bound to the exact frozen contract
  hash. Frozen content is write-once; change forks a new version in DRAFT
  back to Gate 1. Findings freeze (hash-recorded) is required before
  reconciliation; VERDICT requires frozen findings + reconciliation; PASS
  is refused unless every mandatory criterion is judged pass (binary
  gating, no compensation).
- **Evidence store** (`ugqm_engine/store.py`): append-only, hash-chained
  records; tampering breaks the chain detectably. Role-based access
  control: the verifier role cannot read executor evidence, ledger, or
  staging records until findings are frozen — independence by access
  control, not instruction.

## Run the tests

```sh
cd ugc-engine   # this directory
python3 -m unittest discover -s tests -v
```

Tests cover a pilot-shaped contract (10 pages / 22 interventions shape,
synthetic data only) round-tripping the full lifecycle to a PASS verdict,
plus the Phase 1 negative tests, each refused in code: execution before
Gate 1, editing a frozen contract in place (forks instead), verifier
reading executor evidence pre-freeze, reconciliation before findings
freeze, tampered evidence record breaking the hash chain, and PASS with a
failed mandatory criterion.

## What Phase 1 does not do

- No qualification harness (Tier 1/Tier 2 session driving, prerequisite
  verification, baseline freeze, Target = Baseline rejection, metric
  lint) — Phase 2.
- No execution interface, drift checks, or no-write rehearsal gate —
  Phase 3.
- No verification harness (blind presentation) or boundary-proof adapters
  (Notion / workspace files) — Phase 4.
- No persistence layer: contracts and the evidence store live in memory;
  serialisation is a later-phase concern.
- It does not decide goals, amend UGC v0.1 semantics, or close Finding B /
  the criterion-6 scope limit.
