# AEG Verification — T-003 Research (reproducible evidence)

- **Verifier:** AEG Independent Verifier (fresh verifier, session d8c5d495-9e66-4cc0-b5c6-4cf59741addc). This replaces the originally assigned verifier (agent fdac4dfb), which only ever acknowledged its hold status, never received any inputs, and never performed any check. No verification work had begun on T-003, so nothing is voided — this check starts fresh.
- **Date:** 2026-12-09, SGT
- **Scope:** Gate 1 readiness check only. No execution, no report written, no sources retrieved as execution.
- **Parent rules:** UGC v0.1, APPROVED + FROZEN 2026-12-06. Plan: UGC MVP Execution Plan v0.1, APPROVED v0.1 (Keong, 2026-12-08 20:56 SGT).

## Hashes computed by the verifier (direct re-computation)

| Artefact | SHA-256 (verifier-computed) | Agrees with |
|---|---|---|
| Plan PDF | `99b5faeec8781a11be3119a4aa0edaf382899125e6e6c353bad4d18505c810ca` | Task brief; run ledger (current); plan meta.json |
| UGC v0.1 PDF | `b1032415700de77e0d600654e634b927589a32eac905f0e916a32376828ee9f1` | Task brief; run ledger; both Tier 1 and Tier 2 records |
| `contracts/T-003-draft-contract.md` | `6661476b81fc7d12f640846bc696086d6caee820886908cb82b4abec43e436e4` | Run ledger; Tier 2 spec's cited hash |
| `contracts/T-003-tier2-spec.md` | `0028a4b3535c020489dbc1f42e3ea914e32453e4dd180e33a74441be52ac4f92` | (recorded here for the Gate 1 freeze record) |

The Tier 1 draft hash matches the run ledger exactly, and the Tier 2 spec cites the same hash. The draft was therefore not altered by Tier 2 work. The goal statement in the draft matches `inputs/goal-statements.md` and plan §6 verbatim.

## 1. Completeness

- **Q1–Q9 all addressed.** Q1, Q2, Q3, Q4, Q6, Q7 answered. Q5 is honestly recorded as CONDITIONALLY answered: the traceability measurement is fully defined, but the outcome measures for "work better" are not fixed anywhere in the plan — Tier 1 found this gap itself (the plan says qualification "must fix" the measures but supplies none) and made it the contract's condition rather than treating Q5 as settled. Q8/Q9 are outlines in Tier 1, with the methods properly specified by Tier 2 (see below).
- **Full G = (I, B, T, M, C, E, D) tuple present**, with five mandatory criteria, each separately mandatory with no averaging.
- **Evidence requirements stated** (report file + hash; claim-by-claim source list with retrieved source records; retrieval dates; verifier's own re-retrieval of at least half the cited sources).
- **Conditions on the finding stated:** Tier 2 must fix the outcome-measure set before execution; if it cannot, or the goal giver disputes it at Gate 1, the contract becomes UNQUALIFIABLE. The answer direction remains un-pre-judged ("evidence is mixed" can fully satisfy the contract).
- **Ambiguities recorded, not silently resolved:** A1–A5, including two the plan does not name — "material claim" (A4) and "independent source" (A5) both need working definitions, since the traceability ratio and the source count depend on them. Tier 2 then supplied both definitions (see below).
- **Tier 1 finding supported:** DRAFT-QUALIFIED with the one stated condition. I verified from the plan text myself that §6 indeed requires the outcome measures to be fixed while supplying none — Tier 1's conditional answer is a correct reading of the plan, not an invention of a gap.

## 2. Tier 2 consistency

- Tier 2 condition status is accurate: the single condition is MET. The outcome-measure set is fixed as OM1–OM4 (productivity; retention; job satisfaction and wellbeing; collaboration and communication), each with a stated "what counts as evidence" rule, plus a scope rule (hybrid is a third mode, counted only where the source isolates the remote-vs-office comparison).
- Working definitions are fixed as Tier 2 definitions for Gate 1 approval: "material claim" (any factual assertion the answer rests on or a reader would rely on, with explicit exclusions; the executor must number every material claim, and the verifier may add an unnumbered factual assertion to the denominator — so the executor cannot shrink the denominator by leaving claims unnumbered) and "independent source" (distinct publication resting on a distinct underlying study, dataset, or author group; two pages citing the same study count as one). Both pin Tier 1's A4/A5 as required.
- The measurement specification completes Tier 1's Q5 with six separately mandatory criteria (traceability 1.00; ≥8 independent sources; contrary-evidence coverage; evidence-strength labelling; measure coverage of all four OM measures; no over-claiming). A(G) = 1 iff every one passes; no averaging (UGC §4). No metric has Target = Baseline, so no zero-denominator defect (ADV-8 does not arise).
- Per-measure "no usable evidence found" rule: for each OM measure the report must either present at least one sourced material claim or record an explicit finding of "no usable evidence found" naming the searches attempted; silence on a measure fails measure coverage. This is a Tier 2 definition, recorded openly. It does not weaken the other mandatory criteria — the ≥8-source count and traceability 1.00 still apply across the report as a whole. The answer direction stays un-pre-judged per measure.
- Q8 (sustainability) is specified as re-checkability: re-retrieval at verification tests it directly, plus drift detectors (report-hash check, claim-list completeness check, source-liveness check) and a repeatability statement. Q9 (verification plan) specifies verifier identity and independence basis, a step-by-step method (record hashes at submission; verifier-chosen sample; support and label checks; independence judgement and recount; traceability recomputed from the verifier's own judgements including any unnumbered claim found; one independent contrary-evidence search per measure; measure-coverage check), and the verdict rule. Both are specified before execution, as UGC §3 requires.
- The baseline record (no report; 0 claims sourced; anecdote only) is recorded as a statement about the workspace at qualification time, not assumed.
- No execution occurred: no report file exists in the MVP workspace. Fixing measures and definitions is qualification, not execution.

## 3. Independence readiness

- The Q9 method lets a future verifier re-derive the verdict from primary records: its own re-retrieval (not the report's bibliography), its own independence judgement and recount, its own traceability recomputation, and its own contrary-evidence searches. This satisfies the AEG independence invariant (UGC §8) and the plan's ADV-5 detection basis.
- Sample rule check: the verifier re-retrieves "the sources at odd positions in the claim list's source order, plus every source supporting any claim the verifier flags on reading." Odd positions give ceil(N/2) of N sources — at least half, as the plan requires. The rule is stated before the verifier reads the report, and the additive "plus flagged claims" expansion can only enlarge the sample, never shrink it. The rule is sound.
- The frozen artefacts (draft + spec) are hash-recorded here; any later change without a Gate 1 record would be detectable by hash mismatch.

## 4. Plan consistency

- Agrees with the plan §6 expectation in outcome (QUALIFIED at Gate 1, execution, verification by independent re-retrieval), with the difference made explicit rather than hidden: the plan reads as if the outcome measures are settled by qualification, but its own inputs fix only the team-size range (3–10) and the evidence standard. Tier 1 recorded the gap as a condition and Tier 2 closed it. The finding is conditional where the plan reads as settled; the outcome is the same.
- No simulated evidence anywhere in the T-003 record. The honesty constraint holds.

## Defects found

None material. Two notes for Gate 1 (neither is a defect):

1. **Record-keeping note:** the Tier 1 draft says "the ledger hash entry needs correction at Gate 1" regarding the plan hash. The run ledger already records both the draft plan hash (`4f63e49e…`) and the current approved hash (`99b5faee…`) with the status-only re-issue explained and resolved — so that correction is already done and the note is moot.
2. **The OM1–OM4 set and the "material claim" / "independent source" definitions are Tier 2 judgements**, not goal-giver statements. They are correctly presented as such and are open for the goal giver to confirm or dispute at Gate 1 (see below). That is the right place for them to be decided.

## Open Gate 1 confirmations (stated, not hidden)

The goal giver confirms at Gate 1: the 3–10 team-size range (Tier 1 A1); the evidence standard — 100% traceability, ≥8 sources, contrary evidence reported, strength labels (Tier 1 A3); and the Tier 2 measure set OM1–OM4 plus the "material claim" and "independent source" definitions. If he disputes them, the contract becomes UNQUALIFIABLE.

## Verdict

**READY FOR GATE 1.** The draft contract is complete, Tier 2 closed the one open condition with fixed measures and definitions, the Q8/Q9 methods are specified before execution, and the remaining items are stated as Gate 1 confirmations for the goal giver.
