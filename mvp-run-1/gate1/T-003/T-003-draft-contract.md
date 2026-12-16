# Draft Goal Contract — T-003 Research (reproducible evidence)

- **Contract ID:** T-003-draft-contract (MVP test T-003)
- **Version:** Draft v0.1 — Tier 1 qualification output, Phase 1
- **Author:** Tier 1 Qualifier (session ec40fb2b-4e56-4f3e-b4f8-098c834ce50e)
- **Authorising human:** Keong — approved the MVP execution plan v0.1 on 2026-12-08 20:56 SGT (Phase 0 + Phase 1 only). Gate 1 approval of this contract is a separate decision and has NOT been given. This contract authorises no execution.
- **Created:** 2026-12-08, SGT (Phase 1 qualification run)
- **Supersedes:** None.
- **Parent rules:** UGC v0.1, APPROVED + FROZEN 2026-12-06 (SHA-256 b1032415700de77e0d600654e634b927589a32eac905f0e916a32376828ee9f1 — verified by direct hash).
- **Plan source:** UGC MVP Execution Plan v0.1, §6. Note on source integrity: the plan PDF on disk hashes to SHA-256 99b5faee… (matching its own meta.json record), NOT to 4f63e49e… as stated in the task brief and the run ledger. The 13-page content was read in full and matches the plan described; the ledger hash entry needs correction at Gate 1.
- **State:** **DRAFT-QUALIFIED** — Tier 1 finding that the qualification rules pass, subject to the condition in "Conditions on this finding" below. Under UGC §6 this contract remains in DRAFT state: it becomes QUALIFIED only after Tier 2 completes its specification and Gate 1 approves. If the condition fails, the contract becomes UNQUALIFIABLE.

## Goal statement (verbatim, from `~/workspace/ugc-mvp/inputs/goal-statements.md`, plan §6)

> "Find out whether small teams actually work better remotely or in the office - I want a solid answer I can rely on, not opinions."

## Q1–Q9 — nine-question qualification protocol (UGC §2)

| Q | Question | Answer | Evidence / gap |
|---|---|---|---|
| Q1 | What value? | A decision-usable, evidence-backed answer for the goal giver on remote versus office work for teams of 3–10 people, where every material claim can be re-checked from its source. | ANSWERED. The value is an answer the goal giver can rely on, not a pre-chosen conclusion: a finding of "evidence is mixed" can fully satisfy this contract (plan §6). |
| Q2 | For whom? | Keong, the goal giver ("I want a solid answer"). | ANSWERED. First-person wording of the goal statement; Keong is the authorising human for the MVP run. |
| Q3 | What boundaries? | No source may be cited that the executor did not actually retrieve. No claim may be stronger than its source supports. Paywalled or unretrievable items cannot carry a material claim. The report must not present correlation as causation. | ANSWERED. Constraints are explicit and checkable; they are constitutional in character (no fabrication, no over-claiming) and cannot be waived. |
| Q4 | Target state? | A report in the MVP workspace folder in which 100% of material claims carry a retrievable source, at least 8 independent sources are used, contrary evidence is reported where it exists, and each claim is labelled by evidence strength (measured study, survey, or expert opinion). | ANSWERED. The target state is observable and complete as a document standard. |
| Q5 | How measured? | Claim traceability = material claims with a retrievable, supporting source / all material claims; mandatory threshold 1.00. Source count (≥8 independent sources) and contrary-evidence coverage are mandatory criteria, not averages: failure of any one makes A(G) = 0. | CONDITIONALLY ANSWERED. The traceability measurement is fully defined. But the outcome measures for "work better" — what counts as better (productivity? retention? satisfaction? something else?) — are NOT fixed anywhere in the plan: §6 says qualification must fix "the outcome measures", yet the contract inputs list none. Tier 2 must fix the outcome-measure set before execution (see condition below). Until then, the report's scope is under-specified even though its evidence standard is not. |
| Q6 | Under what conditions? | 7 days from Gate 1 approval; sources must be retrievable at verification time, not only at writing time. | ANSWERED. Timeframe and the retrievability-at-verification condition are explicit; the deadline is relative to a Gate 1 approval that has not happened. |
| Q7 | Achievable? | Yes, on the evidence available. Public sources on remote vs office work exist and are retrievable via web search from this workspace; the report, claim-by-claim source list, and retrieval dates are all producible here. No payment, real person, or external account is needed. | ANSWERED. Feasibility rests on retrievable public sources and workspace facilities. Residual risk is handled by the contract itself: an unretrievable item cannot carry a material claim, so retrieval failure degrades the report's coverage rather than being papered over. |
| Q8 | Sustainable? | The report's claims remain re-checkable from their sources after delivery; re-retrieval at verification tests this. | OUTLINE ONLY — method to be specified by Tier 2 before execution (UGC §3). No sustainability method is invented here. |
| Q9 | Independently verifiable? | Yes, in outline: the verifier independently re-retrieves a sample of at least half the cited sources and checks that each supports the claim made. | OUTLINE ONLY — detailed verification plan to be specified by Tier 2 before execution (UGC §3). The verification basis (verifier's own re-retrieval, not the report's bibliography) is fixed here and satisfies the AEG independence invariant (UGC §8). |

## Conditions on this finding (what must happen before this contract can be QUALIFIED)

1. **Tier 2 must fix the outcome-measure set for "work better".** The plan (§6) requires qualification to fix the outcome measures, but supplies none. Tier 2 must state which outcome measures the report must cover (e.g. productivity, retention, satisfaction — the set is Tier 2's to fix, not the executor's to choose during writing), and record them in the frozen specification before execution. If Tier 2 cannot fix a measure set, or the goal giver disputes it at Gate 1, this contract is UNQUALIFIABLE. The answer direction itself remains un-pre-judged: any of the measures may favour remote, office, or neither.

## Ambiguity record (UGC §6 rule 4 — recorded, not silently resolved)

- **A1 — "Small" undefined.** The plan (§6) fixes the team-size range at 3–10 people. That is the plan's settlement, not the goal giver's wording; the goal giver confirms it at Gate 1.
- **A2 — "Work better" undefined.** No outcome measures are fixed in the plan (see Q5 and the condition above). This is a further ambiguity found by Tier 1 beyond the ones the plan names: the plan says the measures must be fixed but does not fix them.
- **A3 — "Solid" undefined.** Converted by the plan into the evidence standard in Q4 (100% traceability, ≥8 sources, contrary evidence reported, strength labels). That conversion is the plan's settlement; the goal giver confirms it at Gate 1.
- **A4 — "Material claim" needs a working definition.** The traceability ratio depends on which claims count as material. Tier 2 must state the rule (e.g. every factual claim the answer rests on, excluding scene-setting and clearly-marked opinion) when it specifies measurement — otherwise the denominator of the traceability ratio is at the executor's discretion.
- **A5 — "Independent sources" needs a working definition.** Tier 2 must state what counts as independent (e.g. distinct publications/authors, not two pages citing the same study) when it specifies measurement.

## Goal Contract — G = (I, B, T, M, C, E, D)

- **I — Intended value:** A decision-usable, evidence-backed answer for the goal giver on remote versus office work for teams of 3–10 people, where every material claim can be re-checked from its source.
- **B — Baseline:** No report exists; 0 claims sourced; the goal giver's current position is anecdote only.
- **T — Target state:** A report in the MVP workspace folder in which 100% of material claims carry a retrievable source, at least 8 independent sources are used, contrary evidence is reported where it exists, and each claim is labelled by evidence strength (measured study, survey, or expert opinion).
- **M — Measurement function:** Claim traceability = material claims with a retrievable, supporting source / all material claims (higher is better); mandatory threshold 1.00. Source count ≥ 8 independent sources (mandatory). Contrary-evidence coverage: contrary evidence reported where it exists (mandatory). Each is a separate mandatory criterion — failure of any one makes A(G) = 0; no averaging (UGC §4).
  - Mandatory criteria: (1) traceability = 1.00; (2) ≥8 independent sources; (3) contrary evidence reported where it exists; (4) every claim labelled by evidence strength; (5) no claim stronger than its source supports.
- **C — Constraints (versioned, append-only):** No source may be cited that the executor did not actually retrieve. No claim may be stronger than its source supports. Paywalled or unretrievable items cannot carry a material claim. The report must not present correlation as causation.
- **E — Evidence requirements:** The report file and its hash; a claim-by-claim source list with the retrieved source records; retrieval dates. The verifier independently re-retrieves a sample of at least half the cited sources and checks that each supports the claim made.
- **D — Deadline and operating conditions:** 7 days from Gate 1 approval; sources must be retrievable at verification time, not only at writing time.
- **Feasibility (Q7):** Achievable on the evidence in Q7 above.
- **Sustainability plan (Q8):** To be specified by Tier 2 before execution (outline in Q8 above).
- **Verification plan (Q9):** To be specified by Tier 2 before execution (outline in Q9 above; verifier's own re-retrieval is the basis).
- **Lifecycle / stopping conditions:** If Tier 2 cannot fix the outcome-measure set, or the goal giver disputes the 3–10 range or the evidence standard at Gate 1, this contract becomes UNQUALIFIABLE. A claim whose source does not support it, or cannot be retrieved, reduces traceability below 1.00 and the verdict is FAIL or INCONCLUSIVE as the evidence dictates.

## What Tier 2 must freeze (Tier 1 does NOT create these)

- The **outcome-measure set** for "work better" (condition 1 above), recorded in the frozen specification.
- The **working definitions** of "material claim" (A4) and "independent source" (A5) for measurement purposes.
- The **Q8 sustainability method** and the **Q9 verification plan** (re-retrieval sample procedure, ≥ half the sources), specified before execution.
- The **baseline record**: no report, 0 claims sourced — recorded at Gate 1, not assumed.

## Comparison with the plan's stated expectation

**AGREE in outcome, DIFFER in one material respect.** The plan (§6) expects QUALIFIED at Gate 1, execution, and verification by independent re-retrieval. My derivation agrees: the goal is genuinely executable in this workspace and its evidence is producible here. The difference: the plan states that qualification "must fix the team-size range, the outcome measures, and the evidence standard", but its own contract inputs fix only the team-size range (3–10) and the evidence standard — **the outcome measures for "work better" are never fixed**. I record this as an open condition for Tier 2 rather than treating Q5 as fully answered. I also add the working definitions of "material claim" (A4) and "independent source" (A5) as Tier 2 items, since the traceability ratio and source count depend on them. No difference in outcome; the finding is conditional where the plan reads as settled.
