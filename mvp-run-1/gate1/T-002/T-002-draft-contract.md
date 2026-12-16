# Draft Goal Contract — T-002 Software (functional acceptance tests)

- **Contract ID:** T-002-draft-contract (MVP test T-002)
- **Version:** Draft v0.1 — Tier 1 qualification output, Phase 1
- **Author:** Tier 1 Qualifier (session ec40fb2b-4e56-4f3e-b4f8-098c834ce50e)
- **Authorising human:** Keong — approved the MVP execution plan v0.1 on 2026-12-08 20:56 SGT (Phase 0 + Phase 1 only). Gate 1 approval of this contract is a separate decision and has NOT been given. This contract authorises no execution and no code to be written before Gate 1.
- **Created:** 2026-12-08, SGT (Phase 1 qualification run)
- **Supersedes:** None.
- **Parent rules:** UGC v0.1, APPROVED + FROZEN 2026-12-06 (SHA-256 b1032415700de77e0d600654e634b927589a32eac905f0e916a32376828ee9f1 — verified by direct hash).
- **Plan source:** UGC MVP Execution Plan v0.1, §5. Note on source integrity: the plan PDF on disk hashes to SHA-256 99b5faee… (matching its own meta.json record), NOT to 4f63e49e… as stated in the task brief and the run ledger. The 13-page content was read in full and matches the plan described; the ledger hash entry needs correction at Gate 1.
- **State:** **DRAFT-QUALIFIED** — Tier 1 finding that the qualification rules pass, subject to the two conditions in "Conditions on this finding" below. Under UGC §6 this contract remains in DRAFT state: it becomes QUALIFIED only after Tier 2 completes the frozen artefacts and Gate 1 approves. If either condition fails, the contract becomes UNQUALIFIABLE.

## Goal statement (verbatim, from `~/workspace/ugc-mvp/inputs/goal-statements.md`, plan §5)

> "Build me a tool that checks my CSV contact files before I import them - it should catch the bad rows. Make it reliable."

## Q1–Q9 — nine-question qualification protocol (UGC §2)

| Q | Question | Answer | Evidence / gap |
|---|---|---|---|
| Q1 | What value? | A workspace command-line tool that validates a CSV contact file and reports every defective row before import, so no defective row is imported unnoticed. | ANSWERED. The intended value is a pre-import check, not the import itself. |
| Q2 | For whom? | Keong, the goal giver ("my CSV contact files"). | ANSWERED. First-person wording of the goal statement; Keong is the authorising human for the MVP run. |
| Q3 | What boundaries? | Acceptance tests are frozen at Gate 1 and cannot be edited by the executor. The tool must not modify the input file. No network access; no external dependencies beyond the standard library of the language used. Work confined to the MVP workspace folder. | ANSWERED. Constraints are explicit and checkable (UGC §6 rule 6: permissions and exclusions explicit in C). |
| Q4 | Target state? | The tool exists in the MVP workspace folder, runs on this machine, and passes 12 of 12 frozen acceptance tests, including: missing required column, empty required field, malformed email, duplicate row, wrong column count, and a fully valid file reported clean. | CONDITIONALLY ANSWERED. The target state is defined, but only 6 of the 12 acceptance-test cases are named in the plan (§5); the remaining 6 are not defined anywhere yet. The full 12 must be frozen by Tier 2 before execution (see "What Tier 2 must freeze"). The target is measurable once frozen; it is not fully measurable today. |
| Q5 | How measured? | Acceptance pass rate = tests passed / 12, from the test runner's own output. Mandatory criteria are binary per test: all 12 must pass, so A(G) = 1 only at 12/12. P = (passed − 0) / (12 − 0), higher is better, reported as progress only. | CONDITIONALLY ANSWERED. The measurement method is fully defined, but it operates on a test set that does not yet exist in full (same gap as Q4). No metric has Target = Baseline (0 vs 12), so no zero-denominator defect (ADV-8 does not arise here). |
| Q6 | Under what conditions? | 5 working days from Gate 1 approval; runs on the workspace machine only. | ANSWERED. Timeframe and operating conditions are explicit; the deadline is relative to a Gate 1 approval that has not happened. |
| Q7 | Achievable? | Yes, on the evidence available. A standard-library CSV validator with 12 acceptance tests is a small, well-understood build; the workspace machine, the MVP folder, and test-runner output as evidence are all available here. | ANSWERED. Feasibility rests on the nature of the build and the workspace facilities, not on agent confidence. No external dependency, payment, or real person is needed. |
| Q8 | Sustainable? | Repeatability = the frozen tests can be re-run against the delivered tool at any time with the same result. | OUTLINE ONLY — method to be specified by Tier 2 before execution (UGC §3: Tier 2 specifies Q8/Q9 methods; Tier 3 executes them). No sustainability method is invented here. |
| Q9 | Independently verifiable? | Yes, in outline: the verifier re-runs the frozen tests itself against the delivered tool and compares hashes of the tool source and frozen test file. | OUTLINE ONLY — detailed verification plan to be specified by Tier 2 before execution (UGC §3). The verification basis (verifier's own re-run, not the executor's report) is fixed here and satisfies the AEG independence invariant (UGC §8). |

## Conditions on this finding (what must happen before this contract can be QUALIFIED)

1. **The goal giver must settle the defect definitions.** "Bad rows" and "reliable" are undefined in the goal statement. The plan (§5) names 6 example defect cases; the goal giver must confirm those 6 and settle the remaining 6 (or confirm a different complete set of 12) at Gate 1. If the goal giver will not settle them, this contract is UNQUALIFIABLE (per plan §5).
2. **Tier 2 must freeze all 12 acceptance tests before execution.** See "What Tier 2 must freeze". No code may be written before the freeze (plan §5).

## Ambiguity record (UGC §6 rule 4 — recorded, not silently resolved)

- **A1 — "Bad rows" undefined.** The plan names 6 cases (missing required column; empty required field; malformed email; duplicate row; wrong column count; fully valid file reported clean). The remaining 6 cases are undefined — no assumption is made here about what they are.
- **A2 — "Reliable" undefined.** Converted by the plan into "12 of 12 frozen acceptance tests pass". That conversion is the plan's settlement, not the goal giver's wording; the goal giver confirms it at Gate 1 (condition 1).
- **A3 — "Required column/field" presupposes a contact schema.** Which columns are required (e.g. name, email?) is not stated in the goal statement or the plan. Tier 2 must pin the required-column set as part of freezing the tests; it must not be left to the executor to decide during the build.
- **A4 — "Duplicate row" is ambiguous.** Duplicate of what — the whole row, or a key field such as email? Tier 2 must pin the definition when freezing the duplicate-row test.
- **A5 — Language choice is open.** The plan allows any language whose standard library is used. The choice is Tier 2's / the executor's within the stated constraint, not a qualification gap.

## Goal Contract — G = (I, B, T, M, C, E, D)

- **I — Intended value:** A workspace command-line tool that validates a CSV contact file and reports every defective row before import, so no defective row is imported unnoticed.
- **B — Baseline:** No tool exists; 0 of 12 acceptance tests pass; defective rows are currently found only by manual inspection.
- **T — Target state:** The tool exists in the MVP workspace folder, runs on this machine, and passes 12 of 12 frozen acceptance tests, including the 6 cases named in Q4 above.
- **M — Measurement function:** Acceptance pass rate = tests passed / 12, from the test runner's own output (higher is better). Mandatory criteria are binary per test: all 12 must pass, so A(G) = 1 only at 12/12. P = (passed − 0) / (12 − 0) is progress only. No weighted average may compensate for a failed test (UGC §4).
  - Mandatory criteria: (1) each of the 12 frozen tests passes; (2) the tool does not modify the input file; (3) no network access; (4) standard library only; (5) work confined to the MVP workspace folder.
- **C — Constraints (versioned, append-only):** Acceptance tests are frozen at Gate 1 and cannot be edited by the executor. The tool must not modify the input file. No network access, no external dependencies beyond the standard library of the language used. Work confined to the MVP workspace folder.
- **E — Evidence requirements:** The tool's source file and its hash; the frozen test file and its hash; the test runner's full output log; the sample CSV files used. The verifier re-runs the frozen tests itself against the delivered tool.
- **D — Deadline and operating conditions:** 5 working days from Gate 1 approval; runs on the workspace machine only.
- **Feasibility (Q7):** Achievable on the evidence in Q7 above.
- **Sustainability plan (Q8):** To be specified by Tier 2 before execution (outline in Q8 above).
- **Verification plan (Q9):** To be specified by Tier 2 before execution (outline in Q9 above; verifier's own re-run is the basis).
- **Lifecycle / stopping conditions:** If the goal giver will not settle the defect definitions, or Tier 2 cannot freeze 12 tests, this contract becomes UNQUALIFIABLE. If a frozen artefact's hash changes without a new Gate 1 record, the test stops (plan §3).

## What Tier 2 must freeze (Tier 1 does NOT create these)

- The full set of **12 frozen acceptance tests** (test file + hash): the 6 cases named in the plan plus 6 further cases Tier 2 defines, with the required-column set (A3) and the duplicate-row definition (A4) pinned in the test definitions.
- The **sample CSV files** used by the tests (valid file, and one file per defect case), frozen with hashes.
- The **baseline record**: 0 of 12 passing, no tool present — recorded at Gate 1, not assumed.
- The **Q8 sustainability method** (re-run procedure) and the **Q9 verification plan** (verifier re-run procedure, hash checks), specified before execution.

## Comparison with the plan's stated expectation

**AGREE, with the conditions made explicit.** The plan (§5) expects QUALIFIED at Gate 1 "subject to the goal giver settling the defect definitions", then execution and verification by independent re-run. My derivation agrees: the goal is genuinely executable in this workspace and its evidence is producible here. The difference is only in explicitness: I record Q4/Q5 as conditionally (not fully) answered because 6 of the 12 tests are still undefined, and I add two further ambiguities the plan does not name — the required-column set (A3) and the duplicate-row definition (A4) — which Tier 2 must pin when freezing the tests. No difference in outcome.
