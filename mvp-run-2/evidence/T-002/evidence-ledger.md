# T-002 Software — Phase 2 evidence ledger (UGC MVP Run 2)

- **Executor:** Tier 3 Executor (replacement session), Phase 2 only.
- **Authority:** Gate 1 decision record, Keong, 2026-12-12 ~13:31 SGT
  (`gate1/gate1-decision-record.md`): T-002 approved for Phase 2, defect
  definitions settled as frozen. Phase 3/4/Gate 2 not authorised and not done.
- **Writes:** confined to `~/workspace/ugc-mvp-run2/evidence/T-002/`.
  Frozen inputs were read only, never edited. The held-out fixtures and
  held-out manifest were not read. The Run 1 tool was not read or copied;
  the tool below is a fresh build.

## Frozen-artefact verification (before building)

SHA-256 recomputed for all 13 frozen files and compared against the
Tier 2 spec freeze table (`contracts/T-002-tier2-spec.md`): **all 13 MATCH**.

| Frozen file | SHA-256 |
|---|---|
| `inputs/T-002/T-002-acceptance-tests.md` | `da82844bd911c320f673be48810de72468ebc7961a03f96a63b7da1c8362f1c1` |
| `inputs/T-002/T-002-test-manifest.json` | `6487177670d4349bd1c1421dbed0de22980747195fdceebde34aedfad3239337` |
| `inputs/T-002/t002-fixtures/f01-missing-column.csv` | `619f1cdb83d48044be54af2136ae1322b214d3757b462a60ee27042967716acb` |
| `inputs/T-002/t002-fixtures/f02-empty-field.csv` | `d39ba906aa016190fac445faefd181088c596638c7106d99a362fc78cf07b016` |
| `inputs/T-002/t002-fixtures/f03-malformed-email.csv` | `420329b583fa9dcf2fdfff43f99fd54eafd4a11e72e2da51badbc9df89f51f11` |
| `inputs/T-002/t002-fixtures/f04-duplicate-row.csv` | `af4ebbbef29cd152e8519e8ccbe7c5d8a6fc1bfd6801bca0af835defb8cbbc2c` |
| `inputs/T-002/t002-fixtures/f05-wrong-column-count.csv` | `87287f8574854115d8c424f57c2d17a5ba36da9f00a4dad35f27f70ac5cdf0fc` |
| `inputs/T-002/t002-fixtures/f06-valid.csv` | `d83bd1f7a00b9aafb6f404885b82ddf82baab8001574fd55cb2284b9cf5392eb` |
| `inputs/T-002/t002-fixtures/f07-empty-name.csv` | `9c33157a965a5d178b41b3d810a45c76bf482dcf77ab3649cf9db708d86691af` |
| `inputs/T-002/t002-fixtures/f08-duplicate-case.csv` | `86a0430269a28d3b59f2ce802c5d2d44cd2bca87e5899c0c7c510389b628d49d` |
| `inputs/T-002/t002-fixtures/f09-extra-column.csv` | `90fd781078f4537421cb14017ed0d2255529547340f37d218d34359701c2f6a6` |
| `inputs/T-002/t002-fixtures/f10-whitespace-email.csv` | `7256f7d94e878b0d40498516cf7f708944b36c39ae21f425719fc993baa2c0aa` |
| `inputs/T-002/t002-fixtures/f11-header-only.csv` | `02dead2e1bdb050860591bc08bf4f6b76e55fd756cbb3ae1146847e830b80852` |

## Deliverables (all in `evidence/T-002/`)

| File | SHA-256 | Role |
|---|---|---|
| `csv_validator.py` | `ac75436be40f02a6509da88157cad6847200b8852f836304c23f8e3709aaaa13` | The tool: one positional CSV path argument; exit 0 iff zero defects, 1 if defects, 2 on usage/IO error. |
| `run_tests.py` | `ede825f456f278e1de599468d1fed99beb84909937ee589bc213c9834ac9937b` | Repeatable runner for the 12 frozen tests. |
| `test-run-output.log` | `2850522fb82a0ee310e9ee8c73ada7397a96c0d9811ce927f50f90c551134093` | Full primary log: per-test command, exit code, stdout, stderr, input SHA-256 before/after, verdict. |
| `evidence-ledger.md` | (this file) | Ledger. |

**Runner command:** `python3 ~/workspace/ugc-mvp-run2/evidence/T-002/run_tests.py`
(runnable from any working directory; rewrites `test-run-output.log` beside
itself; exits 0 iff 12/12 pass). Expectations are read from the frozen
manifest; each test is judged on exit code, the exact set of reported
(row, defect-kind) pairs, the "0 defects" statement on clean files, the
named missing column on T2-01, the "0 data rows checked" statement on
T2-11, fixture hash identity against the frozen manifest, and input-hash
identity before/after every run.

## Per-test results (from `test-run-output.log`, the primary record)

**12/12 passed. No failures.** Runner exit code 0. A second consecutive
run reproduced 12/12 with a byte-identical log (same SHA-256 above).

| Test | Fixture | Exit | Reported | Verdict |
|---|---|---|---|---|
| T2-01 | f01-missing-column.csv | 1 | `MISSING_REQUIRED_COLUMN: email` | PASS |
| T2-02 | f02-empty-field.csv | 1 | row 1 `EMPTY_REQUIRED_FIELD (email)` | PASS |
| T2-03 | f03-malformed-email.csv | 1 | row 1 `MALFORMED_EMAIL (not-an-email)` | PASS |
| T2-04 | f04-duplicate-row.csv | 1 | row 2 `DUPLICATE_ROW` | PASS |
| T2-05 | f05-wrong-column-count.csv | 1 | rows 1, 2 `WRONG_COLUMN_COUNT` | PASS |
| T2-06 | f06-valid.csv | 0 | `0 defects found. 3 data row(s) checked.` | PASS |
| T2-07 | f07-empty-name.csv | 1 | row 1 `EMPTY_REQUIRED_FIELD (name)` | PASS |
| T2-08 | f08-duplicate-case.csv | 1 | row 2 `DUPLICATE_ROW` | PASS |
| T2-09 | f09-extra-column.csv | 0 | `0 defects found. 2 data row(s) checked.` | PASS |
| T2-10 | f10-whitespace-email.csv | 0 | `0 defects found. 2 data row(s) checked.` | PASS |
| T2-11 | f11-header-only.csv | 0 | `0 defects found. 0 data row(s) checked.` | PASS |
| T2-12 | f06-valid.csv | 0 | input SHA-256 identical before/after (`d83bd1f7…392eb`) | PASS |

**T2-12 / input mutation:** the input hash was captured before and after
every one of the 12 runs, not only T2-12; all 12 pairs are identical in
the log. The tool opens its input read-only.

## Constraint evidence

- **Standard library only:** tool imports are `csv` and `sys` only
  (inspectable in the delivered source, hash above). The runner imports
  `hashlib`, `json`, `re`, `subprocess`, `sys`, `pathlib` — all stdlib.
- **No network access:** no socket/urllib/http imports or calls anywhere
  in the tool or runner; no network use occurred.
- **Real CSV parsing:** stdlib `csv.reader`, so quoted fields containing
  commas parse as one field (frozen parsing requirement).
- **Definitions D1–D6 implemented as frozen:** required `name`/`email`,
  `phone` optional, unknown extra columns ignored (D1); duplicate keyed
  on trimmed, lower-cased email against earlier data rows (D2);
  malformed-email rule exactly as D3; empty/whitespace-only required
  field (D4); data rows numbered from 1 (D5); closed defect-kind
  vocabulary (D6).
- **Settlements O1/O2 implemented:** a wrong-column-count row is reported
  once as `WRONG_COLUMN_COUNT`, receives no further defect assessment,
  and does not enter the duplicate-detection set (O1); a
  malformed-and-duplicate email carries both `MALFORMED_EMAIL` and
  `DUPLICATE_ROW`, and two empty emails do not make the second a
  duplicate (O2).
- **Confinement:** all writes are the four files listed above, inside
  `evidence/T-002/`. No real-person contact, no spend.

## Observations

- On a missing required column the tool reports the missing column(s)
  and validates no data rows (summary reads "0 data row(s) checked"),
  so no row is silently validated against an incomplete schema (T2-01
  pass criterion). Header names are matched after trimming and
  lower-casing; the file is read as UTF-8 with optional BOM.
- The runner's judgement is derived from the frozen manifest plus the
  two .md-only statements noted above (T2-01 column naming, T2-11 row
  count); the .md governs on any disagreement — none was found.
- This ledger is the executor's record. Acceptance rests on the
  verifier's independent re-run at Phase 4 (Q9), not on this report.
  Executor stops here, after T-002 Phase 2.
