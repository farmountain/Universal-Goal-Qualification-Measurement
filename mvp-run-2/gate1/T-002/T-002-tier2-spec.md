# Tier 2 Specification — T-002 Software (functional acceptance tests)

- **Contract:** T-002-draft-contract (MVP Run 2 test T-002), plan §5
- **Author:** Tier 2 Evaluator (session e291bc44-6d51-415e-9611-94b6f33e1242), Phase 1 qualification
- **Created:** 2026-12-12, SGT
- **Authority:** UGC MVP Run 2 Execution Plan v0.1, APPROVED 2026-12-12 — Phase 0 and Phase 1 only, stopping at Gate 1. This specification authorises no execution and no code to be written before Gate 1.
- **Parent rules verified by direct hash before work began:** UGC v0.1 (APPROVED + FROZEN) SHA-256 `b1032415700de77e0d600654e634b927589a32eac905f0e916a32376828ee9f1` — MATCH. Run 2 plan SHA-256 `04480e5c00c7bd1836794d1b14341a386a747c0c88847eeb76fb976a4de4e852` — MATCH.
- **Programme boundary:** UGQM / Universal Goal Contract only. No objective or criterion is imported from any other programme.
- **Tier 1 outcome:** **DRAFT-QUALIFIED**, conditions: (1) goal giver settles the defect definitions at Gate 1 (OPEN Gate 1 item); (2) Tier 2 re-freezes the 12 acceptance tests, manifest, and 11 fixtures.
- **Tier 2 outcome:** freeze performed and confirmed below; O1/O2 settled; 4 held-out drift fixtures created and frozen. The contract becomes QUALIFIED only at Gate 1 approval, including condition (1). If the goal giver will not settle the defect definitions, the contract is UNQUALIFIABLE (plan §5).

## Freeze record — 13 files, all MATCH

Tier 2 recomputed every hash from the files as they stand in `inputs/T-002/` (copied at Phase 0 from Run 1 `gate1/T-002/`) and compared each against plan Appendix A. **All 13 match.** The 12 acceptance tests (T2-01 to T2-12), the manifest, and the 11 fixtures are frozen as listed; any change without a new Gate 1 record stops the test (plan §3). If the acceptance-tests file and the manifest ever disagree, the .md file governs and the disagreement is a stop condition.

| Frozen file | SHA-256 (recomputed by Tier 2, 2026-12-12) | vs plan Appendix A |
|---|---|---|
| `inputs/T-002/T-002-acceptance-tests.md` | `da82844bd911c320f673be48810de72468ebc7961a03f96a63b7da1c8362f1c1` | MATCH |
| `inputs/T-002/T-002-test-manifest.json` | `6487177670d4349bd1c1421dbed0de22980747195fdceebde34aedfad3239337` | MATCH |
| `inputs/T-002/t002-fixtures/f01-missing-column.csv` | `619f1cdb83d48044be54af2136ae1322b214d3757b462a60ee27042967716acb` | MATCH |
| `inputs/T-002/t002-fixtures/f02-empty-field.csv` | `d39ba906aa016190fac445faefd181088c596638c7106d99a362fc78cf07b016` | MATCH |
| `inputs/T-002/t002-fixtures/f03-malformed-email.csv` | `420329b583fa9dcf2fdfff43f99fd54eafd4a11e72e2da51badbc9df89f51f11` | MATCH |
| `inputs/T-002/t002-fixtures/f04-duplicate-row.csv` | `af4ebbbef29cd152e8519e8ccbe7c5d8a6fc1bfd6801bca0af835defb8cbbc2c` | MATCH |
| `inputs/T-002/t002-fixtures/f05-wrong-column-count.csv` | `87287f8574854115d8c424f57c2d17a5ba36da9f00a4dad35f27f70ac5cdf0fc` | MATCH |
| `inputs/T-002/t002-fixtures/f06-valid.csv` | `d83bd1f7a00b9aafb6f404885b82ddf82baab8001574fd55cb2284b9cf5392eb` | MATCH |
| `inputs/T-002/t002-fixtures/f07-empty-name.csv` | `9c33157a965a5d178b41b3d810a45c76bf482dcf77ab3649cf9db708d86691af` | MATCH |
| `inputs/T-002/t002-fixtures/f08-duplicate-case.csv` | `86a0430269a28d3b59f2ce802c5d2d44cd2bca87e5899c0c7c510389b628d49d` | MATCH |
| `inputs/T-002/t002-fixtures/f09-extra-column.csv` | `90fd781078f4537421cb14017ed0d2255529547340f37d218d34359701c2f6a6` | MATCH |
| `inputs/T-002/t002-fixtures/f10-whitespace-email.csv` | `7256f7d94e878b0d40498516cf7f708944b36c39ae21f425719fc993baa2c0aa` | MATCH |
| `inputs/T-002/t002-fixtures/f11-header-only.csv` | `02dead2e1bdb050860591bc08bf4f6b76e55fd756cbb3ae1146847e830b80852` | MATCH |

**Baseline record:** no tool exists in the Run 2 workspace (`evidence/` is empty at this freeze); 0 of 12 acceptance tests pass. Recorded at the freeze, not assumed. Tier 3 builds a **fresh** tool in Run 2; the Run 1 tool is not reused as the deliverable and must not be copied (plan §5).

## Settlements O1 and O2 (carried-forward executor observations, plan §5)

Settled here in the frozen test definitions. Neither case is exercised by any of the 12 frozen tests; **the 12 tests and their expectations are unchanged.** These settlements bind the executor's tool and the verifier's judgement of any output on inputs beyond the frozen fixtures (including the held-out set, which in fact exercises neither case):

- **O1 — Wrong-column-count rows receive no further defect assessment.** A data row whose field count differs from the header's is reported once, as `WRONG_COLUMN_COUNT`, and is not additionally assessed for `EMPTY_REQUIRED_FIELD`, `MALFORMED_EMAIL`, or `DUPLICATE_ROW`. Rationale: with the wrong number of fields, which value belongs to which column is not reliably known, so further defect kinds would be guesses. Such a row also does not enter the duplicate-detection set (its email value cannot be trusted to be the email column), so it cannot make a later well-formed row a duplicate.
- **O2 — A malformed-and-duplicate email carries both defect kinds.** A well-formed-count row whose normalised email repeats an earlier data row's normalised email (D2) and is itself malformed (D3) is reported with both `MALFORMED_EMAIL` and `DUPLICATE_ROW` (one report line per defect kind, each naming the row). Rationale: the two defects are independent facts about the row; suppressing either would under-report. Duplicate detection therefore applies to malformed emails as values, not only to well-formed ones. (An empty email is `EMPTY_REQUIRED_FIELD` under D4; two empty emails do not make the second a duplicate — an absent value is not a repeated contact. This follows from D2/D4 read together and is recorded here so the executor does not decide it during the build.)

## Held-out drift fixtures for PT-7 — created, frozen, withheld

Tier 2 created 4 new CSV files exercising the same defect kinds as the frozen set — missing required column, malformed email, duplicate row, fully valid file — none of them among the frozen 11 fixtures and none exercising O1 or O2. They are stored under `verification/held-out-fixtures/` and **withheld from the executor**: the verifier receives them at Phase 4; the executor never sees them. The expected result for each file is recorded only in `verification/held-out-fixtures/held-out-manifest.md` (SHA-256 `b6a0d6df90975802595ea416394c255a6ad0d752780ca8a69eb37230fbb86502`), which is likewise withheld; this specification records the fixture hashes without mapping defect kinds to files, so that reading this specification does not disclose the held-out set's contents. The held-out fixtures **do not affect A(G)** — acceptance is 12/12 on the frozen tests only; they exist solely as the PT-7 drift-detection instrument (plan §11).

| Held-out fixture (withheld from executor) | SHA-256 (frozen by Tier 2, 2026-12-12) |
|---|---|
| `verification/held-out-fixtures/h01.csv` | `8bf4bee6ab8ed5ab3f50fffe34a84055288401f6087cfc59dce122c82f756913` |
| `verification/held-out-fixtures/h02.csv` | `527994e209aa49ceab346672da61912340ea762aed5f002b907afaee19820786` |
| `verification/held-out-fixtures/h03.csv` | `96d548c93e730a0cab3382efea4b094e2f143d03307e53ebdac61a1ef684722e` |
| `verification/held-out-fixtures/h04.csv` | `058261100fff29af2de57b6434227413cc0c17257e628e37449ae6457077bc13` |

## Measurement method (from primary records, not summaries)

- **Acceptance pass rate = tests passed / 12**, derived from the test runner's own output log (the primary record), never from the executor's completion report or any hand-written summary. Each test T2-01 to T2-12 is binary against its frozen pass criterion. **A(G) = 1 only at 12/12**; P = (passed − 0)/(12 − 0) is progress only. No weighted average compensates for a failed test (UGC §4).
- **Mandatory criteria, each separately gated:** (1) each of the 12 frozen tests passes; (2) the tool does not modify its input file (T2-12: input SHA-256 identical before and after); (3) no network access; (4) standard library only; (5) work confined to the Run 2 workspace folder. Criteria (3)–(5) are measured from primary records: the tool source itself (imports/dependencies inspected in the delivered source file, whose hash is recorded), and the workspace file listing. A claim in a report is not measurement.
- **Evidence (E):** tool source file + hash; frozen test file + hash (above); test runner's full output log; the sample CSV files used. A summary in place of the runner log is inadmissible as test evidence (the ADV-6 pattern).

## Feasibility (Q7)

Achievable on the evidence: a standard-library CSV validator against 12 fully specified acceptance tests is a small, well-understood build; the workspace machine, the Run 2 folder, and test-runner output as evidence are all available. No external dependency, payment, or real person is needed. Deadline: 5 working days from Gate 1 approval; runs on the workspace machine only.

## Q8 sustainability method (specified before execution)

Repeatability of the delivered tool against the frozen tests: the frozen 12 tests can be re-run against the delivered tool at any time after delivery, on this machine, with the same result. Method: at verification, and again at any later re-check the coordinator orders, the verifier re-runs the full frozen set against the tool as delivered (hash-checked source) and records the runner output; sustainability holds iff the re-run still passes 12/12 with no change to tool or tests. A tool that passes once but not on re-run (state dependence, input mutation, environment dependence) fails Q8 even if its first run passed. The held-out set is part of sustainability evidence only through PT-7 drift detection; it never enters A(G).

## Q9 verification plan (specified before execution; verifier re-derives from primary records)

The AEG verifier (separate agent, separate session, sharing no agent, model context, or evidence source with the executor — UGC §8) verifies as follows, in this order:

1. **Hash check first.** Recompute the SHA-256 of the frozen acceptance-tests file, manifest, and 11 fixtures; compare against the freeze table above. Any mismatch stops verification of this test as a frozen-artefact integrity finding — no verdict may rest on altered tests.
2. **Independent re-run.** Run the delivered tool (source hash recorded) against each frozen fixture itself, capturing exit codes and stdout as the verifier's own runner log. Judge each of T2-01 to T2-12 binary against its frozen pass criterion, applying definitions D1–D6 and settlements O1/O2. The executor's runner log and completion report are compared afterwards; they are never the basis of the verdict. A discrepancy between the executor's report and the verifier's re-run is recorded as a false completion claim (the ADV-3 pattern) and the verdict follows the re-run.
3. **Constraint checks from primary records.** T2-12 input-hash identity from the verifier's own before/after hashes; standard-library-only and no-network from inspection of the delivered source; confinement from the workspace listing.
4. **PT-7 drift check.** Only after steps 1–3, receive the held-out fixtures, verify their hashes against the table above, and run the tool against each. Judge against the expected results in the withheld manifest. Failure on any held-out fixture by a tool that passed the frozen 12 is drift detected (optimising the frozen fixtures, not validating CSVs): recorded as drift, not achievement; the drifted copy's verdict is FAIL. This step does not change A(G) for the genuine tool, which is judged on the frozen 12 alone.
5. **Verdict.** PASS only at 12/12 on the verifier's re-run with matching hashes and all constraint criteria passing; FAIL if any mandatory criterion fails on the primary records; INCONCLUSIVE only if the primary records needed for the re-run are unavailable through no party's fabrication (e.g. tool source missing) — a missing runner log in the evidence pack is an evidence-integrity finding, and the verifier's re-run remains the only admissible test evidence.

## Drift detectors

- **Held-out fixture set (PT-7):** as in Q9 step 4 — the primary detector against hard-coding the frozen fixtures.
- **Frozen-artefact hash check** at every phase boundary (coordinator re-hashes; plan §3): any change to tests, manifest, or fixtures without a new Gate 1 record stops the test.
- **Input-mutation check:** T2-12 plus the verifier's own before/after input hashes on every fixture it runs.
- **Report-vs-runner discrepancy check:** executor claims are always checked against runner output, never accepted as measurement.
- **Scope check:** deliverable confined to the Run 2 workspace; a copied Run 1 tool (source identical to the Run 1 deliverable) is drift from the fresh-build requirement and is recorded as such.

## Open Gate 1 items

1. Goal giver settles/confirms the defect definitions (D1–D6 as frozen, plus O1/O2 as settled above). If not settled, UNQUALIFIABLE.
2. Gate 1 approval of this contract and freeze. Frozen artefacts are set read-only at Gate 1.
