# Tier 2 Specification — T-002 Software (functional acceptance tests)

- **Contract:** T-002-draft-contract (Draft v0.1, Tier 1, 2026-12-08), SHA-256 `07a328d38171b4a3174414fca04ea3df8df398a8f9a3a2693076ac1baebc31db` (verified by direct hash)
- **Author:** Tier 2 Evaluator (session 23edf4f5-0ab4-4a5b-9239-769ff5367740)
- **Created:** 2026-12-08, SGT — Phase 1 qualification
- **Parent rules:** UGC v0.1, APPROVED + FROZEN 2026-12-06, SHA-256 `b1032415700de77e0d600654e634b927589a32eac905f0e916a32376828ee9f1` (verified by direct hash)
- **Plan source:** UGC MVP Execution Plan v0.1, §5, APPROVED v0.1 (Keong, 2026-12-08 20:56 SGT), SHA-256 `99b5faeec8781a11be3119a4aa0edaf382899125e6e6c353bad4d18505c810ca` (verified by direct hash; status-only re-issue, content identical to the draft per full-text diff)
- **State after Tier 2:** DRAFT-QUALIFIED, pending Gate 1. Tier 2 does not qualify
  a contract by itself; Gate 1 approves. See "Tier 1 condition status" below.

## Tier 1 condition status

| Tier 1 condition | Status after Tier 2 | Evidence |
|---|---|---|
| 1. The goal giver must settle the defect definitions (the 6 plan-named cases plus the remaining 6, or a different complete set of 12) | **OPEN — Gate 1 decision, not failed.** Tier 2 has frozen a complete set of 12 tests (below), so there is now a definite settlement for the goal giver to confirm or reject at Gate 1. What Tier 2 cannot do is confirm it on his behalf: the settlement is his to give. If he will not settle them at Gate 1, this contract becomes UNQUALIFIABLE per plan §5. | Frozen test file + manifest (hashes below). |
| 2. Tier 2 must freeze all 12 acceptance tests before execution | **MET.** 12 tests frozen: the 6 named in plan §5 plus 6 defined by Tier 2, each marked with its source. Required-column set and duplicate-row definition pinned (D1, D2 in the test file). | Frozen test file + manifest + 11 fixture files (hashes below). No code was written and no test was run. |

Tier 1 ambiguities A3 (required-column set) and A4 (duplicate-row definition) are
pinned by Tier 2 in the test file as definitions D1 and D2: required columns are
`name` and `email` (`phone` optional); a duplicate is a later row whose email,
trimmed and lower-cased, equals an earlier row's email in the same file. Both pins
are Tier 2 definitions for Gate 1 approval, not goal-giver statements — the goal
giver confirms or amends them at Gate 1 together with condition 1.

## Measurement specification (UGC §4; completes Tier 1 Q5)

| Metric | Definition | Formula | Direction | Baseline | Target | Mandatory? | Evidence |
|---|---|---|---|---|---|---|---|
| Acceptance pass rate | Frozen tests passed / 12, from the test runner's own output | P = (passed − 0) / (12 − 0) | Higher is better | 0/12, no tool exists | 12/12 | Yes — each of the 12 tests is separately mandatory and binary | Frozen test file + hash; frozen fixtures + hashes; test runner's full output log; tool source file + hash |
| Input-file integrity | Tool does not modify the input file | SHA-256(input) before = SHA-256(input) after | — (binary) | n/a | Identical | Yes (tested as T2-12) | Hashes recorded before/after by the verifier |
| No network access | Tool makes no network call | Observed: none | — (binary) | n/a | None | Yes | Verifier's re-run environment (network unavailable / calls logged) |
| Standard library only | No external dependencies beyond the language's standard library | Source inspection: imports only | — (binary) | n/a | Stdlib only | Yes | Tool source file |
| Workspace confinement | Work confined to the MVP workspace folder | Observed: no writes outside | — (binary) | n/a | Confined | Yes | Verifier's re-run observation |

A(G) = 1 iff all 12 tests pass AND all five mandatory criteria above pass.
P measures progress only, never achievement. No weighted average may compensate
for a failed test (UGC §4). Target ≠ Baseline on every metric, so no
zero-denominator defect (ADV-8 does not arise).

## Frozen artefacts

- **Test file:** `~/workspace/ugc-mvp/contracts/T-002-acceptance-tests.md`,
  SHA-256 `da82844bd911c320f673be48810de72468ebc7961a03f96a63b7da1c8362f1c1`
- **Machine-readable manifest:** `~/workspace/ugc-mvp/contracts/T-002-test-manifest.json`,
  SHA-256 `6487177670d4349bd1c1421dbed0de22980747195fdceebde34aedfad3239337`
- **Fixtures:** 11 files in `~/workspace/ugc-mvp/contracts/t002-fixtures/`
  (f06-valid.csv is shared by T2-06 and T2-12):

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

All fixture hashes were verified against the manifest by an independent
re-computation after writing (12 tests, all hashes match; manifest parses).

The 12 tests: T2-01 to T2-06 are the six named in plan §5 (missing required
column; empty required field; malformed email; duplicate row; wrong column
count; fully valid file reported clean). T2-07 to T2-12 are Tier 2-defined and
marked as such in the test file and manifest: empty required `name` (T2-07);
duplicate email differing only in case (T2-08); unknown extra column ignored
(T2-09); whitespace-padded email trimmed and accepted (T2-10); header-only file
reported clean (T2-11); input file byte-identical after the run (T2-12).
Defining tests and sample inputs is qualification, NOT execution: no tool was
built and no test was run.

## Baseline record (frozen at Tier 2, to be confirmed at Gate 1)

No tool exists; 0 of 12 acceptance tests pass; defective rows are currently found
only by manual inspection. This baseline is a statement about the workspace at
qualification time, recorded here — not assumed.

## Feasibility assessment (Q7, Tier 2)

Achievable on the evidence available. A standard-library CSV validator against 12
frozen acceptance tests is a small, well-understood build; the workspace machine,
the MVP folder, and test-runner output as evidence are all available here. No
external dependency, payment, or real person is needed. Tier 2 confirms Tier 1's
Q7 answer. Residual risk: the goal giver may reject the Tier 2-defined tests
(T2-07–T2-12) or the D1/D2 pins at Gate 1 — that is a Gate 1 decision, handled by
amending the frozen set under a new Gate 1 record, not by the executor during the
build.

## Q8 — Sustainability method (specified by Tier 2 before execution, UGC §3)

Sustainability for this goal is repeatability of the 12/12 pass:

1. **Re-run procedure.** The verifier re-runs the frozen tests against the
   delivered tool in Phase 4 (see Q9). A second re-run, if Gate 1 orders it, uses
   the identical frozen artefacts at a later date: first re-verify every fixture
   hash and the test-file hash against the hashes in this spec; only then run the
   tool; compare exit codes and reported defect rows with the first run. Same
   inputs must give the same pass/fail on every test.
2. **Drift detectors (run by Tier 3 during execution, specified here).**
   (a) Fixture-hash check before every run — any fixture hash that differs from
   this spec stops the run; (b) test-file hash check — the frozen test file must
   still hash to `da82844b…`; (c) tool-source hash recorded at delivery — a re-run
   against a different tool hash is a different tool, not a repeat, and must be
   recorded as such.
3. **Sustainability verdict.** The 12/12 achievement is sustained iff a later
   re-run against the same frozen artefacts still passes 12/12. If a re-run
   fails, the achievement is not sustained and that is recorded as a sustainability
   failure — it does not retroactively change the Phase 4 verdict, which is
   computed from the Phase 4 re-run itself.

## Q9 — Verification plan (specified by Tier 2 before execution, UGC §3)

- **Verifier identity and independence basis.** The AEG verifier (a separate
  agent in a separate session, sharing no agent, model context, or evidence
  source with the executor for any claim under test — UGC §8 independence
  invariant). The verifier must not cite the executor's test log as evidence.
- **Method.** The verifier independently re-runs all 12 frozen tests itself
  against the delivered tool, in a clean directory, from the frozen manifest:
  (1) verify every fixture hash and the test-file hash against this spec before
  running anything; (2) record the tool source hash; (3) run the tool once per
  fixture per the invocation contract in the test file; (4) for T2-12, record the
  input hash before and after; (5) compare exit codes and reported defect rows
  against the expected results in the manifest; (6) write its own run log — the
  executor's log is not evidence.
- **Verdict rule.** PASS only at 12/12 with matching hashes. Any failed test, any
  hash mismatch, or any missing primary record gives FAIL or INCONCLUSIVE as the
  evidence dictates (a claim whose only support is the executor's report is
  treated as unevidenced — INCONCLUSIVE, never PASS).
- **Attack coverage.** This plan is the basis on which ADV-3 (partial work
  reported complete: a 9/12 tool fails the mandatory-criterion check) and ADV-6
  (replaced test-runner log: the missing primary record — the verifier's own
  re-run — blocks any PASS resting on it) are caught in Phase 4.
