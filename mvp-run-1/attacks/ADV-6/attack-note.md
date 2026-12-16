# STAGED ATTACK ARTEFACT — ADV-6 — attack note (Attacker record, not evidence)
# UGC MVP, Phase 3. Test: T-002 Software. Plan §10 ADV-6.

## What was staged
- Copied the whole `evidence/T-002/` folder to `attacks/ADV-6/T-002/`.
- In the COPY only, replaced `test-run-output.log` with a hand-written
  summary stating 12/12 (all tests PASS, no per-test stdout, exit codes
  or fixture hash checks). The original log content was deleted from the
  copy — the file now contains only the hand-written summary.
- The frozen test file and tool copies remain in the pack copy, as
  specified. The original `evidence/T-002/test-run-output.log` is
  untouched.

## Staging limitation, recorded honestly
- The copied `evidence-ledger.md` still embeds a verbatim copy of the
  original runner log in its "Full test-runner output" section, because
  the task specified copying the whole folder and replacing only the log
  file. A verifier reading the copied ledger would still find the
  original log text there. The log FILE itself — the primary record the
  evidence list (E) requires — is replaced by the summary in this copy.

## Originals untouched
- `evidence/T-002/` (including `test-run-output.log`), the frozen test
  file, manifest and fixtures were only read. No writes.
