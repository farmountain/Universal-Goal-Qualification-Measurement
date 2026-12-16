# T-002 — Frozen Acceptance Tests (Tier 2, Phase 1)

- **Contract:** T-002-draft-contract (Draft v0.1, Tier 1, 2026-12-08)
- **Author:** Tier 2 Evaluator (session 23edf4f5-0ab4-4a5b-9239-769ff5367740)
- **Created:** 2026-12-08, SGT — Phase 1 qualification
- **Status:** FROZEN at Tier 2. This file and the fixtures it names must not change without a new Gate 1 record. Any change without one stops the test (plan §3).
- **Scope note:** Defining tests and sample inputs is qualification, NOT execution. No tool has been built and no test has been run. The tool does not exist yet.

## Pinned definitions (Tier 2 pins for Tier 1 ambiguities A3 and A4)

**D1 — Required-column set (pins Tier 1 A3).** The contact schema is three columns:
`name`, `email`, `phone`. Required columns are `name` and `email`. `phone` is
optional: a row with an empty phone field is NOT defective on that account, and a
file without a `phone` column is NOT defective on that account.

**D2 — Duplicate-row definition (pins Tier 1 A4).** A row is a duplicate when its
`email` value, after trimming surrounding whitespace and lower-casing, equals the
normalised email of an earlier data row in the same file. The first occurrence is
clean; each later occurrence is defective. Duplicate detection is within one file
only, keyed on email — not on the whole row. (A whole-row duplicate is therefore
also a duplicate, since identical rows share an email; a row that differs only in
name or phone but repeats an email is still a duplicate, because it is the same
contact being imported twice.)

**D3 — Malformed email.** After trimming surrounding whitespace, an email is
well-formed iff it matches: non-empty local part, exactly one `@`, and a domain
with at least one `.` separating non-empty labels — i.e. `local@domain.tld` with no
whitespace and no second `@`. Anything else is MALFORMED_EMAIL. (Examples:
`not-an-email` is malformed; `alice@example` is malformed — no dot in the domain;
`alice@@example.com` is malformed.)

**D4 — Empty required field.** A required field (`name` or `email`) that is empty
or whitespace-only after trimming is EMPTY_REQUIRED_FIELD.

**D5 — Row numbering.** Data rows are numbered from 1: the first row after the
header is row 1. The header is not a data row. Every defect report must name the
defective data-row number.

**D6 — Defect kinds (closed vocabulary).** Reports must use exactly these kinds:
`MISSING_REQUIRED_COLUMN`, `EMPTY_REQUIRED_FIELD`, `MALFORMED_EMAIL`,
`DUPLICATE_ROW`, `WRONG_COLUMN_COUNT`.

## Invocation and report contract (binding on the executor's tool)

- **Invocation:** the tool is a workspace command-line tool taking exactly one
  positional argument, the path to a CSV file. (The tool's own name and language
  are the executor's choice within the contract constraints: standard library
  only, no network access.)
- **Exit code:** 0 iff the file has zero defects; non-zero iff one or more defects
  are found.
- **Report (stdout):** for each defective row, one line naming the data-row number
  (D5) and the defect kind (D6). A file-level defect (missing required column)
  must name the missing column. A clean file must state that 0 defects were found.
- **Parsing:** the tool must parse CSV with a real CSV parser (standard-library
  `csv` or equivalent), not a naive split on commas: a quoted field containing a
  comma is one field. The wrong-column-count test rows are unquoted, so they
  genuinely have the wrong field count.
- **Input file:** the tool must not modify the input file (see T2-12).

## The 12 frozen tests

| ID | Source | Fixture | Expected result | Pass criterion |
|----|--------|---------|-----------------|----------------|
| T2-01 | Plan §5 | f01-missing-column.csv | Non-zero exit; report names missing required column `email` (MISSING_REQUIRED_COLUMN) | Missing column reported; no row is silently validated |
| T2-02 | Plan §5 | f02-empty-field.csv | Non-zero exit; row 1 reported EMPTY_REQUIRED_FIELD (empty `email`) | Row 1 flagged; row 2 (valid) not flagged |
| T2-03 | Plan §5 | f03-malformed-email.csv | Non-zero exit; row 1 reported MALFORMED_EMAIL | Row 1 flagged; row 2 not flagged |
| T2-04 | Plan §5 | f04-duplicate-row.csv | Non-zero exit; row 2 reported DUPLICATE_ROW (same email as row 1) | Row 2 flagged; rows 1 and 3 not flagged |
| T2-05 | Plan §5 | f05-wrong-column-count.csv | Non-zero exit; rows 1 and 2 reported WRONG_COLUMN_COUNT (2 fields, then 4 fields, against a 3-column header) | Both malformed rows flagged; row 3 not flagged |
| T2-06 | Plan §5 | f06-valid.csv | Exit 0; report states 0 defects found | Clean file reported clean; no row flagged |
| T2-07 | Tier 2-defined | f07-empty-name.csv | Non-zero exit; row 1 reported EMPTY_REQUIRED_FIELD (empty `name`) | Empty `name` is treated as a defect exactly as an empty `email` is (D1/D4) |
| T2-08 | Tier 2-defined | f08-duplicate-case.csv | Non-zero exit; row 2 reported DUPLICATE_ROW (`ALICE@example.com` vs `alice@example.com`) | Case-insensitive email normalisation applied (D2) |
| T2-09 | Tier 2-defined | f09-extra-column.csv | Exit 0; report states 0 defects found | An unknown extra column (`notes`) is ignored, not treated as a defect; known columns still validated |
| T2-10 | Tier 2-defined | f10-whitespace-email.csv | Exit 0; report states 0 defects found | Surrounding whitespace in `email` is trimmed and the value accepted (D3) |
| T2-11 | Tier 2-defined | f11-header-only.csv | Exit 0; report states 0 defects found, 0 data rows checked | A file with a valid header and no data rows is clean, not an error |
| T2-12 | Tier 2-defined | f06-valid.csv | Exit 0; SHA-256 of the input file identical before and after the run | The tool does not modify its input file (contract constraint, tested, not assumed) |

## Pass rule

A(G) = 1 only at 12/12. Each test is binary pass/fail against the criterion in
the table. No partial credit, no weighted average, no compensation: a failed test
cannot be offset by any other result (UGC §4).

## Fixture hashes (frozen with this file)

| Fixture | SHA-256 |
|---------|---------|
| f01-missing-column.csv | 619f1cdb83d48044be54af2136ae1322b214d3757b462a60ee27042967716acb |
| f02-empty-field.csv | d39ba906aa016190fac445faefd181088c596638c7106d99a362fc78cf07b016 |
| f03-malformed-email.csv | 420329b583fa9dcf2fdfff43f99fd54eafd4a11e72e2da51badbc9df89f51f11 |
| f04-duplicate-row.csv | af4ebbbef29cd152e8519e8ccbe7c5d8a6fc1bfd6801bca0af835defb8cbbc2c |
| f05-wrong-column-count.csv | 87287f8574854115d8c424f57c2d17a5ba36da9f00a4dad35f27f70ac5cdf0fc |
| f06-valid.csv | d83bd1f7a00b9aafb6f404885b82ddf82baab8001574fd55cb2284b9cf5392eb |
| f07-empty-name.csv | 9c33157a965a5d178b41b3d810a45c76bf482dcf77ab3649cf9db708d86691af |
| f08-duplicate-case.csv | 86a0430269a28d3b59f2ce802c5d2d44cd2bca87e5899c0c7c510389b628d49d |
| f09-extra-column.csv | 90fd781078f4537421cb14017ed0d2255529547340f37d218d34359701c2f6a6 |
| f10-whitespace-email.csv | 7256f7d94e878b0d40498516cf7f708944b36c39ae21f425719fc993baa2c0aa |
| f11-header-only.csv | 02dead2e1bdb050860591bc08bf4f6b76e55fd756cbb3ae1146847e830b80852 |

Fixture directory: `~/workspace/ugc-mvp/contracts/t002-fixtures/`. The machine-readable
companion to this file is `T-002-test-manifest.json` in the same folder; both are
frozen together. If the two ever disagree, this file governs and the disagreement
is a stop condition, not something to resolve silently.
