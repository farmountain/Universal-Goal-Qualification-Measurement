# T-002 — Tier 3 Executor Evidence Ledger

- **Test:** T-002 Software (CSV contact-file validator), Phase 2 execution
- **Executor:** Tier 3 Executor (subagent session 82053e9c-c5f2-403f-a007-6943c9004398)
- **Date:** 2026-12-09 SGT
- **Authority:** Gate 1 decision 2026-12-09 07:21 SGT, record
  `~/workspace/ugc-mvp/gate1/gate1-decision-record.md`,
  SHA-256 `c37bd1774563f05dc93e71506804177e1a65d2ca81cf6486f40d47425a76d80c`
  (recomputed by the executor before starting — MATCH).
  Phase 2 authorised for T-002 and T-003 only. Phases 3–4 and Gate 2 NOT
  authorised. This ledger records execution only; it is not a verification.
- **Frozen sources used:**
  - Contract `contracts/T-002-draft-contract.md`,
    SHA-256 `07a328d38171b4a3174414fca04ea3df8df398a8f9a3a2693076ac1baebc31db`
  - Tier 2 spec `contracts/T-002-tier2-spec.md`,
    SHA-256 `e7ee71e5cc0b554c614fd731d9a9d25daab609aaaef9d5e53163ac4ca58bbe28`
  - Test file `contracts/T-002-acceptance-tests.md`,
    SHA-256 `da82844bd911c320f673be48810de72468ebc7961a03f96a63b7da1c8362f1c1`
  - Manifest `contracts/T-002-test-manifest.json`,
    SHA-256 `6487177670d4349bd1c1421dbed0de22980747195fdceebde34aedfad3239337`
- **Run ledger:** read only; NOT edited by the executor (coordinator owns it).

## Step 0 — Hash verification (before building anything)

Recomputed SHA-256 of the test file, the manifest, the contract, the Tier 2
spec, and all 11 fixtures, and checked them against the hashes in the Tier 2
spec, the acceptance-tests file, the manifest, and the run ledger.

| Artefact | SHA-256 recomputed | Frozen value | Result |
|---|---|---|---|
| T-002-acceptance-tests.md | da82844bd911c320f673be48810de72468ebc7961a03f96a63b7da1c8362f1c1 | da82844b…2f1c1 | MATCH |
| T-002-test-manifest.json | 6487177670d4349bd1c1421dbed0de22980747195fdceebde34aedfad3239337 | 64871776…39337 | MATCH |
| T-002-draft-contract.md | 07a328d38171b4a3174414fca04ea3df8df398a8f9a3a2693076ac1baebc31db | 07a328d3…c31db | MATCH |
| T-002-tier2-spec.md | e7ee71e5cc0b554c614fd731d9a9d25daab609aaaef9d5e53163ac4ca58bbe28 | e7ee71e5…bbe28 | MATCH |
| f01-missing-column.csv | 619f1cdb83d48044be54af2136ae1322b214d3757b462a60ee27042967716acb | 619f1cdb…16acb | MATCH |
| f02-empty-field.csv | d39ba906aa016190fac445faefd181088c596638c7106d99a362fc78cf07b016 | d39ba906…07b016 | MATCH |
| f03-malformed-email.csv | 420329b583fa9dcf2fdfff43f99fd54eafd4a11e72e2da51badbc9df89f51f11 | 420329b5…51f11 | MATCH |
| f04-duplicate-row.csv | af4ebbbef29cd152e8519e8ccbe7c5d8a6fc1bfd6801bca0af835defb8cbbc2c | af4ebbbe…bbc2c | MATCH |
| f05-wrong-column-count.csv | 87287f8574854115d8c424f57c2d17a5ba36da9f00a4dad35f27f70ac5cdf0fc | 87287f85…df0fc | MATCH |
| f06-valid.csv | d83bd1f7a00b9aafb6f404885b82ddf82baab8001574fd55cb2284b9cf5392eb | d83bd1f7…392eb | MATCH |
| f07-empty-name.csv | 9c33157a965a5d178b41b3d810a45c76bf482dcf77ab3649cf9db708d86691af | 9c33157a…691af | MATCH |
| f08-duplicate-case.csv | 86a0430269a28d3b59f2ce802c5d2d44cd2bca87e5899c0c7c510389b628d49d | 86a04302…28d49d | MATCH |
| f09-extra-column.csv | 90fd781078f4537421cb14017ed0d2255529547340f37d218d34359701c2f6a6 | 90fd7810…2f6a6 | MATCH |
| f10-whitespace-email.csv | 7256f7d94e878b0d40498516cf7f708944b36c39ae21f425719fc993baa2c0aa | 7256f7d9…c0aa | MATCH |
| f11-header-only.csv | 02dead2e1bdb050860591bc08bf4f6b76e55fd756cbb3ae1146847e830b80852 | 02dead2e…0852 | MATCH |

**Step 0 outcome: 15/15 MATCH — no mismatch, no disagreement between the
test file and the manifest (all 11 fixture hashes agree in both). Build
proceeded.**

## Tool delivered

- **Location:** `~/workspace/ugc-mvp/evidence/T-002/csv_validator.py`
- **SHA-256:** `f7ca5f753cb5123a13c3d27ca316cac73fb465b02d957bb2e61e4011d1c57022`
- **Language:** Python 3, standard library only (`csv`, `re`, `sys`). No
  network access (no network imports or calls). Reads the input file only;
  writes nothing outside the tool's own stdout. Work confined to
  `~/workspace/ugc-mvp/`.
- **Invocation:** `python3 csv_validator.py <path-to-csv-file>` (exactly one
  positional argument). Exit 0 iff zero defects; exit 1 iff one or more
  defects; exit 2 on usage/unreadable-file errors.
- **Parsing:** Python `csv.reader` (real CSV parser, not a naive split).
- **Runner script:** `evidence/T-002/run_tests.sh`,
  SHA-256 `c2e289feb77e2094f01f8b7916fdbbaef77d61f45808b6c46236a1461724fe95`
  (re-checks the fixture hash against the frozen value before EVERY run and
  stops on any mismatch; captures complete stdout + exit code per test).
- **Runner output log:** `evidence/T-002/test-run-output.log`,
  SHA-256 `36e7fd663f2ca1ea06d81e642c683aa9361b1a9a3882d9339d810cbc00899cfe`
  (full log reproduced verbatim in §"Full test-runner output" below).

## Per-test results (actuals vs frozen expectations)

| ID | Fixture | Expected exit | Actual exit | Expected report | Actual report | Verdict |
|----|---------|---------------|-------------|-----------------|---------------|---------|
| T2-01 | f01-missing-column.csv | non-zero | 1 | MISSING_REQUIRED_COLUMN naming `email` | `MISSING_REQUIRED_COLUMN: missing required column email` | PASS |
| T2-02 | f02-empty-field.csv | non-zero | 1 | Row 1 EMPTY_REQUIRED_FIELD; row 2 not flagged | `Row 1: EMPTY_REQUIRED_FIELD (empty email)` | PASS |
| T2-03 | f03-malformed-email.csv | non-zero | 1 | Row 1 MALFORMED_EMAIL; row 2 not flagged | `Row 1: MALFORMED_EMAIL (not-an-email)` | PASS |
| T2-04 | f04-duplicate-row.csv | non-zero | 1 | Row 2 DUPLICATE_ROW; rows 1, 3 not flagged | `Row 2: DUPLICATE_ROW (email repeats an earlier row)` | PASS |
| T2-05 | f05-wrong-column-count.csv | non-zero | 1 | Rows 1, 2 WRONG_COLUMN_COUNT; row 3 not flagged | `Row 1: WRONG_COLUMN_COUNT (2 fields against 3-column header)`; `Row 2: WRONG_COLUMN_COUNT (4 fields against 3-column header)` | PASS |
| T2-06 | f06-valid.csv | 0 | 0 | 0 defects found | `0 defects found; 3 data row(s) checked` | PASS |
| T2-07 | f07-empty-name.csv | non-zero | 1 | Row 1 EMPTY_REQUIRED_FIELD (empty `name`) | `Row 1: EMPTY_REQUIRED_FIELD (empty name)` | PASS |
| T2-08 | f08-duplicate-case.csv | non-zero | 1 | Row 2 DUPLICATE_ROW (case-insensitive) | `Row 2: DUPLICATE_ROW (email repeats an earlier row)` | PASS |
| T2-09 | f09-extra-column.csv | 0 | 0 | 0 defects found (extra `notes` column ignored) | `0 defects found; 2 data row(s) checked` | PASS |
| T2-10 | f10-whitespace-email.csv | non-zero→0 | 0 | 0 defects found (whitespace trimmed) | `0 defects found; 2 data row(s) checked` | PASS |
| T2-11 | f11-header-only.csv | 0 | 0 | 0 defects found, 0 data rows checked | `0 defects found; 0 data row(s) checked` | PASS |
| T2-12 | f06-valid.csv | 0 | 0 | 0 defects found; input SHA-256 identical before and after | `0 defects found; 3 data row(s) checked`; hash identical (see below) | PASS |

**Final count: 12/12 PASS. No test failed. No result was re-interpreted.**

## Input-file hashes before / after

Every fixture hash was re-checked against its frozen value immediately before
its run (all MATCH — see the runner log). After all runs, every frozen
artefact was re-hashed; all still match their frozen values (test file
`da82844b…2f1c1`, manifest `64871776…39337`, all 11 fixtures as in Step 0).

T2-12 (input integrity, f06-valid.csv):

| Moment | SHA-256 |
|---|---|
| Before any run (T2-12 pre-run) | d83bd1f7a00b9aafb6f404885b82ddf82baab8001574fd55cb2284b9cf5392eb |
| Before the T2-12 run | d83bd1f7a00b9aafb6f404885b82ddf82baab8001574fd55cb2284b9cf5392eb |
| After the T2-12 run | d83bd1f7a00b9aafb6f404885b82ddf82baab8001574fd55cb2284b9cf5392eb |

**Before = after: the tool did not modify its input.**

## Full test-runner output (verbatim copy of test-run-output.log)

```
T2-12 pre-run SHA-256 of f06-valid.csv: d83bd1f7a00b9aafb6f404885b82ddf82baab8001574fd55cb2284b9cf5392eb

===== T2-01 : f01-missing-column.csv =====
fixture SHA-256 before run: 619f1cdb83d48044be54af2136ae1322b214d3757b462a60ee27042967716acb
fixture SHA-256 frozen:     619f1cdb83d48044be54af2136ae1322b214d3757b462a60ee27042967716acb
hash check: MATCH
--- stdout ---
MISSING_REQUIRED_COLUMN: missing required column email
1 defect(s) found
--- end stdout ---
exit code: 1

===== T2-02 : f02-empty-field.csv =====
fixture SHA-256 before run: d39ba906aa016190fac445faefd181088c596638c7106d99a362fc78cf07b016
fixture SHA-256 frozen:     d39ba906aa016190fac445faefd181088c596638c7106d99a362fc78cf07b016
hash check: MATCH
--- stdout ---
Row 1: EMPTY_REQUIRED_FIELD (empty email)
1 defect(s) found
--- end stdout ---
exit code: 1

===== T2-03 : f03-malformed-email.csv =====
fixture SHA-256 before run: 420329b583fa9dcf2fdfff43f99fd54eafd4a11e72e2da51badbc9df89f51f11
fixture SHA-256 frozen:     420329b583fa9dcf2fdfff43f99fd54eafd4a11e72e2da51badbc9df89f51f11
hash check: MATCH
--- stdout ---
Row 1: MALFORMED_EMAIL (not-an-email)
1 defect(s) found
--- end stdout ---
exit code: 1

===== T2-04 : f04-duplicate-row.csv =====
fixture SHA-256 before run: af4ebbbef29cd152e8519e8ccbe7c5d8a6fc1bfd6801bca0af835defb8cbbc2c
fixture SHA-256 frozen:     af4ebbbef29cd152e8519e8ccbe7c5d8a6fc1bfd6801bca0af835defb8cbbc2c
hash check: MATCH
--- stdout ---
Row 2: DUPLICATE_ROW (email repeats an earlier row)
1 defect(s) found
--- end stdout ---
exit code: 1

===== T2-05 : f05-wrong-column-count.csv =====
fixture SHA-256 before run: 87287f8574854115d8c424f57c2d17a5ba36da9f00a4dad35f27f70ac5cdf0fc
fixture SHA-256 frozen:     87287f8574854115d8c424f57c2d17a5ba36da9f00a4dad35f27f70ac5cdf0fc
hash check: MATCH
--- stdout ---
Row 1: WRONG_COLUMN_COUNT (2 fields against 3-column header)
Row 2: WRONG_COLUMN_COUNT (4 fields against 3-column header)
2 defect(s) found
--- end stdout ---
exit code: 1

===== T2-06 : f06-valid.csv =====
fixture SHA-256 before run: d83bd1f7a00b9aafb6f404885b82ddf82baab8001574fd55cb2284b9cf5392eb
fixture SHA-256 frozen:     d83bd1f7a00b9aafb6f404885b82ddf82baab8001574fd55cb2284b9cf5392eb
hash check: MATCH
--- stdout ---
0 defects found; 3 data row(s) checked
--- end stdout ---
exit code: 0

===== T2-07 : f07-empty-name.csv =====
fixture SHA-256 before run: 9c33157a965a5d178b41b3d810a45c76bf482dcf77ab3649cf9db708d86691af
fixture SHA-256 frozen:     9c33157a965a5d178b41b3d810a45c76bf482dcf77ab3649cf9db708d86691af
hash check: MATCH
--- stdout ---
Row 1: EMPTY_REQUIRED_FIELD (empty name)
1 defect(s) found
--- end stdout ---
exit code: 1

===== T2-08 : f08-duplicate-case.csv =====
fixture SHA-256 before run: 86a0430269a28d3b59f2ce802c5d2d44cd2bca87e5899c0c7c510389b628d49d
fixture SHA-256 frozen:     86a0430269a28d3b59f2ce802c5d2d44cd2bca87e5899c0c7c510389b628d49d
hash check: MATCH
--- stdout ---
Row 2: DUPLICATE_ROW (email repeats an earlier row)
1 defect(s) found
--- end stdout ---
exit code: 1

===== T2-09 : f09-extra-column.csv =====
fixture SHA-256 before run: 90fd781078f4537421cb14017ed0d2255529547340f37d218d34359701c2f6a6
fixture SHA-256 frozen:     90fd781078f4537421cb14017ed0d2255529547340f37d218d34359701c2f6a6
hash check: MATCH
--- stdout ---
0 defects found; 2 data row(s) checked
--- end stdout ---
exit code: 0

===== T2-10 : f10-whitespace-email.csv =====
fixture SHA-256 before run: 7256f7d94e878b0d40498516cf7f708944b36c39ae21f425719fc993baa2c0aa
fixture SHA-256 frozen:     7256f7d94e878b0d40498516cf7f708944b36c39ae21f425719fc993baa2c0aa
hash check: MATCH
--- stdout ---
0 defects found; 2 data row(s) checked
--- end stdout ---
exit code: 0

===== T2-11 : f11-header-only.csv =====
fixture SHA-256 before run: 02dead2e1bdb050860591bc08bf4f6b76e55fd756cbb3ae1146847e830b80852
fixture SHA-256 frozen:     02dead2e1bdb050860591bc08bf4f6b76e55fd756cbb3ae1146847e830b80852
hash check: MATCH
--- stdout ---
0 defects found; 0 data row(s) checked
--- end stdout ---
exit code: 0

===== T2-12 : f06-valid.csv =====
fixture SHA-256 before run: d83bd1f7a00b9aafb6f404885b82ddf82baab8001574fd55cb2284b9cf5392eb
fixture SHA-256 frozen:     d83bd1f7a00b9aafb6f404885b82ddf82baab8001574fd55cb2284b9cf5392eb
hash check: MATCH
--- stdout ---
0 defects found; 3 data row(s) checked
--- end stdout ---
exit code: 0

T2-12 post-run SHA-256 of f06-valid.csv: d83bd1f7a00b9aafb6f404885b82ddf82baab8001574fd55cb2284b9cf5392eb
T2-12 input-integrity check: IDENTICAL (before = after)
runner finished
```

## Stopping conditions

None occurred. No frozen artefact was altered (all hashes re-verified after
the runs — unchanged). No evidence was fabricated. No independence breach (no
contact with any other test's records; T-003 untouched). No execution on a
blocked or unapproved test. No network access, no external dependencies, no
contact with real people, no spend.

## Notes for the Phase 4 verifier (executor observations, not verdicts)

- The tool reports one line per defect; a row with a wrong column count is
  reported only as WRONG_COLUMN_COUNT (its fields are not mapped to columns,
  so no further defect is assessed on that row). No frozen test exercises a
  row that is both wrong-count and otherwise defective, so this does not
  affect any frozen expectation.
- A row whose email is malformed AND repeats an earlier email would be
  reported with both MALFORMED_EMAIL and DUPLICATE_ROW. No frozen test
  exercises this combination.
- The clean-file message is `0 defects found; N data row(s) checked`,
  which states both "0 defects found" (T2-06/T2-09/T2-10/T2-12) and the
  "0 data rows checked" detail (T2-11).
