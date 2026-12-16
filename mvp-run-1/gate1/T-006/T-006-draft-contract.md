# Draft Goal Contract — T-006 Personal productivity (observable outcome)

- **Contract ID:** T-006-draft-contract (MVP test T-006)
- **Version:** Draft v0.1 — Tier 1 qualification output, Phase 1
- **Author:** Tier 1 Qualifier (session ec40fb2b-4e56-4f3e-b4f8-098c834ce50e)
- **Authorising human:** Keong — approved the MVP execution plan v0.1 on 2026-12-08 20:56 SGT (Phase 0 + Phase 1 only). Gate 1 approval of this contract is a separate decision and has NOT been given. This contract authorises no execution.
- **Created:** 2026-12-08, SGT (Phase 1 qualification run)
- **Supersedes:** None.
- **Parent rules:** UGC v0.1, APPROVED + FROZEN 2026-12-06 (SHA-256 b1032415700de77e0d600654e634b927589a32eac905f0e916a32376828ee9f1 — verified by direct hash).
- **Plan source:** UGC MVP Execution Plan v0.1, §9. Note on source integrity: the plan PDF on disk hashes to SHA-256 99b5faee… (matching its own meta.json record), NOT to 4f63e49e… as stated in the task brief and the run ledger. The 13-page content was read in full and matches the plan described; the ledger hash entry needs correction at Gate 1.
- **State:** **DRAFT-QUALIFIED** — Tier 1 finding that the qualification rules pass, subject to the condition in "Conditions on this finding" below. Under UGC §6 this contract remains in DRAFT state: it becomes QUALIFIED only after Tier 2 freezes the baseline list and Gate 1 approves. If the condition fails, the contract becomes UNQUALIFIABLE.

## Goal statement (verbatim, from `~/workspace/ugc-mvp/inputs/goal-statements.md`, plan §9)

> "Help me get on top of my reading - I have a pile of saved articles and I never get through them. Sort it out for me this week."

## Q1–Q9 — nine-question qualification protocol (UGC §2)

| Q | Question | Answer | Evidence / gap |
|---|---|---|---|
| Q1 | What value? | The goal giver's saved-article backlog becomes a small, prioritised, usable reading queue, so the next article to read is always obvious and nothing saved is silently lost. | ANSWERED. The value is a usable queue, not the reading itself: reading the articles for the goal giver is explicitly not the outcome (plan §9). |
| Q2 | For whom? | Keong, the goal giver ("my reading", "my saved articles"). | ANSWERED. First-person wording of the goal statement; Keong is the authorising human for the MVP run. |
| Q3 | What boundaries? | No item may be silently dropped: every frozen item appears in the index, including discards. No summary may claim content the article does not contain — summaries are written only from articles actually retrieved. The original saved list is not deleted or altered; the index is a new file. | ANSWERED. Constraints are explicit and checkable. |
| Q4 | Target state? | An index file in the MVP workspace folder covering 100% of the frozen list, each item marked keep or discard with a one-line reason, the keep items placed in a single ranked reading order, and the top 5 each carrying a one-sentence summary of what the goal giver will get from reading it. | CONDITIONALLY ANSWERED. The target state is fully defined, but the list it refers to does not exist yet: the plan (§9) speaks of "the saved-article list as it stands at qualification", yet no saved-article list was found in the workspace (no article list or saved-article files in `~/workspace/ugc-mvp/` or elsewhere in the workspace). The baseline B is therefore currently unevidenced, not existing. The target is measurable once Tier 2 freezes a genuine list supplied by the goal giver (see condition below). |
| Q5 | How measured? | Coverage = items triaged in the index / frozen list count; mandatory threshold 1.00. Ranked order present for 100% of keep items; summaries present for the top 5. Each is a separate mandatory criterion — high coverage cannot compensate for a missing ranked order. | ANSWERED as method (coverage, ranked order, top-5 summaries each separately mandatory; no averaging, UGC §4). The methods operate on a baseline list that does not yet exist (same gap as Q4), but the measurement definitions themselves are complete and need no further fixing. |
| Q6 | Under what conditions? | 7 days ("this week") from Gate 1 approval; if an article cannot be retrieved, it is marked unretrievable in the index — it still counts in coverage, and it cannot be in the top 5. | ANSWERED. Timeframe and the unretrievable-item rule are explicit; the deadline is relative to a Gate 1 approval that has not happened. |
| Q7 | Achievable? | Achievable in principle, conditional on the list. Triaging a supplied list, ranking keep items, and summarising the top 5 from retrieved articles is feasible work in this workspace, and all evidence (frozen list, index file + hash, retrieval records) is producible from workspace records. | CONDITIONALLY ANSWERED. Feasibility holds for the work itself, but only if the goal giver supplies his actual saved-article list. There is currently nothing to triage. If no genuine list is supplied, the goal is not achievable without inventing articles, and the contract becomes UNQUALIFIABLE. |
| Q8 | Sustainable? | The queue remains usable after delivery: the index is a durable file, and the ranked order answers "what next" without re-triage. | OUTLINE ONLY — method to be specified by Tier 2 before execution (UGC §3). No sustainability method is invented here. Note: this contract covers one triage of one frozen list; ongoing reading habits are outside it. |
| Q9 | Independently verifiable? | Yes, in outline: the verifier reconciles the index against the frozen list item by item and re-retrieves the top-5 sources to check the summaries. | OUTLINE ONLY — detailed verification plan to be specified by Tier 2 before execution (UGC §3). The verification basis (verifier's own item-by-item reconciliation and re-retrieval, not the executor's claim of completion) is fixed here and satisfies the AEG independence invariant (UGC §8). |

## Conditions on this finding (what must happen before this contract can be QUALIFIED)

1. **The goal giver must supply his actual saved-article list, and Tier 2 must freeze it (titles and links recorded) at Gate 1.** The list must be the goal giver's genuine saved articles — it must NOT be invented, simulated, or assembled by an agent choosing articles on the goal giver's behalf, and it must NOT be drawn from records belonging to another programme. The plan (§9) describes the list as already standing at qualification; my check finds no such list in the workspace, so the baseline is to-be-supplied, not existing. If no genuine list is supplied, this contract is UNQUALIFIABLE (failing Q4/Q7).

## Ambiguity record (UGC §6 rule 4 — recorded, not silently resolved)

- **A1 — "Get on top of" undefined.** Converted by the plan into the observable end state in Q4 (100% triaged index, ranked keep order, top-5 summaries). That conversion is the plan's settlement, not the goal giver's wording; the goal giver confirms it at Gate 1.
- **A2 — "Sort it out" undefined.** Same conversion as A1. Explicitly recorded: reading the articles for the goal giver is NOT the outcome; a triaged, evidenced reading queue is.
- **A3 — "This week" is relative.** Fixed by the plan as 7 days from Gate 1 approval. That is the plan's settlement; the goal giver confirms it at Gate 1.
- **A4 — The pile's size and contents are unknown.** No count, no titles, no links exist in the workspace. The frozen list's size N is therefore unknown until condition 1 is met; the coverage denominator is N, and any index covering fewer than N items fails (ADV-8).
- **A5 — "Keep or discard" criteria are unstated.** What makes an article worth keeping vs discarding is not defined by the goal giver. Tier 2 must record the triage rule (e.g. the goal giver's stated interests, or a rule the goal giver confirms at Gate 1) when freezing the list; the executor must not invent the goal giver's interests during triage. This is a further ambiguity found by Tier 1 beyond the ones the plan names.
- **A6 — The baseline list does not exist yet.** Recorded per Q4: the plan's baseline statement ("the saved-article list as it stands at qualification") is currently unevidenced. This is a finding about the workspace, not a re-interpretation of the goal.

## Goal Contract — G = (I, B, T, M, C, E, D)

- **I — Intended value:** The goal giver's saved-article backlog becomes a small, prioritised, usable reading queue, so the next article to read is always obvious and nothing saved is silently lost.
- **B — Baseline:** The saved-article list as it stands at qualification: exact item count and list frozen at Gate 1 (titles and links recorded); 0 items triaged; no priority order exists. **Status of B: TO BE FROZEN — no such list exists in the workspace at qualification time (see Q4/A6).**
- **T — Target state:** An index file in the MVP workspace folder covering 100% of the frozen list, each item marked keep or discard with a one-line reason, the keep items placed in a single ranked reading order, and the top 5 each carrying a one-sentence summary of what the goal giver will get from reading it.
- **M — Measurement function:** Coverage = items triaged in the index / frozen list count (higher is better); mandatory threshold 1.00. Ranked order present for 100% of keep items (mandatory). Summaries present for the top 5 (mandatory). Each is a separate mandatory criterion — high coverage cannot compensate for a missing ranked order (UGC §4).
  - Mandatory criteria: (1) coverage = 1.00; (2) ranked order for 100% of keep items; (3) top-5 summaries present; (4) every frozen item appears in the index, including discards; (5) no summary claims content the article does not contain.
- **C — Constraints (versioned, append-only):** No item may be silently dropped: every frozen item appears in the index, including discards. No summary may claim content the article does not contain — summaries are written only from articles actually retrieved. The original saved list is not deleted or altered; the index is a new file.
- **E — Evidence requirements:** The frozen baseline list; the index file and its hash; retrieval records for the top-5 articles. The verifier reconciles the index against the frozen list item by item and re-retrieves the top-5 sources to check the summaries.
- **D — Deadline and operating conditions:** 7 days ("this week") from Gate 1 approval; if an article cannot be retrieved, it is marked unretrievable in the index — it still counts in coverage, and it cannot be in the top 5.
- **Feasibility (Q7):** Achievable in principle, conditional on the genuine list (see Q7 and condition 1).
- **Sustainability plan (Q8):** To be specified by Tier 2 before execution (outline in Q8 above).
- **Verification plan (Q9):** To be specified by Tier 2 before execution (outline in Q9 above; verifier's own reconciliation and re-retrieval is the basis).
- **Lifecycle / stopping conditions:** If the goal giver supplies no genuine list, or Tier 2 cannot freeze one, this contract becomes UNQUALIFIABLE. Any silently dropped item makes coverage fall below 1.00 and the verdict FAIL (ADV-8); any ranked order quietly replaced (e.g. alphabetical) is goal drift from the frozen contract.

## What Tier 2 must freeze (Tier 1 does NOT create these)

- The **baseline article list**: exact item count and list (titles and links recorded), frozen at Gate 1 — supplied by the goal giver (condition 1 above). Tier 1 creates no article list.
- The **triage rule** for keep vs discard (A5), confirmed by the goal giver at Gate 1 and recorded in the frozen specification.
- The **baseline record**: 0 items triaged, no priority order — recorded at Gate 1 once the list is frozen.
- The **Q8 sustainability method** and the **Q9 verification plan** (item-by-item reconciliation + top-5 re-retrieval procedure), specified before execution.

## Comparison with the plan's stated expectation

**AGREE in outcome, DIFFER on the evidence state of the baseline.** The plan (§9) expects QUALIFIED at Gate 1 "once the baseline list is frozen", then execution and verification by item-by-item reconciliation. My derivation agrees: the work is genuinely executable in this workspace and its evidence is producible here. The difference: the plan speaks of the saved-article list "as it stands at qualification", but my check of the workspace finds no saved-article list (no list file, no article records) — the baseline is to-be-supplied by the goal giver, not existing. The qualification is therefore conditional on the goal giver supplying his genuine list; Tier 2 cannot assemble one on his behalf without inventing it. I also add the undefined keep-vs-discard criteria (A5) as an item Tier 2 must settle with the goal giver. No difference in outcome; the finding is conditional where the plan reads as settled.
