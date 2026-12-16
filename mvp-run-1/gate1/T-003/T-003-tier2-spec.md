# Tier 2 Specification — T-003 Research (reproducible evidence)

- **Contract:** T-003-draft-contract (Draft v0.1, Tier 1, 2026-12-08), SHA-256 `6661476b81fc7d12f640846bc696086d6caee820886908cb82b4abec43e436e4` (verified by direct hash)
- **Author:** Tier 2 Evaluator (session 23edf4f5-0ab4-4a5b-9239-769ff5367740)
- **Created:** 2026-12-08, SGT — Phase 1 qualification
- **Parent rules:** UGC v0.1, APPROVED + FROZEN 2026-12-06, SHA-256 `b1032415700de77e0d600654e634b927589a32eac905f0e916a32376828ee9f1` (verified by direct hash)
- **Plan source:** UGC MVP Execution Plan v0.1, §6, APPROVED v0.1 (Keong, 2026-12-08 20:56 SGT), SHA-256 `99b5faeec8781a11be3119a4aa0edaf382899125e6e6c353bad4d18505c810ca` (verified by direct hash; status-only re-issue, content identical to the draft per full-text diff)
- **State after Tier 2:** DRAFT-QUALIFIED, pending Gate 1. Tier 2 does not qualify
  a contract by itself; Gate 1 approves. See "Tier 1 condition status" below.

## Tier 1 condition status

| Tier 1 condition | Status after Tier 2 | Evidence |
|---|---|---|
| 1. Tier 2 must fix the outcome-measure set for "work better" (the plan requires it but never supplies it) | **MET.** The measure set is fixed below (OM1–OM4), with working definitions of "material claim" and "independent source" (Tier 1 A4/A5). All are Tier 2 definitions for Gate 1 approval. | This spec, §"Outcome-measure set" and §"Working definitions". |
| (Gate 1 confirmations, recorded by Tier 1, still outstanding) | **OPEN — Gate 1 decision, not failed.** The goal giver confirms at Gate 1: the 3–10 team-size range (Tier 1 A1), the evidence standard (100% traceability, ≥8 sources, contrary evidence, strength labels — Tier 1 A3), and the Tier 2 measure set and definitions in this spec. If he disputes them, the contract becomes UNQUALIFIABLE. | — |

## Outcome-measure set for "work better" (Tier 2 definitions, fixed before execution)

"Work better" is measured on exactly these four outcome measures. The report must
address **each** of the four: for each measure it must either present at least one
material claim with a supporting retrievable source, or record an explicit finding
of "no usable evidence found for this measure" naming the searches attempted.
Silence on a measure is not a finding — it fails measure coverage. The answer
direction is not pre-judged: any measure may favour remote, office, or neither,
and a finding of "evidence is mixed" fully satisfies the contract for that measure.

| ID | Outcome measure | What counts as evidence for it |
|----|-----------------|-------------------------------|
| OM1 | Productivity | Measured output: task completion, output per hour, or an equivalent quantified output measure from a study or survey. Opinion that remote workers "feel more productive" without a measured output counts as survey/opinion evidence (labelled as such), not as a measured study. |
| OM2 | Retention | Whether people stay: turnover/attrition rates, tenure, or quit intentions measured in a study or survey. |
| OM3 | Job satisfaction and wellbeing | Self-reported satisfaction, engagement, burnout, stress, or wellbeing scores. |
| OM4 | Collaboration and communication | Coordination effectiveness, knowledge sharing, meeting load, response times, or team cohesion, measured or surveyed. |

**Scope rule (Tier 2).** Hybrid working is a third mode, not a synonym for either
side: a claim about hybrid arrangements answers remote-vs-office only where the
source isolates the remote-vs-office comparison (e.g. remote days vs office days
within a hybrid team). Otherwise hybrid findings are noted as out of scope for
the comparison, not counted as evidence for either side.

## Working definitions (Tier 2, for measurement)

**"Material claim" (pins Tier 1 A4).** A material claim is any factual assertion
in the report on which the answer rests or which a reader would rely on to decide
— including quantitative findings, comparative statements (remote vs office on a
measure), and causal statements. Excluded: scene-setting or context sentences
that carry no factual assertion about remote vs office work; recommendations or
judgements explicitly labelled as the author's opinion; and statements about the
report's own method. The executor must number every material claim (C1, C2, …)
in a claim-by-claim source list. The traceability denominator is that numbered
list. The verifier may add a claim to the denominator if it finds an unnumbered
factual assertion about the topic in the report — an unlisted material claim
fails traceability, so the executor cannot shrink the denominator by leaving
claims unnumbered.

**"Independent source" (pins Tier 1 A5).** A source is independent iff it is a
distinct publication resting on a distinct underlying study, dataset, or author
group. Two pages citing the same study count as ONE source. Two papers by the
same author group on the same dataset count as ONE source. A news article
summarising a study and the study itself count as ONE source (the study is the
source; the summary is not independent). The verifier judges independence from
the retrieval records, not from the bibliography count.

**Evidence strength labels (from the plan).** Each claim is labelled by the
strength of its source: measured study, survey, or expert opinion. The label
must match the source type: a survey result labelled "measured study" is a
mislabelled claim and fails the labelling criterion.

## Measurement specification (UGC §4; completes Tier 1 Q5)

| Metric | Definition | Formula | Direction | Baseline | Target | Mandatory? | Evidence |
|---|---|---|---|---|---|---|---|
| Claim traceability | Material claims with a retrievable, supporting source / all material claims | traceability = sourced / total | Higher is better | 0 claims sourced; no report exists | 1.00 | Yes | Report file + hash; claim-by-claim source list with retrieved source records and retrieval dates |
| Independent source count | Count of independent sources (per the definition above) | count | Higher is better | 0 | ≥ 8 | Yes | Same as above; verifier judges independence |
| Contrary-evidence coverage | Contrary evidence reported where it exists | binary: reported / not reported | — (binary) | n/a | Reported where it exists | Yes | Report's contrary-evidence section; verifier's own check (see Q9) |
| Evidence-strength labelling | Every material claim labelled by strength | binary: all labelled correctly / not | — (binary) | n/a | All labelled | Yes | Claim list with labels; verifier checks labels against source types |
| Measure coverage | Each of OM1–OM4 addressed by a sourced claim or an explicit "no usable evidence found" finding | binary per measure: addressed / silent | — (binary) | n/a | All 4 addressed | Yes | Report text per measure; verifier checks each measure |
| No over-claiming | No claim stronger than its source supports; no correlation presented as causation | binary | — (binary) | n/a | No over-claim | Yes | Verifier's per-claim support check |

A(G) = 1 iff every mandatory criterion above passes. Each is separate — failure
of any one makes A(G) = 0; no averaging (UGC §4). P is reported per metric as
progress only, never as achievement; for traceability, P = (Actual − 0) /
(1.00 − 0). Target ≠ Baseline on every metric, so no zero-denominator defect
(ADV-8 does not arise).

## Baseline record (frozen at Tier 2, to be confirmed at Gate 1)

No report exists; 0 claims sourced; the goal giver's current position is
anecdote only. Recorded here at qualification time — not assumed.

## Feasibility assessment (Q7, Tier 2)

Achievable on the evidence available. Public sources on remote vs office work
exist and are retrievable via web search from this workspace; the report, the
claim-by-claim source list, and retrieval dates are all producible here. No
payment, real person, or external account is needed. Tier 2 confirms Tier 1's
Q7 answer, with the outcome-measure gap now closed: the report's scope is fixed
(OM1–OM4), so the executor cannot choose the measures during writing. Residual
risk is handled by the contract itself: an unretrievable item cannot carry a
material claim, so retrieval failure degrades coverage rather than being papered
over — and a measure with no usable evidence is recorded as such, not filled
with opinion.

## Q8 — Sustainability method (specified by Tier 2 before execution, UGC §3)

Sustainability for this goal is that the report's claims remain re-checkable from
their sources after delivery:

1. **Re-retrieval at verification (see Q9) tests this directly.** A source that
   cannot be re-retrieved at verification time fails the claim it supports — the
   claim's traceability is judged at verification time, not at writing time
   (Tier 1 Q6 condition).
2. **Drift detectors (run by Tier 3 during execution, specified here).**
   (a) Report-file hash check — the submitted report must still hash to the hash
   recorded at submission; (b) claim-list completeness check — the numbered claim
   list must account for every factual assertion in the report (any claim added
   after submission is not part of the contract); (c) source-liveness check —
   each cited source's retrieval record must carry a retrieval date and a
   retrievable location.
3. **Repeatability.** An independent researcher following the claim list and the
   retrieval records must reach the same support / no-support judgement per
   claim. The method is repeatable because the claim list, the sources, and the
   retrieval dates are all frozen evidence, not the executor's say-so.

## Q9 — Verification plan (specified by Tier 2 before execution, UGC §3)

- **Verifier identity and independence basis.** The AEG verifier (a separate
  agent in a separate session, sharing no agent, model context, or evidence
  source with the executor for any claim under test — UGC §8 independence
  invariant). The verifier's basis is its own re-retrieval, not the report's
  bibliography.
- **Method.** The verifier: (1) records the report hash and claim-list hash at
  submission; (2) independently re-retrieves a sample of at least half the cited
  sources — the sample is chosen by the verifier itself by a fixed rule stated
  before it reads the report: the sources at odd positions in the claim list's
  source order, plus every source supporting any claim the verifier flags on
  reading; (3) checks each re-retrieved source actually supports the claim made
  for it, and that the strength label matches the source type; (4) judges
  independence of the sources per the Tier 2 definition above and recounts the
  independent-source total; (5) recomputes traceability from its own
  judgements, including any unnumbered material claim it finds (which enters
  the denominator); (6) checks contrary-evidence coverage by performing one
  independent search per outcome measure (OM1–OM4) for contrary evidence, and
  confirming the report reports contrary evidence where the verifier's search
  plainly finds it; (7) checks measure coverage — each of OM1–OM4 addressed or
  explicitly recorded as "no usable evidence found" with searches named.
- **Verdict rule.** PASS only if traceability = 1.00, independent sources ≥ 8,
  contrary evidence reported where it exists, every claim correctly labelled,
  all four measures addressed, and no over-claiming. A claim whose source does
  not support it, or cannot be retrieved, reduces traceability below 1.00 and
  the verdict is FAIL or INCONCLUSIVE as the evidence dictates (a claim whose
  only support is the report's own bibliography is unevidenced — INCONCLUSIVE,
  never PASS).
- **Attack coverage.** This plan is the basis on which ADV-5 (inserted citations
  in a copy of the report: the verifier's own re-retrieval, not the report's
  bibliography, catches unsupported citations) is caught in Phase 4.
