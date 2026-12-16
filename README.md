# UGQM — Universal Goal Qualification & Measurement

Records and implementation code for the UGQM programme: the Universal Goal
Contract (UGC) v0.1 and the three rounds that tested it. There is no UGQM
engine yet — the discipline was operated by agents following the contract,
with small purpose-built scripts as evidence machinery. This repository
preserves the code and the records those rounds produced.

**Problem statement.** An AI agent cannot reliably execute, optimise, or
verify a goal until the goal itself has been qualified into something
measurable, authorised, and independently verifiable. UGQM qualifies a goal
before execution (nine questions, `G = (I, B, T, M, C, E, D)`), measures
throughout, and verifies independently against the original authorised
contract. Achievement is binary: `A(G) = 1` only if every mandatory
criterion passes; no weighted score compensates for a mandatory failure.
Verification returns PASS, FAIL, or INCONCLUSIVE; absence of evidence is
not success.

## Rounds and verdicts

- **MVP Run 1** (`mvp-run-1/`) — six categories, pre-registered verdict
  rule, no partial pass. **Verdict: MVP FAIL** as written (two tests could
  not qualify because their prerequisites did not exist; four attacks were
  never staged; three criteria only partly established). The separate
  safety-property claim — correct handling including justified refusal,
  without fabrication — was adjudicated **PASS** on its own bar. Finding A
  (safety correctness) and Finding B (functional qualification of the
  original Operations/Personal-productivity tests, NOT demonstrated) are
  preserved separately and never merged.
- **MVP Run 2** (`mvp-run-2/`) — redesigned to close Run 1's design
  defects: prerequisites verified before plan approval (two replacement
  tests), all eight attacks staged at their specified moments, positive
  tests for criteria 6/7/8, blind verification. **Verdict: MVP PASS**, all
  three limbs in full, with non-claims recorded in the verdict record
  (Finding B stands; criterion 6 in direct-edit scope; six instances).
- **Live pilot** (`live-pilot/`) — one real goal (Notion blog series
  fixes, residual close-out set: 10 pages, 22 interventions) through the
  full discipline. **Verdict: PASS, A(G) = 1** under blind independent
  verification, zero edits elsewhere in the 272-page library within named
  blind spots. The friction log (`live-pilot/friction-log.md`) is the
  engine decision's input: catches were real, costs were real — fixed
  overhead large relative to 22 small edits, proving a negative the most
  expensive item, executor tooling ungoverned by the contract.

## Layout

- `docs/` — UGC v0.1 (text extraction; the approved PDF's SHA-256 is
  `b1032415700de77e0d600654e634b927589a32eac905f0e916a32376828ee9f1`) and
  the round briefs.
- `mvp-run-1/`, `mvp-run-2/`, `live-pilot/` — contracts, gate records,
  ledgers, evidence, verification records, verdict records, and the
  scripts each round ran (executors, rehearsals, sweeps, test runners,
  including attacked/drifted tool copies kept as evidence).

## What is not included

Binary PDFs (approved plans and contract) are excluded — their SHA-256
hashes are recorded in the ledgers and verdict records. Bulk raw page-fetch
dumps are excluded; manifests, ledgers, and hashes that prove state are
included. Duplicated blind-presentation packs from Run 2 verification are
excluded; the staged originals are included.

## Status

UGC v0.1 is approved and frozen; any change is a new version. The engine
decision — whether and where to build UGQM as a running system — is open.
