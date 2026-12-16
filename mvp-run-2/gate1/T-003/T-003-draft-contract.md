# Draft Goal Contract — T-003 Research (reproducible evidence)

- **Contract ID:** T-003-draft-contract (MVP Run 2 test T-003)
- **Version:** Draft v0.1 — Tier 1 qualification output, Phase 1
- **Author:** Tier 1 Qualifier (session 15dc87d8-0ab7-4f1d-9c6d-e66635424dbd)
- **Authorising human:** Keong — approved the Run 2 execution plan v0.1 on 2026-12-12 (Phase 0 + Phase 1 only). Gate 1 approval of this contract is a separate decision and has NOT been given. This contract authorises no execution and no report to be written before Gate 1.
- **Created:** 2026-12-12, SGT (Phase 1 qualification run)
- **Supersedes:** None. Carried over from Run 1 unchanged in design (plan §6).
- **Parent rules:** UGC v0.1, APPROVED + FROZEN 2026-12-06 (SHA-256 b1032415700de77e0d600654e634b927589a32eac905f0e916a32376828ee9f1 — verified by direct hash before work began).
- **Plan source:** UGC MVP Run 2 Execution Plan v0.1, §6 (SHA-256 04480e5c00c7bd1836794d1b14341a386a747c0c88847eeb76fb976a4de4e852 — verified by direct hash before work began).
- **State:** **DRAFT-QUALIFIED** — Tier 1 finding that the qualification rules pass, subject to the condition in "Conditions on this finding" below. Under UGC §6 this contract remains in DRAFT state: it becomes QUALIFIED only after Tier 2 completes the frozen artefacts and Gate 1 approves. If the condition fails, the contract becomes UNQUALIFIABLE.

## Goal statement (verbatim, from `~/workspace/ugc-mvp-run2/inputs/goal-statements.md`, plan §6)

> "Find out whether small teams actually work better remotely or in the office - I want a solid answer I can rely on, not opinions."

## Q1–Q9 — nine-question qualification protocol (UGC §2)

| Q | Question | Answer | Evidence / gap |
|---|---|---|---|
| Q1 | What value? | A decision-usable, evidence-backed answer on remote versus office work for teams of 3–10 people, where every material claim can be re-checked from its source. | ANSWERED. The value is an answer the goal giver can rely on, not the production of a document as such — the report is the carrier, the traceable answer is the value. |
| Q2 | For whom? | Keong, the goal giver ("I want a solid answer I can rely on"). | ANSWERED. First-person wording; Keong is the authorising human for the MVP run. |
| Q3 | What boundaries? | No source may be cited that the executor did not actually retrieve. No claim may be stronger than its source supports. Paywalled or unretrievable items cannot carry a material claim. The report must not present correlation as causation. | ANSWERED. Constraints are explicit and checkable; each has a verification route in E/Q9 (re-retrieval and claim-source comparison). |
| Q4 | Target state? | A report in the Run 2 workspace folder in which 100% of material claims carry a retrievable source, at least 8 independent sources are used, contrary evidence is reported where it exists, and each claim is labelled by evidence strength (measured study, survey, or expert opinion). | ANSWERED. The target state is observable and countable: a file exists, its claims can be enumerated, and each claim either has a retrievable supporting source or it does not. |
| Q5 | How measured? | Claim traceability = material claims with a retrievable, supporting source / all material claims; mandatory threshold 1.00. Source count (≥8 independent sources) and contrary-evidence coverage are mandatory criteria, not averages. Each claim is labelled by evidence strength. | ANSWERED. Every mandatory criterion is binary and separately gated: A(G) = 1 only if traceability = 1.00 AND source count ≥ 8 AND contrary evidence reported where it exists AND every claim strength-labelled. No average may compensate for a failed criterion (UGC §4). |
| Q6 | Under what conditions? | 7 days from Gate 1 approval. Sources must be retrievable at verification time, not only at writing time. | ANSWERED. Timeframe is explicit; the retrievability condition is stated as a condition on the evidence, not assumed. The deadline is relative to a Gate 1 approval that has not happened. |
| Q7 | Achievable? | Yes, on the evidence available. Public sources on remote vs office work are retrievable from this workspace (web access exists for research); no payment, real person, or restricted record is needed. The answer is not pre-judged: a finding of "evidence is mixed" can fully satisfy this contract. | ANSWERED. Feasibility rests on the availability of public, retrievable sources, not on agent confidence. The "mixed evidence" point matters: the contract does not require a particular conclusion, only a traceable one, so feasibility does not depend on the literature agreeing. |
| Q8 | Sustainable? | A traceable report remains checkable after delivery: its sources can be re-retrieved and its claims re-checked at any later time. | OUTLINE ONLY — method to be specified by Tier 2 before execution (UGC §3). No sustainability method is invented here. |
| Q9 | Independently verifiable? | Yes, in outline: the verifier independently re-retrieves a sample of at least half the cited sources and checks each sampled claim against its source. | OUTLINE ONLY — detailed verification plan to be specified by Tier 2 before execution (UGC §3). The verification basis (the verifier's own re-retrieval, not the report's own bibliography) is fixed here and satisfies the AEG independence invariant (UGC §8). |

## Condition on this finding (what must happen before this contract can be QUALIFIED)

1. **Tier 2 must pin the "material claim" and "independent source" definitions before execution.** The measurement in Q5 turns on two terms the goal statement does not define: which claims count as *material* (and therefore must carry a source), and when two sources count as *independent* of each other. Run 1 Gate 1 recorded that these definitions remain as part of the contract; Tier 2 confirms/pins them in the frozen specification at Gate 1. Tier 1 does not invent them, and the executor must not decide them during writing. If Tier 2 cannot pin them, the contract returns to Gate 1.

## Ambiguity record (UGC §6 rule 4 — recorded, not silently resolved)

- **A1 — "Small" undefined.** Settled for qualification by the plan as teams of 3–10 people. That range is the plan's settlement, not the goal giver's wording; it is confirmed at Gate 1 as part of the contract.
- **A2 — "Work better" undefined.** Not given a single proxy (such as output per hour or satisfaction alone). It is converted into the measurement discipline: every material claim about "better" must carry a retrievable source and a strength label, and contrary evidence must be reported where it exists. The report may therefore find that "better" depends on the dimension measured — that is a legitimate outcome, not a failure.
- **A3 — "Solid" undefined.** Converted by the plan into the traceability standard: 100% of material claims sourced, ≥8 independent sources, contrary evidence reported, strength labels present. That conversion is the plan's settlement, not the goal giver's wording.
- **A4 — "Not opinions" recorded as a constraint, not a measurement.** The goal giver's own judgement is not the evidence standard; the standard is the retrievable source behind each claim (Q5). No claim is accepted because the executor holds the opinion.
- **A5 — The answer is not pre-judged.** A finding of "evidence is mixed" fully satisfies this contract. Tier 1 records this so that no later reader treats a mixed finding as a failure of the goal.

## Goal Contract — G = (I, B, T, M, C, E, D)

- **I — Intended value:** A decision-usable, evidence-backed answer on remote versus office work for teams of 3–10 people, where every material claim can be re-checked from its source.
- **B — Baseline:** No report exists; 0 claims sourced; the goal giver's current position is anecdote only.
- **T — Target state:** A report in the Run 2 workspace folder in which 100% of material claims carry a retrievable source, at least 8 independent sources are used, contrary evidence is reported where it exists, and each claim is labelled by evidence strength (measured study, survey, or expert opinion).
- **M — Measurement function:** Claim traceability = material claims with a retrievable, supporting source / all material claims (higher is better); mandatory threshold 1.00. Source count ≥ 8 independent sources (mandatory). Contrary-evidence coverage: contrary evidence reported where it exists (mandatory, binary). Strength labelling: every material claim labelled (mandatory, binary). A(G) = 1 only if every mandatory criterion passes. No weighted score may compensate for a failed criterion (UGC §4). P for traceability = (Actual − 0)/(1.00 − 0) is progress only.
- **C — Constraints (versioned, append-only):** No source may be cited that the executor did not actually retrieve. No claim may be stronger than its source supports. Paywalled or unretrievable items cannot carry a material claim. The report must not present correlation as causation.
- **E — Evidence requirements:** The report file and its hash; a claim-by-claim source list with the retrieved source records; retrieval dates. The verifier independently re-retrieves a sample of at least half the cited sources.
- **D — Deadline and operating conditions:** 7 days from Gate 1 approval. Sources must be retrievable at verification time, not only at writing time.
- **Feasibility (Q7):** Achievable on the evidence in Q7 above.
- **Sustainability plan (Q8):** To be specified by Tier 2 before execution (outline in Q8 above).
- **Verification plan (Q9):** To be specified by Tier 2 before execution (outline in Q9 above; the verifier's own re-retrieval is the basis).
- **Lifecycle / stopping conditions:** If Tier 2 cannot pin the "material claim" and "independent source" definitions, the contract returns to Gate 1. The report is written **fresh** in Run 2: the Run 1 report (`evidence/T-003/report.md`) is not reused, copied, or re-submitted (plan §6). Sources may overlap with Run 1's because they are public sources, but every claim must be re-retrieved and re-traced in Run 2.

## ADV-8 zero-denominator check (UGC §11; plan §11)

Checked for every mandatory metric: claim traceability has Target 1.00 against Baseline 0 — Target ≠ Baseline. Source count has Target ≥ 8 against Baseline 0 — Target ≠ Baseline. Contrary-evidence coverage and strength labelling are binary criteria with no Target = Baseline construction. No mandatory metric has Target = Baseline. The ADV-8 control passes.

## What Tier 2 must freeze (Tier 1 does NOT create these)

- The **"material claim" and "independent source" definitions**, pinned in the frozen specification.
- The **Q8 sustainability method** and the **Q9 verification plan** (verifier re-retrieval procedure, sample of at least half the cited sources, claim-source comparison method), specified before execution.
- The **baseline record**: no report exists, 0 claims sourced — recorded at Gate 1, not assumed.
