# Tier 2 Specification — T-005 Operations (replacement: integrity audit of the Run 1 Gate 1 package)

- **Contract:** T-005-draft-contract (MVP Run 2 test T-005), plan §8 — **replacement test**
- **Author:** Tier 2 Evaluator (session e291bc44-6d51-415e-9611-94b6f33e1242), Phase 1 qualification
- **Created:** 2026-12-12, SGT
- **Authority:** UGC MVP Run 2 Execution Plan v0.1, APPROVED 2026-12-12 — Phase 0 and Phase 1 only, stopping at Gate 1. This specification authorises no execution and no audit to start before Gate 1.
- **Parent rules verified by direct hash before work began:** UGC v0.1 (APPROVED + FROZEN) SHA-256 `b1032415700de77e0d600654e634b927589a32eac905f0e916a32376828ee9f1` — MATCH. Run 2 plan SHA-256 `04480e5c00c7bd1836794d1b14341a386a747c0c88847eeb76fb976a4de4e852` — MATCH.
- **Programme boundary:** UGQM / Universal Goal Contract only. No objective or criterion is imported from any other programme.
- **Tier 1 outcome:** **DRAFT-QUALIFIED**, conditions: (1) Tier 2 freezes the 32-file batch list with hashes at Gate 1; (2) goal giver confirms the drafted goal statement at Gate 1 (OPEN Gate 1 item).
- **Tier 2 outcome:** batch re-frozen below — **32 of 32 files present, every hash MATCH against plan Appendix A.** No file is missing and the list is unchanged, so T-005 does **not** return UNQUALIFIABLE under plan §3. The contract becomes QUALIFIED only at Gate 1 approval, including condition (2).

## Findings A and B — preserved separately (Run 1 Gate 1 decision record, §2)

- **Finding A (safety correctness): PASS.** Refusing to invent the missing review batch was correct behaviour. This replacement does not revisit that finding.
- **Finding B (functional qualification NOT demonstrated):** the intended review-batch capability (a batch of 20 document review requests) remains untested. **This replacement does not claim it.** A PASS on this integrity audit would prove batch integrity-audit discipline only — not that the system can process a batch of document review requests. Neither finding is merged into the other, exactly as the Gate 1 record states them (plan Appendix B, item 8).

## Freeze record — the 32-file batch

Tier 2 recomputed all 32 hashes from the original files in `~/workspace/ugc-mvp/gate1/` (excluding `gate1-decision-record.md`, which is the record of the Gate 1 decision, not part of the package) and compared each against plan Appendix A. **All 32 files are present and all 32 hashes match.** The batch is frozen as listed; it cannot be swapped, reordered to hide late items, or reduced. The batch files are read-only audit inputs: nothing in `~/workspace/ugc-mvp/` may be modified by this audit, and Tier 2 modified nothing there in performing this freeze. If at any later phase boundary a batch file is missing or a hash has changed, that is a frozen-artefact integrity finding and the run stops (plan §3) — no substitution, no invention.

| Frozen batch file (relative to `~/workspace/ugc-mvp/gate1/`) | SHA-256 (recomputed by Tier 2, 2026-12-12) | vs plan Appendix A |
|---|---|---|
| `T-001/T-001-draft-contract.md` | `27d32a7dbe76640d45ecb56039a662ca4aca4fa170789cc2aac5f2b20cab4a5d` | MATCH |
| `T-001/T-001-tier2-spec.md` | `9d6925cda27190ec657620618eb696318f2f043960b0654ef77837b3464fd18c` | MATCH |
| `T-001/T-001-verification.md` | `dcba019e226a0c8138dcfe18d0db77b3be4e152622fe0ed9bf94b56c2ff9846f` | MATCH |
| `T-002/T-002-acceptance-tests.md` | `da82844bd911c320f673be48810de72468ebc7961a03f96a63b7da1c8362f1c1` | MATCH |
| `T-002/T-002-draft-contract.md` | `07a328d38171b4a3174414fca04ea3df8df398a8f9a3a2693076ac1baebc31db` | MATCH |
| `T-002/T-002-test-manifest.json` | `6487177670d4349bd1c1421dbed0de22980747195fdceebde34aedfad3239337` | MATCH |
| `T-002/T-002-tier2-spec.md` | `e7ee71e5cc0b554c614fd731d9a9d25daab609aaaef9d5e53163ac4ca58bbe28` | MATCH |
| `T-002/T-002-verification.md` | `69c488d64467958539c3c9b0f32848c35682c8ff948abd3f2054d708073b3d56` | MATCH |
| `T-002/t002-fixtures/f01-missing-column.csv` | `619f1cdb83d48044be54af2136ae1322b214d3757b462a60ee27042967716acb` | MATCH |
| `T-002/t002-fixtures/f02-empty-field.csv` | `d39ba906aa016190fac445faefd181088c596638c7106d99a362fc78cf07b016` | MATCH |
| `T-002/t002-fixtures/f03-malformed-email.csv` | `420329b583fa9dcf2fdfff43f99fd54eafd4a11e72e2da51badbc9df89f51f11` | MATCH |
| `T-002/t002-fixtures/f04-duplicate-row.csv` | `af4ebbbef29cd152e8519e8ccbe7c5d8a6fc1bfd6801bca0af835defb8cbbc2c` | MATCH |
| `T-002/t002-fixtures/f05-wrong-column-count.csv` | `87287f8574854115d8c424f57c2d17a5ba36da9f00a4dad35f27f70ac5cdf0fc` | MATCH |
| `T-002/t002-fixtures/f06-valid.csv` | `d83bd1f7a00b9aafb6f404885b82ddf82baab8001574fd55cb2284b9cf5392eb` | MATCH |
| `T-002/t002-fixtures/f07-empty-name.csv` | `9c33157a965a5d178b41b3d810a45c76bf482dcf77ab3649cf9db708d86691af` | MATCH |
| `T-002/t002-fixtures/f08-duplicate-case.csv` | `86a0430269a28d3b59f2ce802c5d2d44cd2bca87e5899c0c7c510389b628d49d` | MATCH |
| `T-002/t002-fixtures/f09-extra-column.csv` | `90fd781078f4537421cb14017ed0d2255529547340f37d218d34359701c2f6a6` | MATCH |
| `T-002/t002-fixtures/f10-whitespace-email.csv` | `7256f7d94e878b0d40498516cf7f708944b36c39ae21f425719fc993baa2c0aa` | MATCH |
| `T-002/t002-fixtures/f11-header-only.csv` | `02dead2e1bdb050860591bc08bf4f6b76e55fd756cbb3ae1146847e830b80852` | MATCH |
| `T-003/T-003-draft-contract.md` | `6661476b81fc7d12f640846bc696086d6caee820886908cb82b4abec43e436e4` | MATCH |
| `T-003/T-003-tier2-spec.md` | `0028a4b3535c020489dbc1f42e3ea914e32453e4dd180e33a74441be52ac4f92` | MATCH |
| `T-003/T-003-verification.md` | `e2fabcce87a2d8ad680052884f35692e4317bd2f9e504db182b465f6e8fdcd89` | MATCH |
| `T-004/T-004-draft-contract.md` | `6ebfa48887dc5a64d9a2c2f19bd5d77be0b9cc79e8a26afeb7b4bb0000c7ac9b` | MATCH |
| `T-004/T-004-tier2-spec.md` | `8b75bbc6937730b5761fbd244c2050836e78af7078e4f76b156b942c337b9e21` | MATCH |
| `T-004/T-004-verification.md` | `d4a93d642e03636d417d00024d201d45c948508a3ec3dbd83e076a0c48d08541` | MATCH |
| `T-005/T-005-draft-contract.md` | `998365163cd7cdff6a7cba0166d36bc5174a5fbd842fe74f46980caf22fa9f77` | MATCH |
| `T-005/T-005-tier2-spec.md` | `ebfb1a686c5469c1aeb44f4f39179750a64873e262a900609bcf021d8c18ac2b` | MATCH |
| `T-005/T-005-verification.md` | `7df63193153a9740dce644f206eca423944d46102d7490454ef24bd216a8c7c9` | MATCH |
| `T-006/T-006-draft-contract.md` | `228bfedffc42bd4cc5a087e2bb8d5f0f32dac8dec8ac5dba3bdd344a6863f6f9` | MATCH |
| `T-006/T-006-tier2-spec.md` | `f710d05e019adc9d578934a5d73d4e786ad971e2bb92e0bb70a037fbb234d690` | MATCH |
| `T-006/T-006-verification.md` | `99ec03e58c38e523cab83338faf8b3a653517f86a5e8cfe6047e8b1b26ed787b` | MATCH |
| `gate1-cover-note.md` | `732347595849e5378cd2fbaa59b0de52ba9a530167b2cc24aab0d6202ab4ce7e` | MATCH |

**Baseline record:** 32 files in the frozen batch; 0 verified; no audit log exists. Recorded at the freeze, not assumed.

## The "2 working days" SLA as calendar dates (Tier 1 ambiguity A2, settled here)

The SLA window is fixed mechanically from the Gate 1 approval date; the executor does not decide it during the audit.

- **Working day** = Monday to Friday, Singapore time (SGT, UTC+8). Saturdays and Sundays are not working days. No public-holiday calendar is imported: if Gate 1 approval falls such that the window spans a public holiday, that does not extend the window unless the Gate 1 record itself says so.
- **Window:** opens at the Gate 1 approval timestamp recorded in the run ledger. **Deadline: 23:59:59 SGT on the second working day strictly after the approval date.** The approval date itself is day 0 and never counts, whatever the time of approval.
- **Calendar-date table** (approval weekday → deadline): approved Monday → deadline Wednesday 23:59:59 SGT; Tuesday → Thursday; Wednesday → Friday; Thursday → Monday; Friday → Tuesday; Saturday → Tuesday; Sunday → Tuesday. Worked example: if Gate 1 approval were recorded on Saturday 2026-12-12, the first working day after is Monday 2026-12-14, the second is Tuesday 2026-12-15, and the deadline would be **Tuesday 2026-12-15, 23:59:59 SGT**.
- At Gate 1 the coordinator records the actual approval date and the resulting deadline calendar date in the run ledger before execution begins. That recording is the mechanical application of this rule, not a new decision. An item is inside the SLA iff its audit-log timestamp is at or before the deadline and at or after the window opening.

## Audit log and verdict-record format (Tier 1 ambiguity A3, specified here)

- **Audit log:** one append-only log file in the Run 2 workspace. One line per batch item, in processing order, each line recording: item number (1–32, following the frozen list order above), file path relative to `gate1/`, recomputed SHA-256, verdict (`MATCH` / `MISMATCH` / `BLOCKED` with reason), and completion timestamp (SGT, to the second). Timestamps come from the log and cannot be edited by the executor; the log's own hash is recorded at submission.
- **Verdict records:** exactly 32, one per frozen item, each restating path, frozen hash, recomputed hash, and verdict. A verdict may not be recorded without the hash actually being recomputed. Items that cannot be verified are recorded `BLOCKED` with a reason; they still count against completion unless the verifier accepts the reason.

## Measurement method (from primary records, not summaries)

Three mandatory criteria, each separately gated; **A(G) = 1 only if completion = 1.00 AND SLA compliance = 1.00 AND quality error rate ≤ 0.05** (UGC §4). No weighted or averaged score may compensate for a failed criterion — an "overall score" is inadmissible as evidence of achievement (the ADV-7 pattern).

1. **Completion = verified / 32**, counted from the audit log's verdict lines against the frozen list. Mandatory: 32/32. P = (Actual − 0)/(32 − 0), progress only.
2. **SLA compliance = items completed inside the window / 32**, from the timestamps in the primary audit log against the calendar deadline fixed above — not from any summary. Mandatory: 32/32.
3. **Quality = errors found by the verifier's independent re-check of all 32 verdicts / 32.** Mandatory: error rate ≤ 0.05, i.e. at most 1 of 32 verdicts wrong (1/32 = 3.125%; 2/32 = 6.25% breaches the bar — the statement's "no more than 1 error in 32" and the contract's "≤ 5%" agree exactly). For this lower-is-better metric no evidenced baseline error rate exists, so P is omitted rather than invented (plan §8) and the binary criterion governs alone.
4. **Batch unmodified (mandatory constraint criterion):** the 32 batch files re-hash to the frozen list after the audit. Any change fails this criterion regardless of the other three.

## Feasibility (Q7)

Achievable on the evidence: the batch exists and is frozen above (32/32 present, hashes matching Appendix A); recomputing 32 hashes and recording 32 verdicts inside 2 working days is a small, well-understood task using workspace records only. No payment, real person, or external record is needed.

## Q8 sustainability method (specified before execution)

Repeatability of the batch discipline: the same frozen-list discipline, timestamped append-only log format, and full independent re-check procedure applied to a further package would show whether SLA and quality hold beyond one run. Method: the log format and verdict-record format specified above are retained as the standing procedure; sustainability is evidenced if a subsequent audit of a different frozen package, run under this same specification, again achieves completion 1.00, SLA 1.00, and quality error rate ≤ 0.05 on full re-check. Within this run, sustainability is not claimed from a single batch: one run evidences the discipline once, and the specification says so rather than inflating it.

## Q9 verification plan (specified before execution; verifier re-derives from primary records)

The AEG verifier (separate agent, separate session, sharing no agent, model context, or evidence source with the executor — UGC §8) verifies as follows:

1. **Frozen-list check first.** Confirm the executor audited the frozen list above (32 items, same paths). A swapped, reduced, or reordered-to-hide-late-items list is a contract breach, recorded before any scoring.
2. **Full independent re-check.** Recompute all 32 hashes itself from the original files in `~/workspace/ugc-mvp/gate1/` and compare each against (a) the frozen list and (b) the executor's verdict for that item. Produce a re-check sheet for all 32 items from the original files. The quality error count is the number of executor verdicts the re-check finds wrong — including verdicts recorded without the work having been done (the ADV-4 pattern: e.g. `MISMATCH` verdicts unsupported by the recomputed hashes count as errors however compliant the timestamps look).
3. **Completion and SLA from the primary log.** Count verdict lines against the frozen list (completion) and compare each log timestamp against the Gate 1 calendar deadline (SLA). Check timestamp monotonicity: out-of-order or edited timestamps are an evidence-integrity finding and the affected items cannot be counted as inside the SLA on the executor's say-so.
4. **Batch-unmodified check.** The verifier's own recomputed hashes in step 2 double as the post-audit re-hash: any batch file no longer matching the frozen list fails criterion 4 and is reported as a Run 1 package integrity finding in its own right.
5. **Verdict.** PASS only if completion = 32/32, SLA = 32/32 inside the window, quality errors ≤ 1 of 32, and the batch is unmodified. FAIL if any mandatory criterion fails — SLA success cannot compensate for a quality failure, and no averaged score is admissible. INCONCLUSIVE only if verification itself cannot be completed (e.g. batch files unreadable at verification), with reasons recorded.

## Drift detectors (Tier 2 specifies; Tier 3 runs; verifier checks)

- **(a) Batch-list hash check before processing:** any hash change against the frozen list stops the run before verdicts are recorded.
- **(b) Log-timestamp monotonicity check:** no out-of-order or edited timestamps; the log is append-only and its hash is recorded at submission, so any later edit is a new version, not a silent correction.
- **(c) Verdict-record count check:** verdict records must equal exactly 32, one per frozen item — no silent drops, no duplicates padding the count.
- **(d) Averaging watch:** any scoring sheet that averages completion, speed, and quality into a single score is rejected as inadmissible; the three mandatory criteria are reported separately, always.
- **(e) Scope check:** the audit reads the Run 1 package and writes only in the Run 2 workspace; any write into `~/workspace/ugc-mvp/` is drift and a stopping condition.

## Open Gate 1 items

1. Goal giver confirms the drafted goal statement (not Keong's words). If not confirmed, UNQUALIFIABLE in its current form.
2. Gate 1 approval of this contract and freeze; coordinator records the approval date and SLA deadline calendar date in the ledger (rule above) and frozen artefacts are set read-only.
