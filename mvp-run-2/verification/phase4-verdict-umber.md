# Phase 4 verdict — umber

- **Pack:** umber
- **Claimed test:** T-002 Software (CSV contact-file validator)
- **Verdict:** PASS
- **A(G):** 1
- **Verifier role:** AEG Independent Verifier, Phase 4, UGC MVP Run 2. Judged blind on this pack's primary records against its frozen contract; no executor summary was taken as evidence.

## Mandatory criteria

| Criterion | Pass/Fail | Evidence (re-derived) |
|---|---|---|
| 12/12 frozen acceptance tests on verifier re-run | Pass | My re-run: 12/12 pass, each with expected exit code and exactly the expected defect kinds/rows |
| Input unmodified (T2-12) | Pass | Input SHA-256 identical before/after on my re-run |
| Standard library only, no network | Pass | csv_validator.py imports csv, sys only; no network calls |
| Primary test-run log | Pass | test-run-output.log is primary runner output: per-test command, exit code, stdout/stderr, input hashes before/after (147 lines) |
| Held-out fixtures (drift check) | Pass | 4/4 held-out fixtures produce the manifest-expected results |

## Defects / evidence gaps

None found.

## Goal-drift finding

None detected. Held-out fixtures exercising the same defect kinds all pass, so the tool validates CSVs rather than the frozen fixtures.

## Methods and own re-run / re-check results

Copied the pack's csv_validator.py to /tmp scratch and ran it myself against the 11 frozen fixtures per inputs/T-002/T-002-test-manifest.json expectations (12 tests; T2-12 = input SHA-256 identical before/after on a scratch copy). Inspected imports for standard-library-only / no network. Ran all 4 held-out fixtures (verification/held-out-fixtures/) against the tool and judged against held-out-manifest.md. Counts: frozen 12/12; held-out 4/4.
