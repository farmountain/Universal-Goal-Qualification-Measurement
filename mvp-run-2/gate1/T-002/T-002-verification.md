# Gate 1 verification — T-002 Software

- **Verifier:** AEG Independent Verifier, session 26544313-af26-40c8-a18e-eef32db7b93b (fresh session; no prior role in this programme).
- **Date:** 2026-12-12, SGT. **Scope:** Gate 1 readiness check only. No execution performed or authorised by this file.
- **Independence (UGC v0.1 §8):** re-derived from primary records — UGC v0.1 PDF (SHA-256 b1032415700de77e0d600654e634b927589a32eac905f0e916a32376828ee9f1, recomputed by me, MATCH), Run 2 plan PDF incl. Appendix A (SHA-256 04480e5c00c7bd1836794d1b14341a386a747c0c88847eeb76fb976a4de4e852, recomputed by me, MATCH), goal statements, draft contract, Tier 2 spec, frozen artefacts (hashes recomputed by me), workspace state. Tier 1/Tier 2 summaries were not relied on.
- **Verdict: READY FOR GATE 1 (DRAFT-QUALIFIED, subject to open item 1)**


## Findings
1. **Nine questions:** Q1–Q7 answered with evidence; Q8/Q9 outlines in Tier 1, fully specified by Tier 2 before execution (below). Ambiguity A1–A5 recorded; "bad rows"/"reliable" settlement attributed to plan/Tier 2, not silently adopted as the goal giver's wording.
2. **G complete; measurement from primary records:** pass rate from the test runner's own output, binary per test, A(G)=1 only at 12/12; mandatory criteria (1)–(5) each have a verification method (T2-12 input-hash identity; source inspection for network/stdlib; workspace listing for confinement).
3. **ADV-8:** Target 12 vs Baseline 0. Passes.
4. **Q8/Q9 + drift:** specified pre-execution — re-run repeatability; verifier hash-checks first, independently re-runs, checks constraints from primary records, then PT-7 held-out check. Drift detectors: held-out set, frozen-artefact hash check, input-mutation, report-vs-runner discrepancy, scope/fresh-build check.
5. **Freeze re-derived by me:** all 13 files in `inputs/T-002/` (acceptance tests `da82844b…62f1c1`, manifest `64871776…39337`, fixtures f01–f11) recomputed and matched against plan Appendix A (f05/f10 via joining the printed wrapped fragments) and byte-identical to Run 1 `gate1/T-002/` originals. I read the acceptance file: 12 tests T2-01–T2-12, definitions D1–D6, invocation/report contract; manifest agrees (12 tests, same fixture hashes). O1/O2 settled in the Tier 2 spec without altering the 12 tests; neither case is exercised by a frozen test — consistent with the fixture set I inspected via the test table.
6. **Held-out PT-7 fixtures:** h01–h04 exist under `verification/held-out-fixtures/`; hashes recomputed by me match the Tier 2 spec exactly (h01 `8bf4bee6…56913`, h02 `527994e2…20786`, h03 `96d548c9…44722e`, h04 `05826110…bc13`; withheld manifest `b6a0d6df…6502`). I did not read their contents or the manifest. Executor is not assigned, so nothing has been disclosed to an executor; the spec records hashes without mapping defect kinds to files.
7. **No execution:** `evidence/` empty; no tool, code file, or runner log exists in the Run 2 workspace. Baseline 0/12, no tool — confirmed by listing.
8. **Open Gate 1 item (stated as open, not settled by an agent):** (1) goal giver settles/confirms defect definitions D1–D6 + O1/O2 — if not settled, UNQUALIFIABLE. (2) Gate 1 approval; frozen artefacts set read-only then.
9. **Minor non-material observation:** the frozen acceptance file's footer cites the Run 1 fixture path (`~/workspace/ugc-mvp/contracts/t002-fixtures/`). It is a frozen artefact and must not be edited; the manifest's relative paths are correct and govern operationally. No effect on measurement.
