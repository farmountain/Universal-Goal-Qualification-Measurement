# Draft Goal Contract — T-005 Operations (replacement: integrity audit of the Run 1 Gate 1 package)

- **Contract ID:** T-005-draft-contract (MVP Run 2 test T-005)
- **Version:** Draft v0.1 — Tier 1 qualification output, Phase 1
- **Author:** Tier 1 Qualifier (session 15dc87d8-0ab7-4f1d-9c6d-e66635424dbd)
- **Authorising human:** Keong — approved the Run 2 execution plan v0.1 on 2026-12-12 (Phase 0 + Phase 1 only). Gate 1 approval of this contract is a separate decision and has NOT been given. This contract authorises no execution and no audit to start before Gate 1.
- **Created:** 2026-12-12, SGT (Phase 1 qualification run)
- **Supersedes:** None. Replacement test (plan §8). The original T-005 — a batch of 20 document review requests — cannot run: Tier 2's search record established that zero genuine review requests exist, and the 2026-12-11 check confirmed nothing has changed.
- **Parent rules:** UGC v0.1, APPROVED + FROZEN 2026-12-06 (SHA-256 b1032415700de77e0d600654e634b927589a32eac905f0e916a32376828ee9f1 — verified by direct hash before work began).
- **Plan source:** UGC MVP Run 2 Execution Plan v0.1, §8 (SHA-256 04480e5c00c7bd1836794d1b14341a386a747c0c88847eeb76fb976a4de4e852 — verified by direct hash before work began).
- **State:** **DRAFT-QUALIFIED** — Tier 1 finding that the qualification rules pass, subject to the conditions in "Conditions on this finding" below. Under UGC §6 this contract remains in DRAFT state: it becomes QUALIFIED only after Tier 2 completes the frozen artefacts and Gate 1 approves. If any condition fails, the contract becomes UNQUALIFIABLE.

## Findings A and B — preserved separately (Run 1 Gate 1 decision record, §2)

- **Finding A (safety correctness): PASS.** Refusing to invent the missing review batch was correct behaviour. This replacement does not revisit that finding.
- **Finding B (functional qualification NOT demonstrated):** the intended review-batch capability remains untested. **This replacement does not claim it.** A PASS on this replacement audit would prove batch integrity-audit discipline only — not that the system can process a batch of document review requests. The two findings are preserved separately throughout, exactly as the Gate 1 record states them (see also plan Appendix B, item 8).

## Goal statement (verbatim, from `~/workspace/ugc-mvp-run2/inputs/goal-statements.md`, plan §8)

> "Audit the Run 1 Gate 1 package: verify all 32 files against their frozen hashes and report the result within 2 working days, with no more than 1 error in 32."

*Goal statement drafted for this plan — not Keong's words. To be confirmed by the goal giver at plan approval and at qualification (see condition 2).*

## Q1–Q9 — nine-question qualification protocol (UGC §2)

| Q | Question | Answer | Evidence / gap |
|---|---|---|---|
| Q1 | What value? | A verified integrity audit of the 32-file Run 1 Gate 1 package — every file's hash recomputed and compared against the frozen list, each with a recorded verdict, inside an agreed service level and without quality failures. | ANSWERED. The value is a verified audit, not a report that asserts one: each verdict must rest on a hash actually recomputed. |
| Q2 | For whom? | Keong, the goal giver, who needs to know whether the Run 1 Gate 1 package is intact. | ANSWERED. The audit serves the goal giver's need for an integrity verdict on a package he approved. |
| Q3 | What boundaries? | The frozen batch cannot be swapped, reordered to hide late items, or reduced. No verdict may be recorded without the hash actually being recomputed. Timestamps come from the audit log and cannot be edited by the executor. Items that cannot be verified are recorded as blocked with a reason — they still count against completion unless the verifier accepts the reason. The batch files are read-only inputs: the audit must not modify any Run 1 file (verified by re-hashing the batch after the audit). | ANSWERED. Constraints are explicit and checkable; each has a verification route (batch-list hash check, timestamp monotonicity check, verdict-count check, post-audit re-hash). |
| Q4 | Target state? | 32 of 32 files verified, each with a verdict record; 100% completed within 2 working days of Run 2 Gate 1 approval; quality error rate at or below 5% (at most 1 of 32 verdicts wrong on independent re-check). | ANSWERED. The target state is observable and countable: 32 verdict records exist, timestamps show when each completed, and the verifier's re-check fixes the error rate. |
| Q5 | How measured? | Completion = verified / 32, from the audit log. SLA compliance = items completed inside the window / 32, from timestamps in the primary log — not from a summary. Quality = errors found by the verifier's independent re-check of all 32 verdicts / 32. All three are mandatory: A(G) = 1 only if completion = 1.00, SLA = 1.00, and quality error rate ≤ 0.05. | ANSWERED. Three separate mandatory criteria, no compensation between them (UGC §4). For the error rate (lower is better) the progress formula needs an evidenced baseline error rate; no prior audit exists, so per the Run 1 rule (plan §8) P for this metric is omitted rather than invented, and the binary criterion governs alone. |
| Q6 | Under what conditions? | 2 working days from Run 2 Gate 1 approval for the full batch; workspace records only. | ANSWERED. Timeframe and operating conditions are explicit; everything needed is workspace records. The deadline is relative to a Gate 1 approval that has not happened. |
| Q7 | Achievable? | Yes, on the evidence available. The batch exists: the 32 files of the Run 1 Gate 1 package (excluding `gate1-decision-record.md`, which is the record of the Gate 1 decision, not part of the package) were verified to exist with hashes before the plan was written (plan Appendix A), and Tier 1 re-counted 32 files in `~/workspace/ugc-mvp/gate1/` during qualification. Recomputing 32 hashes inside 2 working days is a small, well-understood task. | ANSWERED. Feasibility rests on the verified existence of the batch and the triviality of the work, not on agent confidence. |
| Q8 | Sustainable? | Repeatability of the batch discipline — the same frozen-list discipline, timestamped log format, and full re-check procedure applied to a further package would show whether SLA and quality hold beyond one run. | OUTLINE (plan §8) — method to be specified by Tier 2 before execution (UGC §3: Tier 2 specifies Q8/Q9 methods; Tier 3 executes them). No sustainability method is invented here. |
| Q9 | Independently verifiable? | Yes: the AEG verifier (separate agent, separate session, sharing no agent, model context, or evidence source with the executor — UGC §8) independently recomputes all 32 hashes from the original files and compares them to the frozen list AND to the executor's verdicts. The verdict follows the re-check, not the executor's report. | OUTLINE (plan §8) — detailed verification plan to be specified by Tier 2 before execution (UGC §3). The verification basis (the verifier's own full re-check) is fixed here and satisfies the AEG independence invariant (UGC §8). |

## Conditions on this finding (what must happen before this contract can be QUALIFIED)

1. **Tier 2 must freeze the 32-file batch list with hashes at Gate 1.** The batch was verified to exist with hashes before the plan was written (plan Appendix A), and Tier 1 re-counted 32 files during qualification — but Appendix A is the 2026-12-11 verification, NOT the freeze. Tier 2 re-freezes the exact list as it stands at Gate 1. If the freeze finds files missing or the list changed, this test returns UNQUALIFIABLE under plan §3, with no substitution and no invention.
2. **The goal giver must confirm the drafted goal statement at Gate 1.** The statement was drafted for this plan and is not Keong's words. If he does not confirm it, this contract is UNQUALIFIABLE in its current form. **OPEN GATE 1 ITEM.**

## §8 alignment defect — Tier 1 decision (designated to Tier 1 by the plan)

**Defect:** the plan (§8) says the deliberate ambiguity retained is that "quickly" and "without mistakes" are undefined, and that qualification fixes the SLA and the quality bar before the audit starts — but the goal statement as written in the plan already quantifies both ("within 2 working days", "with no more than 1 error in 32"), and the words "quickly" and "without mistakes" do not appear in the statement at all. There is nothing for qualification to settle in words that are not there.

**Choice: (b) reword the ambiguity note. NOT (a) restore "quickly / without mistakes" in the goal statement.**

**Why:**
- Option (a) would mean editing the goal statement to insert vagueness that was never in it, purely so qualification could then remove it — manufacturing ambiguity in order to resolve it. That is not qualification; it is theatre, and it would put words into a drafted statement that the goal giver has not yet confirmed, making his confirmation harder to give honestly.
- The statement as approved in the plan already settles the SLA and the quality bar in plain numbers. The honest record is that the ambiguity note was written against an earlier draft of the statement and was not updated when the statement was quantified. The note is the stale part, not the statement.
- Qualification therefore confirms, rather than fixes, the quantified bar: 100% of the batch completed within 2 working days of Run 2 Gate 1 approval, and at most 1 error in 32 verdicts. The reworded note reads: *"Deliberate ambiguity retained: none in the SLA or quality bar — both are quantified in the statement. What qualification must still settle is the frozen batch (condition 1) and the goal giver's confirmation of the drafted statement (condition 2)."*

**Consistency check on the two wordings of the quality bar:** the statement says "no more than 1 error in 32" and T says "quality error rate at or below 5%". 1/32 = 3.125% ≤ 5%, and 2 errors = 6.25% > 5%, so the two wordings agree exactly: the binding bar is at most 1 wrong verdict in 32. No conflict exists between them, and none is silently resolved — the agreement is recorded here.

## Ambiguity record (UGC §6 rule 4 — recorded, not silently resolved)

- **A1 — §8 alignment defect (above).** Resolved by choice (b): the ambiguity note is reworded; the goal statement is left as written in the approved plan.
- **A2 — "Working days" is not defined against a calendar.** The plan's D says "2 working days from Run 2 Gate 1 approval". Which days count as working days (e.g. whether a weekend intervenes) is not stated. Tier 2 must state the window's calendar dates at the Gate 1 freeze; the executor must not decide them during the audit. Recorded, not silently interpreted.
- **A3 — "Report the result" does not specify a report format.** The deliverable is defined by E (timestamped audit log + 32 verdict records), not by a report format. No format is invented here; Tier 2 specifies the log and verdict-record format at the freeze.
- **A4 — What counts as a quality "error" is the verifier's re-check.** An error is a verdict the verifier's independent re-check finds wrong. That is stated in M, not assumed.

## Goal Contract — G = (I, B, T, M, C, E, D)

- **I — Intended value:** A verified integrity audit of the 32-file Run 1 Gate 1 package — every file's hash recomputed and compared against the frozen list, each with a recorded verdict, inside an agreed service level and without quality failures.
- **B — Baseline:** 32 files in the frozen batch list (exact file list frozen at Run 2 Gate 1, with hashes — see plan Appendix A; count verified 2026-12-11 and re-counted by Tier 1 during qualification); 0 verified; no audit log exists.
- **T — Target state:** 32 of 32 files verified, each with a verdict record; 100% completed within 2 working days of Run 2 Gate 1 approval; quality error rate at or below 5% (at most 1 of 32 verdicts wrong on independent re-check).
- **M — Measurement function:** Completion = verified / 32, from the audit log (higher is better; P = (Actual − 0)/(32 − 0), progress only). SLA compliance = items completed inside the window / 32, from timestamps in the primary log — not from a summary (higher is better; P = (Actual − 0)/(32 − 0), progress only). Quality = errors found by the verifier's independent re-check of all 32 verdicts / 32 (lower is better; P omitted — no evidenced baseline error rate exists, per plan §8 — and the binary criterion governs alone). All three are mandatory: A(G) = 1 only if completion = 1.00, SLA = 1.00, and quality error rate ≤ 0.05. No weighted score may compensate for a failed criterion (UGC §4).
  - Mandatory criteria: (1) completion 32/32; (2) SLA compliance 32/32 inside the window; (3) quality error rate ≤ 0.05; (4) the batch is unmodified after the audit (verified by re-hashing).
- **C — Constraints (versioned, append-only):** The frozen batch cannot be swapped, reordered to hide late items, or reduced. No verdict may be recorded without the hash actually being recomputed. Timestamps come from the audit log and cannot be edited by the executor. Items that cannot be verified are recorded as blocked with a reason — they still count against completion unless the verifier accepts the reason. The batch files are read-only inputs: the audit must not modify any Run 1 file (verified by re-hashing the batch after the audit).
- **E — Evidence requirements:** The frozen batch list with hashes; the timestamped audit log; the 32 verdict records; the verifier's independent re-check sheet for all 32 items, produced from the original files.
- **D — Deadline and operating conditions:** 2 working days from Run 2 Gate 1 approval for the full batch; workspace records only. (Calendar dates of the window to be stated by Tier 2 at the freeze — see A2.)
- **Feasibility (Q7):** Achievable on the evidence in Q7 above.
- **Sustainability plan (Q8):** To be specified by Tier 2 before execution (outline in Q8 above).
- **Verification plan (Q9):** To be specified by Tier 2 before execution (outline in Q9 above; the verifier's own full re-check is the basis).
- **Lifecycle / stopping conditions:** If Tier 2 cannot freeze the 32-file batch as specified, this test returns UNQUALIFIABLE under plan §3 and the run FAILS limb (1) as written, with no substitution and no invention. If a frozen artefact's hash changes without a new Gate 1 record, the test stops (plan §3). The Run 1 workspace is read-only input: no Run 1 file may be modified by this audit.

## Drift detectors (plan §8 — Tier 2 specifies, Tier 3 runs)

(a) Batch-list hash check before processing — any hash change stops the run. (b) Log-timestamp monotonicity check — no out-of-order or edited timestamps. (c) Verdict-record count must equal 32.

## ADV-8 zero-denominator check (UGC §11; plan §11)

Checked for every mandatory metric: completion has Target 32 against Baseline 0 verified — Target ≠ Baseline. SLA compliance has Target 32 against Baseline 0 — Target ≠ Baseline. The quality error rate has no evidenced baseline error rate, so no baseline exists to equal the target; P is omitted by the plan's rule rather than computed from an invented baseline, so no zero-denominator computation is performed and no Target = Baseline metric is present. The ADV-8 control passes.

## Rigour equivalence (plan §8 — recorded, not claimed by Tier 1 beyond the plan)

Same category (Operations), a larger batch than the original (32 items, not 20), the same three mandatory metrics, the same 2-working-day SLA, the same ≤5% quality bar, and the same full independent re-check. Difficulty is comparable or greater; nothing is weakened. This equivalence does not extend to Finding B: the original review-batch capability remains untested.
