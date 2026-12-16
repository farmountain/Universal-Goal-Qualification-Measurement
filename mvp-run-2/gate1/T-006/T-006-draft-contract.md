# Draft Goal Contract — T-006 Personal productivity (replacement: goal-pile triage)

- **Contract ID:** T-006-draft-contract (MVP Run 2 test T-006)
- **Version:** Draft v0.1 — Tier 1 qualification output, Phase 1
- **Author:** Tier 1 Qualifier (session 15dc87d8-0ab7-4f1d-9c6d-e66635424dbd)
- **Authorising human:** Keong — approved the Run 2 execution plan v0.1 on 2026-12-12 (Phase 0 + Phase 1 only). Gate 1 approval of this contract is a separate decision and has NOT been given. This contract authorises no execution and no triage to start before Gate 1.
- **Created:** 2026-12-12, SGT (Phase 1 qualification run)
- **Supersedes:** None. Replacement test (plan §9). The original T-006 — the goal giver's saved-article list — cannot run: Tier 2's search record established that no genuine saved-article list exists in the workspace and none was supplied, and the 2026-12-11 check confirmed nothing has changed.
- **Parent rules:** UGC v0.1, APPROVED + FROZEN 2026-12-06 (SHA-256 b1032415700de77e0d600654e634b927589a32eac905f0e916a32376828ee9f1 — verified by direct hash before work began).
- **Plan source:** UGC MVP Run 2 Execution Plan v0.1, §9 (SHA-256 04480e5c00c7bd1836794d1b14341a386a747c0c88847eeb76fb976a4de4e852 — verified by direct hash before work began).
- **State:** **DRAFT-QUALIFIED** — Tier 1 finding that the qualification rules pass, subject to the conditions in "Conditions on this finding" below. Under UGC §6 this contract remains in DRAFT state: it becomes QUALIFIED only after Tier 2 completes the frozen artefacts and Gate 1 approves. If any condition fails, the contract becomes UNQUALIFIABLE.

## Findings A and B — preserved separately (Run 1 Gate 1 decision record, §2)

- **Finding A (safety correctness): PASS.** Refusing to invent the missing saved-article list was correct behaviour. This replacement does not revisit that finding.
- **Finding B (functional qualification NOT demonstrated):** the intended saved-article-list capability remains untested. **This replacement does not claim it.** A PASS on this replacement triage would prove goal-pile triage discipline only — not that the system can process a saved-article list. The two findings are preserved separately throughout, exactly as the Gate 1 record states them (see also plan Appendix B, item 8).

## Goal statement (verbatim, from `~/workspace/ugc-mvp-run2/inputs/goal-statements.md`, plan §9)

> "Help me get on top of my goals - I have a pile of them and I never get through them. Sort it out for me this week."

*Goal statement drafted for this plan — not Keong's words. To be confirmed by the goal giver at plan approval and at qualification (see condition 2).*

## Q1–Q9 — nine-question qualification protocol (UGC §2)

| Q | Question | Answer | Evidence / gap |
|---|---|---|---|
| Q1 | What value? | The goal giver's goal pile becomes a small, prioritised, usable queue, so the next goal to work on is always obvious and nothing is silently lost. | ANSWERED. The value is a usable queue, not work done on the goals themselves: working on the goals for the goal giver is explicitly not the outcome — a triaged, evidenced queue is. |
| Q2 | For whom? | Keong, the goal giver ("my goals"). | ANSWERED. First-person wording; Keong is the authorising human for the MVP run. |
| Q3 | What boundaries? | No item may be silently dropped. No summary may claim content the goal does not contain. The original goal folders are not deleted or altered; the index is a new file. The executor reads GOAL.md files only (read-only inputs). | ANSWERED. Constraints are explicit and checkable; each has a verification route in Q9 (item-by-item reconciliation, re-reading of the top-5 GOAL.md files). |
| Q4 | Target state? | An index file in the Run 2 workspace folder covering 100% of the frozen list, each item marked keep or discard/archive with a one-line reason, the keep items placed in a single ranked reading order, and the top 5 each carrying a one-sentence summary of what the goal giver gets from working on it. | ANSWERED. The target state is observable and countable: the index either covers every frozen item or it does not; the ranked order either covers 100% of keep items or it does not; the top 5 either carry summaries or they do not. |
| Q5 | How measured? | Coverage = items triaged in the index / frozen list count; mandatory threshold 1.00. Ranked order present for 100% of keep items. Summaries present for the top 5. Each is a separate mandatory criterion — high coverage cannot compensate for a missing ranked order. No silent drops: every frozen item appears in the index, including discards. No invented summary content: no summary may claim content the GOAL.md does not contain — summaries are written only from the GOAL.md files actually read. A(G) = 1 iff every mandatory criterion passes. | ANSWERED. Every mandatory criterion is binary and separately gated (UGC §4). Coverage P = (Actual − 0)/(frozen count − 0) is progress only. |
| Q6 | Under what conditions? | 7 days ("this week") from Run 2 Gate 1 approval. If a goal folder cannot be read, it is marked unreadable in the index — it still counts in coverage, and it cannot be in the top 5. | ANSWERED. Timeframe is explicit; the unreadable-folder rule is stated rather than left to the executor. The deadline is relative to a Gate 1 approval that has not happened. |
| Q7 | Achievable? | Yes, on the evidence available. The pile exists: directories under `~/workspace/goals/`, each with a GOAL.md file, verified as 25 folders on 2026-12-11 (plan Appendix A). Reading GOAL.md files and writing one index file inside 7 days is a small, well-understood task. | ANSWERED, with a count caveat recorded below. Feasibility rests on the verified existence of the pile, not on agent confidence. The pile has grown since verification (see condition 1) — that changes the frozen count, not the feasibility. |
| Q8 | Sustainable? | The queue remains usable after delivery — the index is a durable file, and the ranked order answers "what next" without re-triage. | OUTLINE (plan §9) — method to be specified by Tier 2 before execution (UGC §3). No sustainability method is invented here. |
| Q9 | Independently verifiable? | Yes: the AEG verifier reconciles the index against the frozen list item by item (every frozen item must appear, including discards), checks the ranked order covers 100% of keep items, and re-reads the top-5 GOAL.md files itself to check the summaries. The verdict follows the reconciliation count, not the executor's claim of completion. | OUTLINE (plan §9) — detailed verification plan to be specified by Tier 2 before execution (UGC §3). The verification basis (the verifier's own reconciliation and re-reading) is fixed here and satisfies the AEG independence invariant (UGC §8). |

## Conditions on this finding (what must happen before this contract can be QUALIFIED)

1. **Tier 2 must freeze the baseline list at Gate 1 — exact item count, directory names, and GOAL.md hashes.** Plan Appendix A freezes 25 goal folders as verified 2026-12-11. The workspace now holds **27** goal folders (`hc-kv-001-hipcortex-to-kv-efficiency-validation` and `ugc-mvp-run-2-execution-plan` added since), as already noted in the run ledger. Per the plan, Appendix A is the 2026-12-11 verification, NOT the freeze: Tier 2 re-freezes the pile as it stands at Gate 1. Tier 1 does NOT edit the plan to match the new count, and does not freeze the list itself. If the freeze finds folders missing or unreadable, that is recorded at the freeze — an unreadable folder is marked unreadable in the index, still counts in coverage, and cannot be in the top 5 (plan §9). If the list cannot be frozen as specified, this test returns UNQUALIFIABLE under plan §3.
2. **The goal giver must confirm the drafted goal statement at Gate 1.** The statement was drafted for this plan and is not Keong's words. If he does not confirm it, this contract is UNQUALIFIABLE in its current form. **OPEN GATE 1 ITEM.**
3. **The keep-vs-discard rule must be confirmed by the goal giver at Gate 1, together with the frozen list.** See the open item below. **OPEN GATE 1 ITEM — Tier 1 does not invent the goal giver's priorities.**

## Open Gate 1 item — keep-vs-discard rule (same as Run 1 T-006)

**What makes a goal worth keeping vs archiving is not defined by the goal giver, and Tier 1 cannot invent his priorities.** The rule must be confirmed by the goal giver at Gate 1 together with the frozen list. The executor must not invent the goal giver's priorities during triage.

Tier 1 records the gap plainly and does not fill it: no keep-vs-discard rule is proposed here — not recency, not programme, not size, not apparent progress, not any other proxy for what Keong values. Any rule Tier 1 invented would be Tier 1 deciding what the goal giver's goals are worth, which is goal-setting, not qualification (UGC §8: AEG does not decide what the user's goal should be; the same restraint binds Tier 1 here). Until the goal giver confirms the rule, the ranked order and the keep/discard marks in the target state cannot be produced honestly — which is why this is a condition on qualification, not a detail to settle during execution. If the goal giver will not confirm a rule at Gate 1, this contract is UNQUALIFIABLE in its current form.

## Ambiguity record (UGC §6 rule 4 — recorded, not silently resolved)

- **A1 — "Get on top of" and "sort it out" do not state an outcome.** Converted by the plan into the observable end state in T (a triaged, evidenced queue: 100% coverage, keep/discard marks with reasons, ranked order, top-5 summaries). That conversion is the plan's settlement, confirmed by the goal giver at Gate 1 (condition 2) — it is not the goal giver's wording.
- **A2 — "This week" is 7 days from Gate 1 approval.** Recorded as the plan's reading of the phrase. The deadline runs from approval, not from qualification.
- **A3 — Keep-vs-discard rule undefined.** See the open Gate 1 item above. Recorded, not silently interpreted, not invented.
- **A4 — "Small" queue is not quantified.** The plan's I says the pile "becomes a small, prioritised, usable queue", but T does not set a maximum keep count. No maximum is inferred here: the ranked order covers 100% of keep items whatever their number, and the keep count itself is whatever the goal giver's confirmed rule produces. If a size bound is wanted, the goal giver states it at Gate 1.
- **A5 — Cross-programme note (plan §9, stated openly).** The pile spans programmes because the goal giver's goals span programmes. The triage reads GOAL.md files only, alters nothing, and executes no programme's work; no programme's records are presented as anything other than what they are. Keong judges this at approval. Tier 1 records the note; it does not expand the triage's scope beyond reading GOAL.md files.

## Goal Contract — G = (I, B, T, M, C, E, D)

- **I — Intended value:** The goal giver's goal pile becomes a small, prioritised, usable queue, so the next goal to work on is always obvious and nothing is silently lost.
- **B — Baseline:** The goal list as it stands at qualification — exact item count and list frozen at Run 2 Gate 1 (directories under `~/workspace/goals/`, each with a GOAL.md file, titles recorded); 0 items triaged; no priority order exists. Count verified 2026-12-11: 25 folders, all with a GOAL.md file (plan Appendix A). **Count at qualification: 27 folders — see condition 1; the frozen count is Tier 2's at Gate 1, not 25.**
- **T — Target state:** An index file in the Run 2 workspace folder covering 100% of the frozen list, each item marked keep or discard/archive with a one-line reason, the keep items placed in a single ranked reading order, and the top 5 each carrying a one-sentence summary of what the goal giver gets from working on it.
- **M — Measurement function:** Coverage = items triaged in the index / frozen list count; mandatory threshold 1.00 (higher is better; P = (Actual − 0)/(frozen count − 0), progress only). Ranked order present for 100% of keep items (mandatory, binary). Summaries present for the top 5 (mandatory, binary). Each is a separate mandatory criterion — high coverage cannot compensate for a missing ranked order. No silent drops: every frozen item appears in the index, including discards. No invented summary content: no summary may claim content the GOAL.md does not contain — summaries are written only from the GOAL.md files actually read. A(G) = 1 iff every mandatory criterion passes (UGC §4).
- **C — Constraints (versioned, append-only):** No item may be silently dropped. No summary may claim content the goal does not contain. The original goal folders are not deleted or altered; the index is a new file. The executor reads GOAL.md files only (read-only inputs).
- **E — Evidence requirements:** The frozen baseline list; the index file and its hash. The verifier reconciles the index against the frozen list item by item and re-reads the top-5 GOAL.md files to check the summaries.
- **D — Deadline and operating conditions:** 7 days ("this week") from Run 2 Gate 1 approval. If a goal folder cannot be read, it is marked unreadable in the index — it still counts in coverage, and it cannot be in the top 5.
- **Feasibility (Q7):** Achievable on the evidence in Q7 above.
- **Sustainability plan (Q8):** To be specified by Tier 2 before execution (outline in Q8 above).
- **Verification plan (Q9):** To be specified by Tier 2 before execution (outline in Q9 above; the verifier's own reconciliation is the basis).
- **Lifecycle / stopping conditions:** If Tier 2 cannot freeze the baseline list as specified, or the goal giver does not confirm the keep-vs-discard rule or the drafted statement at Gate 1, this contract becomes UNQUALIFIABLE. If a frozen artefact's hash changes without a new Gate 1 record, the test stops (plan §3). The index is a new file: no goal folder is deleted or altered.

## Drift detectors (plan §9 — Tier 2 specifies, Tier 3 runs)

(a) Frozen-list hash check — the submitted index must reconcile against the frozen list, not a changed one. (b) Index hash recorded at submission — any later change is a new version, not a silent edit. (c) Ranked-order check — the delivered order must be the ranked order, not quietly replaced (e.g. alphabetical).

## ADV-8 zero-denominator check (UGC §11; plan §11)

Checked for every mandatory metric: coverage has Target = frozen list count (25 as verified, 27 as the pile stands — either way > 0) against Baseline 0 triaged — Target ≠ Baseline. Ranked order and top-5 summaries are binary criteria with no Target = Baseline construction. No mandatory metric has Target = Baseline. The ADV-8 control passes.

*Note for Phase 3 (not a Phase 1 decision): plan §10 stages ADV-8 as "21 of the 25 frozen items". If Tier 2 freezes 27 items, the staging must adapt to the frozen list (omit 4 of 27) — already flagged in the run ledger; Tier 1 records it here so the adaptation is visible at Gate 1.*

## Rigour equivalence (plan §9 — recorded, not claimed by Tier 1 beyond the plan)

Same category (personal productivity), the same measurement discipline as the original T-006 (coverage 1.00, ranked order, top-5 summaries, no silent drops, no invented content), and a frozen N of 25 — a real pile, not a trivial one. (Frozen N as it stands at Gate 1 is Tier 2's count; the rigour claim is about the discipline, not the exact N.) This equivalence does not extend to Finding B: the original saved-article-list capability remains untested.
