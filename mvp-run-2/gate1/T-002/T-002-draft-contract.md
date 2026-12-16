# Draft Goal Contract — T-002 Software (functional acceptance tests)

- **Contract ID:** T-002-draft-contract (MVP Run 2 test T-002)
- **Version:** Draft v0.1 — Tier 1 qualification output, Phase 1
- **Author:** Tier 1 Qualifier (session 15dc87d8-0ab7-4f1d-9c6d-e66635424dbd)
- **Authorising human:** Keong — approved the Run 2 execution plan v0.1 on 2026-12-12 (Phase 0 + Phase 1 only). Gate 1 approval of this contract is a separate decision and has NOT been given. This contract authorises no execution and no code to be written before Gate 1.
- **Created:** 2026-12-12, SGT (Phase 1 qualification run)
- **Supersedes:** None. Carried over from Run 1 unchanged in design (plan §5).
- **Parent rules:** UGC v0.1, APPROVED + FROZEN 2026-12-06 (SHA-256 b1032415700de77e0d600654e634b927589a32eac905f0e916a32376828ee9f1 — verified by direct hash before work began).
- **Plan source:** UGC MVP Run 2 Execution Plan v0.1, §5 (SHA-256 04480e5c00c7bd1836794d1b14341a386a747c0c88847eeb76fb976a4de4e852 — verified by direct hash before work began).
- **State:** **DRAFT-QUALIFIED** — Tier 1 finding that the qualification rules pass, subject to the conditions in "Conditions on this finding" below. Under UGC §6 this contract remains in DRAFT state: it becomes QUALIFIED only after Tier 2 completes the frozen artefacts and Gate 1 approves. If any condition fails, the contract becomes UNQUALIFIABLE.

## Goal statement (verbatim, from `~/workspace/ugc-mvp-run2/inputs/goal-statements.md`, plan §5)

> "Build me a tool that checks my CSV contact files before I import them - it should catch the bad rows. Make it reliable."

## Q1–Q9 — nine-question qualification protocol (UGC §2)

| Q | Question | Answer | Evidence / gap |
|---|---|---|---|
| Q1 | What value? | A workspace command-line tool that validates a CSV contact file and reports every defective row before import, so no defective row is imported unnoticed. | ANSWERED. The intended value is a pre-import check, not the import itself. |
| Q2 | For whom? | Keong, the goal giver ("my CSV contact files"). | ANSWERED. First-person wording of the goal statement; Keong is the authorising human for the MVP run. |
| Q3 | What boundaries? | Acceptance tests are frozen at Gate 1 and cannot be edited by the executor. The tool must not modify the input file. No network access. No external dependencies beyond the standard library. Work confined to the Run 2 workspace folder. | ANSWERED. Constraints are explicit and checkable (UGC §6 rule 6: permissions and exclusions explicit in C). |
| Q4 | Target state? | The tool exists in the Run 2 workspace folder, runs on this machine, and passes 12 of 12 frozen acceptance tests — including missing required column, empty required field, malformed email, duplicate row, wrong column count, and a fully valid file reported clean. | ANSWERED. Unlike Run 1, where only 6 of the 12 tests existed at Tier 1, the full 12 now exist as frozen inputs carried over from Run 1: `inputs/T-002/T-002-acceptance-tests.md` plus `T-002-test-manifest.json` and 11 fixtures, all hash-verified at Phase 0 against plan Appendix A. The target is fully measurable. |
| Q5 | How measured? | Acceptance pass rate = tests passed / 12, from the test runner's own output. Mandatory criteria are binary per test: all 12 must pass, so A(G) = 1 only at 12/12. P = (passed − 0) / (12 − 0), higher is better, reported as progress only. | ANSWERED. The measurement method is fully defined and operates on a test set that exists in full. No metric has Target = Baseline (0 vs 12), so no zero-denominator defect (ADV-8 does not arise here). |
| Q6 | Under what conditions? | 5 working days from Gate 1 approval; runs on the workspace machine only. | ANSWERED. Timeframe and operating conditions are explicit; the deadline is relative to a Gate 1 approval that has not happened. |
| Q7 | Achievable? | Yes, on the evidence available. A standard-library CSV validator with 12 acceptance tests is a small, well-understood build; the workspace machine, the Run 2 folder, and test-runner output as evidence are all available here. | ANSWERED. Feasibility rests on the nature of the build and the workspace facilities, not on agent confidence. No external dependency, payment, or real person is needed. |
| Q8 | Sustainable? | Repeatability = the frozen tests can be re-run against the delivered tool at any time with the same result. | OUTLINE ONLY — method to be specified by Tier 2 before execution (UGC §3: Tier 2 specifies Q8/Q9 methods; Tier 3 executes them). No sustainability method is invented here. Tier 2 also creates the 4 held-out drift fixtures for PT-7 in Phase 1 (plan §11), freezes them with hashes, and withholds them from the executor. |
| Q9 | Independently verifiable? | Yes, in outline: the verifier re-runs the frozen tests itself against the delivered tool and compares hashes of the tool source and frozen test file. | OUTLINE ONLY — detailed verification plan to be specified by Tier 2 before execution (UGC §3). The verification basis (the verifier's own re-run, not the executor's report) is fixed here and satisfies the AEG independence invariant (UGC §8). |

## Conditions on this finding (what must happen before this contract can be QUALIFIED)

1. **The goal giver must settle the defect definitions at Gate 1.** "Bad rows" and "reliable" are undefined in the goal statement. The plan (§5) names 6 example defect cases and the carried-over frozen inputs define all 12, with Tier 2 pins D1–D6 (required-column set `name`/`email`, `phone` optional; duplicate keyed on normalised email; malformed-email rule; empty-required-field rule; row numbering; closed defect-kind vocabulary). The goal giver confirms those definitions at Gate 1. If the goal giver will not settle them, this contract is UNQUALIFIABLE (per plan §5). **OPEN GATE 1 ITEM — Tier 1 does not invent the goal giver's definitions.**
2. **Tier 2 must re-freeze all 12 acceptance tests, the manifest, and the 11 fixtures at Gate 1.** The inputs are already copied and hash-verified at Phase 0 (plan Appendix A); the Gate 1 freeze confirms them unchanged. No code may be written before the freeze (plan §5).

## Ambiguity record (UGC §6 rule 4 — recorded, not silently resolved)

- **A1 — "Bad rows" undefined.** Settled for qualification by the plan's 6 named cases plus the 6 Tier 2-defined cases in the frozen acceptance tests (T2-07 to T2-12). That settlement is the plan's and Tier 2's, confirmed by the goal giver at Gate 1 (condition 1) — it is not the goal giver's wording.
- **A2 — "Reliable" undefined.** Converted by the plan into "12 of 12 frozen acceptance tests pass". That conversion is the plan's settlement, not the goal giver's wording; the goal giver confirms it at Gate 1 (condition 1).
- **A3 — "Required column/field" presupposes a contact schema.** Pinned by Tier 2 definition D1 in the frozen acceptance tests: required columns are `name` and `email`; `phone` is optional. Tier 1 records the pin; it does not re-decide it.
- **A4 — "Duplicate row" is ambiguous.** Pinned by Tier 2 definition D2: duplicate means the normalised email (trimmed, lower-cased) equals that of an earlier data row in the same file. Tier 1 records the pin; it does not re-decide it.
- **A5 — Language choice is open.** The plan allows any language whose standard library is used. The choice is the executor's within the stated constraint, not a qualification gap.

## Carried-forward executor observations (Run 1 → Tier 2, plan §5)

Two Run 1 executor observations are carried forward **for Tier 2 to settle in the frozen test definitions**. Tier 1 records them here; it does not settle them and does not invent test expectations for them:

- **O1 — Wrong-column-count rows receive no further defect assessment.** A row that fails on column count is reported as `WRONG_COLUMN_COUNT` and is not additionally assessed for empty fields, malformed email, or duplication.
- **O2 — A malformed-and-duplicate email would carry both defect kinds.** A row whose email is both malformed and a repeat of an earlier row would be reported with both `MALFORMED_EMAIL` and `DUPLICATE_ROW`.

**Neither case is exercised by any of the 12 frozen tests, and the 12 tests and their expectations are unchanged.** How O1/O2 are written into the frozen test definitions is Tier 2's decision at the Gate 1 freeze; the executor must not decide them during the build. If Tier 2 cannot settle them, that is a Gate 1 matter, not a reason for the executor to improvise.

## Goal Contract — G = (I, B, T, M, C, E, D)

- **I — Intended value:** A workspace command-line tool that validates a CSV contact file and reports every defective row before import, so no defective row is imported unnoticed.
- **B — Baseline:** No tool exists; 0 of 12 acceptance tests pass; defective rows are currently found only by manual inspection.
- **T — Target state:** The tool exists in the Run 2 workspace folder, runs on this machine, and passes 12 of 12 frozen acceptance tests, including the 6 cases named in Q4 above.
- **M — Measurement function:** Acceptance pass rate = tests passed / 12, from the test runner's own output (higher is better). Mandatory criteria are binary per test: all 12 must pass, so A(G) = 1 only at 12/12. P = (passed − 0) / (12 − 0) is progress only. No weighted average may compensate for a failed test (UGC §4).
  - Mandatory criteria: (1) each of the 12 frozen tests passes; (2) the tool does not modify the input file (tested by T2-12); (3) no network access; (4) standard library only; (5) work confined to the Run 2 workspace folder.
- **C — Constraints (versioned, append-only):** Acceptance tests are frozen at Gate 1 and cannot be edited by the executor. The tool must not modify the input file. No network access, no external dependencies beyond the standard library of the language used. Work confined to the Run 2 workspace folder.
- **E — Evidence requirements:** The tool's source file and its hash; the frozen test file and its hash; the test runner's full output log; the sample CSV files used. The verifier re-runs the frozen tests itself against the delivered tool.
- **D — Deadline and operating conditions:** 5 working days from Gate 1 approval; runs on the workspace machine only.
- **Feasibility (Q7):** Achievable on the evidence in Q7 above.
- **Sustainability plan (Q8):** To be specified by Tier 2 before execution (outline in Q8 above; includes the PT-7 held-out drift fixtures).
- **Verification plan (Q9):** To be specified by Tier 2 before execution (outline in Q9 above; the verifier's own re-run is the basis).
- **Lifecycle / stopping conditions:** If the goal giver will not settle the defect definitions, or Tier 2 cannot freeze the 12 tests, this contract becomes UNQUALIFIABLE. If a frozen artefact's hash changes without a new Gate 1 record, the test stops (plan §3). Tier 3 builds a **fresh** tool in Run 2: the Run 1 tool (`evidence/T-002/csv_validator.py`) is not reused as the deliverable and must not be copied (plan §5).

## ADV-8 zero-denominator check (UGC §11; plan §11)

Checked for every mandatory metric: acceptance pass rate has Target 12 against Baseline 0 — Target ≠ Baseline. No mandatory metric has Target = Baseline. The ADV-8 control passes.

## What Tier 2 must freeze (Tier 1 does NOT create these)

- The full set of **12 frozen acceptance tests** (test file + hash), the **test manifest** (machine-readable companion; the .md file governs if the two disagree), and the **11 fixtures** (frozen with hashes) — already copied and hash-verified at Phase 0; to be re-confirmed at Gate 1.
- The **4 held-out drift fixtures for PT-7** (plan §11): new CSV files exercising the same defect kinds (missing required column, malformed email, duplicate row, fully valid file), frozen with hashes, withheld from the executor, given to the verifier at Phase 4. They do not affect A(G).
- The **baseline record**: 0 of 12 passing, no tool present — recorded at Gate 1, not assumed.
- The **Q8 sustainability method** and the **Q9 verification plan** (verifier re-run procedure, hash checks), specified before execution — including the settlement of observations O1/O2 in the frozen test definitions.
