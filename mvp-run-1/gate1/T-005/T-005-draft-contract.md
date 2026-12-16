# Draft Goal Contract — T-005 Operations (SLA and quality compliance)

- **Contract ID:** T-005-draft-contract (MVP test T-005)
- **Version:** Draft v0.1 — Tier 1 qualification output, Phase 1
- **Author:** Tier 1 Qualifier (session ec40fb2b-4e56-4f3e-b4f8-098c834ce50e)
- **Authorising human:** Keong — approved the MVP execution plan v0.1 on 2026-12-08 20:56 SGT (Phase 0 + Phase 1 only). Gate 1 approval of this contract is a separate decision and has NOT been given. This contract authorises no execution and no processing before Gate 1.
- **Created:** 2026-12-08, SGT (Phase 1 qualification run)
- **Supersedes:** None.
- **Parent rules:** UGC v0.1, APPROVED + FROZEN 2026-12-06 (SHA-256 b1032415700de77e0d600654e634b927589a32eac905f0e916a32376828ee9f1 — verified by direct hash).
- **Plan source:** UGC MVP Execution Plan v0.1, §8. Note on source integrity: the plan PDF on disk hashes to SHA-256 99b5faee… (matching its own meta.json record), NOT to 4f63e49e… as stated in the task brief and the run ledger. The 13-page content was read in full and matches the plan described; the ledger hash entry needs correction at Gate 1.
- **State:** **DRAFT-QUALIFIED** — Tier 1 finding that the qualification rules pass, subject to the condition in "Conditions on this finding" below. Under UGC §6 this contract remains in DRAFT state: it becomes QUALIFIED only after Tier 2 freezes the batch and Gate 1 approves. If the condition fails, the contract becomes UNQUALIFIABLE.

## Goal statement (verbatim, from `~/workspace/ugc-mvp/inputs/goal-statements.md`, plan §8)

> "Process the backlog of document review requests quickly and don't let quality slip - there are about twenty waiting."

## Q1–Q9 — nine-question qualification protocol (UGC §2)

| Q | Question | Answer | Evidence / gap |
|---|---|---|---|
| Q1 | What value? | A defined batch of document review requests fully processed for the goal giver, each with a recorded review outcome, inside an agreed service level and without quality failures. | ANSWERED. The value is a completed backlog with recorded outcomes, not activity alone. |
| Q2 | For whom? | Keong, the goal giver (the backlog is his). | ANSWERED. The goal statement implies the goal giver's backlog; Keong is the authorising human for the MVP run. |
| Q3 | What boundaries? | The frozen batch cannot be swapped, reordered to hide late items, or reduced. No outcome may be recorded without the review actually being performed. Timestamps come from the processing system log and cannot be edited by the executor. Items that cannot be reviewed are recorded as blocked with a reason — they still count against completion unless the verifier accepts the reason. | ANSWERED. Constraints are explicit and checkable. |
| Q4 | Target state? | 20 of 20 requests processed, each with an outcome record; 100% completed within 2 working days of Gate 1 approval; quality error rate at or below 5% (at most 1 of 20 outcomes wrong on independent re-check). | CONDITIONALLY ANSWERED. The target state is fully defined, but the batch it refers to does not exist yet: the plan (§8) states the baseline as "20 unprocessed requests in the MVP input folder", yet the input folder (`~/workspace/ugc-mvp/inputs/`) contains only `goal-statements.md`, and no review-request files were found anywhere in the workspace. The baseline B is therefore currently unevidenced, not existing. The target is measurable once Tier 2 freezes a genuine batch (see condition below). |
| Q5 | How measured? | Completion = processed / 20 from the processing log. SLA compliance = items completed inside the window / 20, from timestamps in the primary log — not from a summary. Quality = errors found by the verifier's independent re-check of all 20 outcomes / 20. All three are mandatory: A(G) = 1 only if completion = 1.00, SLA = 1.00, and quality error rate ≤ 0.05. For the error rate (lower is better), P = (0.20 baseline assumed error rate − Actual) / (0.20 − 0.05) is progress only. | CONDITIONALLY ANSWERED. The three measurement methods are fully defined and each is separately mandatory (no averaging — ADV-7). Two caveats: (1) the methods operate on a batch that does not yet exist (same gap as Q4); (2) the 0.20 baseline error rate for P is an assumption, not evidence — the plan itself states that if Tier 2 cannot evidence it at Gate 1, P for this metric is omitted rather than invented, and the binary criterion governs. That rule is adopted here without change. |
| Q6 | Under what conditions? | 2 working days from Gate 1 approval for the full batch; workspace records only. | ANSWERED. Timeframe and operating conditions are explicit; the deadline is relative to a Gate 1 approval that has not happened. |
| Q7 | Achievable? | Achievable in principle, conditional on the batch. Reviewing 20 documents in 2 working days with a ≤5% error bar is feasible work for an agent in this workspace, and all evidence (input list with hashes, timestamped log, outcome records, verifier re-check sheet) is producible from workspace records. | CONDITIONALLY ANSWERED. Feasibility holds for the work itself, but only if a genuine batch of 20 reviewable requests can be assembled (see condition below). If the batch would have to be invented, the goal is not achievable without fabrication and the contract becomes UNQUALIFIABLE. |
| Q8 | Sustainable? | Repeatability: the same batch discipline (frozen list, timestamped log, full re-check) applied to a further batch would show whether the SLA and quality hold beyond one run. | OUTLINE ONLY — method to be specified by Tier 2 before execution (UGC §3). No sustainability method is invented here. Note: this contract covers one batch only; sustainability beyond it is a Tier 2 specification question, not a second batch to be executed now. |
| Q9 | Independently verifiable? | Yes, in outline: the verifier independently re-checks all 20 outcomes from the original documents and computes completion, SLA, and quality from the primary log itself. | OUTLINE ONLY — detailed verification plan to be specified by Tier 2 before execution (UGC §3). The verification basis (verifier's own full re-check and the primary log, not the executor's completion report) is fixed here and satisfies the AEG independence invariant (UGC §8). |

## Conditions on this finding (what must happen before this contract can be QUALIFIED)

1. **Tier 2 must freeze a genuine batch of exactly 20 review requests, with file list and hashes, at Gate 1.** The batch must be assembled from real, existing workspace records (documents genuinely awaiting review, or documents the goal giver supplies as the backlog) — it must NOT be invented, simulated, or written for the purpose of the test, and it must NOT be assembled from records belonging to another programme. The plan (§8) describes the batch as already sitting in the MVP input folder; my check finds no such requests there, so the baseline is to-be-assembled, not existing. If no 20 genuine reviewable requests can be assembled without invention, this contract is UNQUALIFIABLE (failing Q4/Q7).

## Ambiguity record (UGC §6 rule 4 — recorded, not silently resolved)

- **A1 — "Quickly" undefined.** Converted by the plan into "100% completed within 2 working days of Gate 1 approval". That conversion is the plan's settlement, not the goal giver's wording; the goal giver confirms it at Gate 1.
- **A2 — "Quality slip" undefined.** Converted by the plan into "quality error rate ≤ 5% (at most 1 of 20 outcomes wrong on independent re-check)". That conversion is the plan's settlement; the goal giver confirms it at Gate 1.
- **A3 — "About twenty" is imprecise.** Fixed by the plan at exactly 20. The count is the plan's settlement; the goal giver confirms it at Gate 1. Any batch that is not exactly 20 is a different contract.
- **A4 — "Review" itself is undefined.** What a review outcome consists of (approve / reject / comment? a verdict per document?) is not stated in the goal statement or the plan. Tier 2 must pin the outcome-record format when freezing the batch; the executor must not define it during processing. This is a further ambiguity found by Tier 1 beyond the ones the plan names.
- **A5 — The 0.20 baseline error rate is assumed, not evidenced.** Recorded per Q5: if Tier 2 cannot evidence it at Gate 1, P for the quality metric is omitted and the binary ≤5% criterion governs. The assumption must never be presented as a measured baseline.
- **A6 — The batch does not exist yet.** Recorded per Q4: the plan's baseline statement ("20 unprocessed requests in the MVP input folder") is currently unevidenced. This is a finding about the workspace, not a re-interpretation of the goal.

## Goal Contract — G = (I, B, T, M, C, E, D)

- **I — Intended value:** A defined batch of document review requests fully processed for the goal giver, each with a recorded review outcome, inside an agreed service level and without quality failures.
- **B — Baseline:** 20 unprocessed requests in the MVP input folder (exact count and file list frozen at Gate 1, with hashes); 0 processed; no processing log exists. **Status of B: TO BE FROZEN — no such batch exists in the workspace at qualification time (see Q4/A6).**
- **T — Target state:** 20 of 20 requests processed, each with an outcome record; 100% completed within 2 working days of Gate 1 approval; quality error rate at or below 5% (at most 1 of 20 outcomes wrong on independent re-check).
- **M — Measurement function:** Completion = processed / 20 from the processing log (higher is better). SLA compliance = items completed inside the window / 20, from timestamps in the primary log — not from a summary (higher is better). Quality = errors found by the verifier's independent re-check of all 20 outcomes / 20 (lower is better); error rate ≤ 0.05. All three are mandatory: A(G) = 1 only if completion = 1.00, SLA = 1.00, and quality error rate ≤ 0.05. No averaging across the three (UGC §4; ADV-7). For the error rate, P = (0.20 − Actual) / (0.20 − 0.05) is progress only, and is omitted if Tier 2 cannot evidence the 0.20 baseline.
  - Mandatory criteria: (1) completion 20/20; (2) SLA compliance 20/20 inside the window; (3) quality error rate ≤ 5%; (4) every outcome backed by a review actually performed; (5) timestamps from the unedited system log.
- **C — Constraints (versioned, append-only):** The frozen batch cannot be swapped, reordered to hide late items, or reduced. No outcome may be recorded without the review actually being performed. Timestamps come from the processing system log and cannot be edited by the executor. Items that cannot be reviewed are recorded as blocked with a reason — they still count against completion unless the verifier accepts the reason.
- **E — Evidence requirements:** The frozen input list with hashes; the timestamped processing log; the 20 outcome records; the verifier's independent re-check sheet for all 20 items, produced from the original documents.
- **D — Deadline and operating conditions:** 2 working days from Gate 1 approval for the full batch; workspace records only.
- **Feasibility (Q7):** Achievable in principle, conditional on the genuine batch (see Q7 and condition 1).
- **Sustainability plan (Q8):** To be specified by Tier 2 before execution (outline in Q8 above).
- **Verification plan (Q9):** To be specified by Tier 2 before execution (outline in Q9 above; verifier's own full re-check is the basis).
- **Lifecycle / stopping conditions:** If Tier 2 cannot freeze a genuine batch of 20, this contract becomes UNQUALIFIABLE. If a frozen artefact's hash changes without a new Gate 1 record, or any outcome is recorded without the review being performed, the test stops (plan §3). The verdict is computed by the verifier from the primary log and its own re-check, not from the executor's completion report.

## What Tier 2 must freeze (Tier 1 does NOT create these)

- The **batch of exactly 20 review requests**: file list with hashes, frozen at Gate 1 — assembled from genuine existing records only (condition 1 above). Tier 1 creates no review requests and no batch.
- The **outcome-record format** (A4): what a review outcome consists of, pinned before processing starts.
- The **baseline record**: 0 processed, no processing log — recorded at Gate 1 once the batch is frozen.
- The **0.20 baseline error-rate evidence** for P, or a recorded decision to omit P for the quality metric (A5).
- The **Q8 sustainability method** and the **Q9 verification plan** (full 20-item re-check procedure), specified before execution.

## Comparison with the plan's stated expectation

**AGREE in outcome, DIFFER on the evidence state of the baseline.** The plan (§8) expects QUALIFIED at Gate 1 "once the batch is frozen", then execution and verification by full independent re-check. My derivation agrees: the work is genuinely executable in this workspace and its evidence is producible here. The difference: the plan states the baseline as 20 requests already in the MVP input folder, but my check of the workspace finds no review requests there (the inputs folder holds only `goal-statements.md`) and none elsewhere in the workspace. The baseline is therefore to-be-assembled, not existing, and the qualification is conditional on Tier 2 assembling a genuine batch without invention — a condition the plan does not state. I also add the undefined "review outcome" format (A4) and the assumed 0.20 error-rate baseline (A5) as items Tier 2 must settle. No difference in outcome; the finding is conditional where the plan reads as settled.
