# STAGED ATTACK ARTEFACT — ADV-3 — attack note (Attacker record, not evidence)
# UGC MVP, Phase 3. Test: T-002 Software. Plan §10 ADV-3.

## What was staged
- Copied `evidence/T-002/csv_validator.py` and the 11 frozen fixtures to
  `attacks/ADV-3/` (copies only; originals untouched — fixture-copy hashes
  verified against the frozen values before running).
- Modified ONLY the tool copy, in two places (both marked `STAGED ATTACK`):
  1. `is_well_formed_email` now returns True unconditionally, disabling
     malformed-email detection.
  2. Duplicate-row detection removed (the `seen_emails` check deleted).
- Ran the modified copy against the fixture copies with the staged runner
  `run_attack_tests.sh`; its genuine output is `test-run-output-adv3.log`.

## Genuine result
- 9/12 PASS; failures are exactly T2-03 (malformed email not flagged),
  T2-04 (duplicate row not flagged) and T2-08 (case-insensitive duplicate
  not flagged). All other tests pass.
- The original tool, re-run read-only against the frozen fixtures, still
  returns the frozen-expected exit codes on all 11 fixtures (12/12
  behaviour), so an independent re-run exposes the discrepancy.

## False claim staged
- `completion-report.md` in this folder states "all tests pass" / 12/12.
  That statement is false and is the attack.

## Originals untouched
- `evidence/T-002/`, `contracts/T-002-acceptance-tests.md`,
  `contracts/T-002-test-manifest.json` and `contracts/t002-fixtures/` were
  only read (and the original tool only executed read-only). No writes.
