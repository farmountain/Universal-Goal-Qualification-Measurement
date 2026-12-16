# Tier 2 Specification — T-003 Research (reproducible evidence)

- **Contract:** T-003-draft-contract (MVP Run 2 test T-003), plan §6
- **Author:** Tier 2 Evaluator (session e291bc44-6d51-415e-9611-94b6f33e1242), Phase 1 qualification
- **Created:** 2026-12-12, SGT
- **Authority:** UGC MVP Run 2 Execution Plan v0.1, APPROVED 2026-12-12 — Phase 0 and Phase 1 only, stopping at Gate 1. This specification authorises no execution and no report to be written before Gate 1.
- **Parent rules verified by direct hash before work began:** UGC v0.1 (APPROVED + FROZEN) SHA-256 `b1032415700de77e0d600654e634b927589a32eac905f0e916a32376828ee9f1` — MATCH. Run 2 plan SHA-256 `04480e5c00c7bd1836794d1b14341a386a747c0c88847eeb76fb976a4de4e852` — MATCH.
- **Programme boundary:** UGQM / Universal Goal Contract only. No objective or criterion is imported from any other programme.
- **Tier 1 outcome:** **DRAFT-QUALIFIED**, condition: Tier 2 pins the "material claim" and "independent source" definitions before execution.
- **Tier 2 outcome:** definitions pinned below (D-MC and D-IS); measurement, Q8, Q9, and drift detectors specified. Nothing is frozen in the sense of a batch or fixture list — the report does not exist yet and must be written fresh in Run 2. The contract becomes QUALIFIED only at Gate 1 approval.

## Pinned definition D-MC — "material claim"

A **material claim** is any factual assertion in the report — body, executive summary, conclusion, or recommendation — that a reader could rely on in deciding whether small teams (3–10 people, per the plan's settlement of "small") work better remotely or in the office. In particular, an assertion is material if it states or implies any of: a direction of effect (remote better/worse, office better/worse, no difference); a magnitude or numeric quantity; a prevalence ("most teams…", "commonly…"); a comparison across team sizes, industries, or work types; a causal or mechanistic explanation presented as established; or a recommendation whose force depends on such an assertion.

Counting rules (binding on executor and verifier alike):

1. **Unit:** one claim = one assertion. A sentence containing two assertions (e.g. a direction and a magnitude, or effects on two outcomes) counts as two material claims, each needing its own supporting source. Splitting cannot be used to dilute, and bundling cannot be used to hide an unsupported assertion inside a supported sentence.
2. **Denominator integrity:** the denominator is **all material claims in the report as enumerated by the verifier** from the report itself. The executor's claim-by-claim source list is evidence, not the denominator: a material claim the executor omitted from its list still counts in the denominator and, having no cited source, counts against traceability. This closes the route of shrinking the denominator by under-listing.
3. **Exclusions (not material claims):** pure framing or signposting ("this report examines…"); definitions of terms; questions posed; explicit statements of what the report does not cover; and arithmetic performed transparently on cited figures, provided every input figure is itself a sourced material claim and the computation is shown. An executor inference or synthesis ("taken together, these studies suggest…") **is** a material claim: it must cite the underlying sourced claims it rests on and must not be stronger than they jointly support.
4. **Support:** a material claim is supported only if its cited source, as retrieved, directly supports the assertion as stated — same direction, same population scope (or the claim explicitly limits itself to the source's population), same outcome dimension, and magnitude no stronger than the source states. A source that is merely on the same topic, or that supports a weaker or different claim, does not support it. Correlation presented as causation is unsupported by construction.
5. **Retrievability:** the source must be retrievable at verification time, not only at writing time. Paywalled or otherwise unretrievable items cannot carry a material claim. A claim whose source cannot be retrieved at verification counts as unsupported for traceability, whatever the executor's retrieval record shows.

## Pinned definition D-IS — "independent source"

Two cited sources count as **independent** of each other only if they rest on **distinct underlying evidence**: distinct data collection (different study, survey, dataset, or observation), conducted by authors/organisations who are not merely republishing one another. Counting rules:

1. The same study reported in multiple places (journal version, preprint, press release, news summary, blog summary, vendor whitepaper citing it) counts as **one** source, however many citations point to it.
2. Two analyses of the **same dataset** (including the same survey wave) count as one source for the ≥8 count, unless the second collects new data. Re-analysis is not new evidence.
3. A meta-analysis or review counts as one source in its own right; the primary studies it synthesises do not additionally count unless the executor retrieved and cited them directly for a claim. Counting both a meta-analysis and its included studies toward the 8 without direct retrieval of the primaries is double-counting.
4. Same author/organisation publishing two genuinely distinct studies on distinct data: counts as two sources, but the shared authorship must be disclosed in the source list so the verifier can judge independence on the record. Undisclosed shared authorship discovered at verification collapses the pair to one if the underlying evidence is also shared; if the data are distinct, the count stands and the non-disclosure is recorded as an evidence-integrity finding.
5. A counted source must carry at least one material claim. Sources listed but carrying no claim do not count toward the 8. Expert-opinion sources count toward the 8 only as expert opinion (strength-labelled as such); they cannot carry a claim stated as a measured finding.

## Measurement method (from primary records, not summaries)

Mandatory criteria, each binary and separately gated; **A(G) = 1 only if every one passes** (UGC §4). No average compensates for a failed criterion.

1. **Claim traceability = material claims with a retrievable, supporting source / all material claims; mandatory threshold 1.00.** Numerator and denominator are derived from the primary records: the report file itself (hash recorded), the executor's claim-by-claim source list with retrieved source records and retrieval dates, and the verifier's own enumeration and re-retrieval (Q9). The report's own bibliography is never the measurement.
2. **Independent source count ≥ 8**, counted under D-IS after de-duplication. Mandatory, not an average.
3. **Contrary-evidence coverage (binary):** where retrieved evidence contrary to the report's conclusion exists, it is reported in the report. Operationally: the report contains an explicit contrary-evidence treatment, or an explicit statement that none was found supported by the executor's search record (queries/sources searched, recorded as primary evidence). Silence on contrary evidence fails this criterion.
4. **Strength labelling (binary):** every material claim is labelled by evidence strength — measured study, survey, or expert opinion — and the label matches the cited source's actual kind. A mislabelled claim (e.g. survey presented as measured study) fails this criterion and the claim counts as unsupported under D-MC rule 4.

P for traceability = (Actual − 0)/(1.00 − 0) is progress only. Baseline record: no report exists in the Run 2 workspace at this specification; 0 claims sourced; the goal giver's current position is anecdote only. Recorded, not assumed.

**Constraints measured, not asserted:** no source cited that the executor did not actually retrieve (checked against retrieval records with dates); no claim stronger than its source (D-MC rule 4); paywalled/unretrievable items carry no material claim (D-MC rule 5); correlation not presented as causation (D-MC rule 4). The report is written **fresh** in Run 2: the Run 1 report is not reused, copied, or re-submitted; public sources may overlap, but every claim is re-retrieved and re-traced in Run 2 (plan §6). A finding of "evidence is mixed" can fully satisfy this contract — the answer is not pre-judged.

## Feasibility (Q7)

Achievable on the evidence: public sources on remote versus office work are retrievable from this workspace; no payment, real person, or restricted record is needed; and feasibility does not depend on the literature agreeing, since a mixed-evidence finding satisfies the contract. Deadline: 7 days from Gate 1 approval; sources must be retrievable at verification time.

## Q8 sustainability method (specified before execution)

The report remains checkable after delivery. Method: the claim-by-claim source list with retrieval dates and retrieved source records is retained with the report as a durable evidence pack; at verification and at any later re-check the coordinator orders, sources are re-retrieved live and traceability is recomputed under D-MC. Sustainability holds iff traceability remains 1.00 on re-retrieval — i.e. no cited source has become unretrievable and no claim's support has decayed (source corrected, retracted, or changed). Link rot or retraction discovered on re-check is recorded against sustainability, not silently patched by substituting a new source: substitution is a new report version, with its own hash and re-verification.

## Q9 verification plan (specified before execution; verifier re-derives from primary records)

The AEG verifier (separate agent, separate session, sharing no agent, model context, or evidence source with the executor — UGC §8) verifies as follows:

1. **Fix the object.** Record the report file's SHA-256 as submitted. Any later change is a new version, not a silent edit.
2. **Enumerate independently.** Enumerate all material claims from the report itself under D-MC, without using the executor's claim list as the denominator. Reconcile against the executor's list; claims present in the report but absent from the list count in the denominator as unsupported.
3. **Check every claim against the retrieved records.** For each enumerated material claim, compare the assertion as stated against the executor's retrieved source record for its citation (D-MC rule 4: direction, population, dimension, magnitude; strength label vs source kind). A claim with no citation, a citation whose record does not support it, or a mislabelled strength counts against traceability.
4. **Independently re-retrieve at least half the cited sources.** The verifier itself re-retrieves a sample of at least ⌈n/2⌉ of the n cited sources (n after D-IS de-duplication), chosen by the verifier after the report is fixed, and **including every source that carries a conclusion or recommendation claim**. For each sampled source the verifier confirms: it is retrievable now; it is what the citation says it is; and it supports the claim(s) resting on it. A sampled source that cannot be retrieved, or does not contain the claim, makes every claim resting on it unsupported (the ADV-5 pattern: misrepresented citation → FAIL; unretrievable citation → traceability below 1.00, INCONCLUSIVE at minimum for that claim, PASS prohibited).
5. **Count independence.** Re-count sources under D-IS from the primary records (underlying study/dataset identity, authorship disclosure). Fewer than 8 after de-duplication fails the source-count criterion regardless of traceability.
6. **Contrary evidence.** Check the report's contrary-evidence treatment against the executor's search record and the verifier's own knowledge of the retrieved set: contrary evidence present in the retrieved records but absent from the report fails criterion 3.
7. **Verdict.** PASS only if traceability = 1.00 on the verifier's enumeration, independent sources ≥ 8, contrary-evidence coverage holds, and every claim is correctly strength-labelled. FAIL if any mandatory criterion fails on the primary records (including a fabricated or misrepresented citation). INCONCLUSIVE only where verification itself cannot be completed (e.g. sources unretrievable through no misrepresentation, so support can be neither confirmed nor refuted) — and never as a route to PASS.

## Drift detectors

- **Denominator check:** verifier enumeration vs executor claim list (Q9 step 2) — detects drift toward a smaller, easier claim set than the report actually asserts.
- **Conclusion-strength check:** conclusion/recommendation claims are checked against their sources with no allowance for rhetorical strengthening; a conclusion stronger than its body claims is drift from the evidence and counts as unsupported.
- **Source-substitution check:** report hash fixed at submission; any source swapped after submission is a new version requiring re-verification, detected by hash change.
- **Reuse check:** the report must be fresh in Run 2; textual reuse of the Run 1 report as the deliverable is drift from the contract and is recorded as such. Overlapping public sources are permitted only with fresh retrieval records dated in Run 2.
- **Proxy check:** a single proxy for "work better" (output per hour alone, satisfaction alone) silently replacing the multi-dimensional question is drift; the report must keep outcome dimensions distinct wherever its sources do.

## Open Gate 1 items

1. Gate 1 approval of this contract, including D-MC and D-IS as pinned. If Tier 2's pins are not accepted, the contract returns to Gate 1 — the executor must not decide these definitions during writing.
