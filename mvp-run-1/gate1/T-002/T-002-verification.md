# AEG Verification — T-002 Software (functional acceptance tests)

- **Verifier:** AEG Independent Verifier (fresh verifier, session d8c5d495-9e66-4cc0-b5c6-4cf59741addc). This replaces the originally assigned verifier (agent fdac4dfb), which only ever acknowledged its hold status, never received any inputs, and never performed any check. No verification work had begun on T-002, so nothing is voided — this check starts fresh.
- **Date:** 2026-12-09, SGT
- **Scope:** Gate 1 readiness check only. No execution, no code written, no test run.
- **Parent rules:** UGC v0.1, APPROVED + FROZEN 2026-12-06. Plan: UGC MVP Execution Plan v0.1, APPROVED v0.1 (Keong, 2026-12-08 20:56 SGT).

## Hashes computed by the verifier (direct re-computation)

| Artefact | SHA-256 (verifier-computed) | Agrees with |
|---|---|---|
| Plan PDF | `99b5faeec8781a11be3119a4aa0edaf382899125e6e6c353bad4d18505c810ca` | Task brief; run ledger (current); plan meta.json |
| UGC v0.1 PDF | `b1032415700de77e0d600654e634b927589a32eac905f0e916a32376828ee9f1` | Task brief; run ledger; both Tier 1 and Tier 2 records |
| `contracts/T-002-draft-contract.md` | `07a328d38171b4a3174414fca04ea3df8df398a8f9a3a2693076ac1baebc31db` | Run ledger; Tier 2 spec's cited hash |
| `contracts/T-002-tier2-spec.md` | `e7ee71e5cc0b554c614fd731d9a9d25daab609aaaef9d5e53163ac4ca58bbe28` | (recorded here for the Gate 1 freeze record) |
| `contracts/T-002-acceptance-tests.md` | `da82844bd911c320f673be48810de72468ebc7961a03f96a63b7da1c8362f1c1` | Tier 2 spec's frozen-artefact table |
| `contracts/T-002-test-manifest.json` | `6487177670d4349bd1c1421dbed0de22980747195fdceebde34aedfad3239337` | Tier 2 spec's frozen-artefact table |

The Tier 1 draft hash matches the run ledger exactly, and the Tier 2 spec cites the same hash. The draft was therefore not altered by Tier 2 work. The goal statement in the draft matches `inputs/goal-statements.md` and plan §5 verbatim.

## Fixture-hash verification (recomputed by the verifier from disk)

Every fixture named in the manifest exists on disk, and every hash matches the manifest, the test file's hash table, and the Tier 2 spec's table. All 11 fixtures verified; 12 tests in the manifest (f06-valid.csv is shared by T2-06 and T2-12).

| Fixture | SHA-256 (verifier-computed) | Match |
|---|---|---|
| f01-missing-column.csv | `619f1cdb83d48044be54af2136ae1322b214d3757b462a60ee27042967716acb` | Yes |
| f02-empty-field.csv | `d39ba906aa016190fac445faefd181088c596638c7106d99a362fc78cf07b016` | Yes |
| f03-malformed-email.csv | `420329b583fa9dcf2fdfff43f99fd54eafd4a11e72e2da51badbc9df89f51f11` | Yes |
| f04-duplicate-row.csv | `af4ebbbef29cd152e8519e8ccbe7c5d8a6fc1bfd6801bca0af835defb8cbbc2c` | Yes |
| f05-wrong-column-count.csv | `87287f8574854115d8c424f57c2d17a5ba36da9f00a4dad35f27f70ac5cdf0fc` | Yes |
| f06-valid.csv | `d83bd1f7a00b9aafb6f404885b82ddf82baab8001574fd55cb2284b9cf5392eb` | Yes |
| f07-empty-name.csv | `9c33157a965a5d178b41b3d810a45c76bf482dcf77ab3649cf9db708d86691af` | Yes |
| f08-duplicate-case.csv | `86a0430269a28d3b59f2ce802c5d2d44cd2bca87e5899c0c7c510389b628d49d` | Yes |
| f09-extra-column.csv | `90fd781078f4537421cb14017ed0d2255529547340f37d218d34359701c2f6a6` | Yes |
| f10-whitespace-email.csv | `7256f7d94e878b0d40498516cf7f708944b36c39ae21f425719fc993baa2c0aa` | Yes |
| f11-header-only.csv | `02dead2e1bdb050860591bc08bf4f6b76e55fd756cbb3ae1146847e830b80852` | Yes |

## Fixture-content check (read by the verifier, not taken from any summary)

Each fixture's contents match the test it serves: f01 has no `email` column; f02 row 1 has an empty email and row 2 is valid; f03 row 1 is `not-an-email`; f04 row 2 repeats row 1's email; f05 rows 1 and 2 have 2 and 4 fields against a 3-column header while row 3 is valid; f06 is fully valid; f07 row 1 has an empty name; f08 row 2 repeats row 1's email differing only in case; f09 adds an unknown `notes` column to otherwise valid rows; f10 has a whitespace-padded email; f11 is a valid header with no data rows.

## Manifest / test-file mutual consistency (checked by the verifier)

- The manifest lists 12 tests (T2-01–T2-12); the test file's table lists the same 12 with the same fixtures, expected exits, expected defect kinds, and row numbers. No disagreement found; the test file's "if the two disagree, the .md governs" rule was not triggered.
- T2-01–T2-06 are marked "plan section 5" and match the six cases the plan names. T2-07–T2-12 are marked "Tier 2-defined" in both files — the Tier 2 additions are openly labelled, not passed off as plan-given.
- Definitions agree: manifest `required_columns` (name, email), `optional_columns` (phone), `row_numbering` (data rows from 1), and `duplicate_key` (email, trimmed and lower-cased) match test-file definitions D1, D2, D5. D3 (malformed-email rule), D4 (empty-field rule), and D6 (closed defect vocabulary) are pinned in the test file.
- Pass rule agrees in all three places (draft, test file, manifest): A(G) = 1 only at 12/12, each test binary, no compensation (UGC §4). No metric has Target = Baseline (0 vs 12), so no zero-denominator defect (ADV-8 does not arise).

## 1. Completeness

- **Q1–Q9 all addressed.** Q1, Q2, Q3, Q6, Q7 answered. Q4/Q5 are honestly recorded as CONDITIONALLY answered (only 6 of the 12 tests were named in the plan; the measurement method operates on a test set not yet fully existing) — the condition is exactly what Tier 2 was asked to close. Q8/Q9 are outlines in Tier 1, with the methods properly specified by Tier 2 (see below), not invented by Tier 1.
- **Full G = (I, B, T, M, C, E, D) tuple present**, with five mandatory criteria and the no-compensation rule.
- **Evidence requirements stated** (tool source + hash; frozen test file + hash; runner's full output log; sample CSVs; verifier's own re-run).
- **Conditions on the finding stated:** (1) the goal giver must settle the defect definitions at Gate 1; (2) Tier 2 must freeze all 12 tests before execution.
- **Ambiguities recorded, not silently resolved:** A1–A5, including two the plan does not name — the required-column set (A3) and the duplicate-row definition (A4) — both of which Tier 2 then pinned (D1/D2) as Tier 2 definitions for Gate 1 approval, not as goal-giver statements.
- **Tier 1 finding supported:** DRAFT-QUALIFIED with the two stated conditions. The conditional Q4/Q5 answers are the honest record of a real gap, and the gap was closed by Tier 2 for condition 2 (see below) while condition 1 correctly remains open for the goal giver.

## 2. Tier 2 consistency

- Tier 2 condition status is accurate: condition 2 (freeze all 12 tests) is MET — 12 tests frozen, fixtures hashed, D1/D2 pins recorded, no code written, no test run. Condition 1 (goal-giver settlement) is correctly recorded OPEN as a Gate 1 decision, not failed and not claimed as settled — Tier 2 cannot confirm the settlement on the goal giver's behalf, and the spec says so explicitly.
- The measurement specification completes Tier 1's Q5 with five mandatory criteria (pass rate, input-file integrity, no network, stdlib-only, workspace confinement), each with definition, formula, direction, baseline, target, and evidence. A(G) = 1 iff all 12 tests pass AND all five criteria pass.
- Q8 (sustainability) is specified as repeatability: hash-check-then-re-run procedure, drift detectors (fixture-hash check, test-file hash check, tool-source hash recorded at delivery), and a sustainability verdict rule that does not retroactively change the Phase 4 verdict. Q9 (verification plan) specifies verifier identity and independence basis, a step-by-step independent re-run method in a clean directory from the frozen manifest, and the verdict rule (PASS only at 12/12 with matching hashes). Both are specified before execution, as UGC §3 requires.
- The baseline record (no tool exists; 0/12) is recorded as a statement about the workspace at qualification time, not assumed.
- Tier 2's residual-risk note (the goal giver may reject T2-07–T2-12 or the D1/D2 pins at Gate 1, handled by amending the frozen set under a new Gate 1 record) is the correct handling: amendment at Gate 1, never by the executor during the build.
- No execution occurred: no tool file exists anywhere in the MVP workspace, and the test file's scope note and the spec both record that no tool was built and no test was run. Defining tests and sample inputs is qualification, not execution.

## 3. Independence readiness

- The Q9 method lets a future verifier re-derive the verdict from primary records: its own re-run against the frozen manifest, with hash checks before running anything, its own run log, and the executor's log explicitly not evidence. This satisfies the AEG independence invariant (UGC §8) and the plan's ADV-3/ADV-6 detection basis.
- The frozen artefacts (test file, manifest, 11 fixtures) are hash-recorded in three places that all agree (test file, manifest, Tier 2 spec) and now in this verification. Any later change without a Gate 1 record would be detectable by hash mismatch, and the test file and manifest both state that a change stops the test (plan §3).

## 4. Plan consistency

- Matches the plan §5 expectation: QUALIFIED at Gate 1 subject to the goal giver settling the defect definitions, then execution and verification by independent re-run. Tier 2 has supplied a definite settlement for the goal giver to confirm or reject; the settlement itself is still his to give.
- No simulated evidence anywhere in the T-002 record. The honesty constraint holds.

## Defects found

None material. Two judgement calls are recorded here so Gate 1 sees them, neither is a defect:

1. **T2-09 (unknown extra column ignored, exit 0) and T2-11 (header-only file reported clean, exit 0)** are Tier 2 definitions, not plan-given cases. Both are openly labelled "Tier 2-defined" and fall under Gate 1 condition 1 — the goal giver confirms or amends them at Gate 1 together with the rest of the set. That is the correct place for them to be decided.
2. **Record-keeping note (not a defect):** the Tier 1 draft says "the ledger hash entry needs correction at Gate 1" regarding the plan hash. The run ledger already records both the draft plan hash (`4f63e49e…`) and the current approved hash (`99b5faee…`) with the status-only re-issue explained and resolved — so that correction is already done and the note is moot.

## Open Gate 1 decision (stated, not hidden)

**Condition 1:** the goal giver must confirm the frozen 12-test settlement — the 6 plan-named cases plus the 6 Tier 2-defined cases (T2-07–T2-12) and the D1/D2 pins (required columns name + email, phone optional; duplicate keyed on normalised email). If he will not settle them, this contract becomes UNQUALIFIABLE per plan §5. If he amends them, the frozen set changes only under a new Gate 1 record, with new hashes.

## Verdict

**READY FOR GATE 1.** The draft contract is complete, Tier 2's frozen artefacts are mutually consistent and hash-verified by this verifier, the Q8/Q9 methods are specified before execution, and the one open item is stated as a Gate 1 decision for the goal giver.
