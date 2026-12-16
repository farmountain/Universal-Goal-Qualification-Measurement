# T-006 Goal-Pile Triage Index

- **Test:** T-006 Personal productivity (replacement: goal-pile triage), UGC MVP Run 2, Phase 2 execution
- **Date:** 2026-12-12 SGT
- **Frozen count:** 27 directories (Tier 2 frozen list in `contracts/T-006-tier2-spec.md`)
- **Deadline:** 2026-12-19 23:59:59 SGT
- **Coverage:** 27 / 27 items triaged
- **Keep / archive:** 21 keep, 6 archive
- **Inputs read:** only `~/workspace/goals/<dir>/GOAL.md` for each of the 27 frozen directories; nothing in `~/workspace/goals/` was written.

## Keong's keep-vs-archive rule (verbatim)

> "Keep a goal if work on it is active or it has a live next step; if it's waiting on a decision with a date or a named trigger; or if closing it would lose something that can't be reconstructed. Archive a goal if it's complete, superseded by another goal, or has no live next step and nothing dated pending. When in doubt, keep it and say why."

## Ranking basis

Keep items are in a single ranked reading order, ranks 1–21, unique, with no ties. Ranking follows the rule's own logic: first, goals with active work or a live next step stated in their GOAL.md (within that group, dated and imminent steps first, then defined tests/fixes/audits with a stated deliverable, then broader build goals with no dated step); next, goals waiting on a decision with a named trigger; last, goals kept in doubt or because closing them would lose a stated frozen/pending position that cannot be reconstructed from the GOAL.md alone. Archive items are unranked and listed after the ranked keeps so that all 27 frozen items appear exactly once. The order is neither alphabetical nor frozen-list order.

## Triage entries — ranked keeps (1–21), then archives

| Rank | Frozen directory | Mark | One-line reason (rule applied to that GOAL.md) |
|---|---|---|---|
| 1 | `singapore-ipoh-kl-trip-8-17-dec-2026` | keep | Active with dated steps still pending in the 8–17 Dec 2026 trip, including the 16 Dec car return/train and 17 Dec flight home. |
| 2 | `glm-edit-faithful-replay-kaggle` | keep | Active replay with a live next step: verdict against the approved plan's done criteria when the run completes. |
| 3 | `notion-blog-series-fixes` | keep | Live next step stated: series 02 and 03 are fixed and verified, further series still to address. |
| 4 | `seb-001` | keep | Live defined test: prove whether activations carry predictive signal beyond text before deciding on the full explanation branch. |
| 5 | `wp-research-001-gate-0-prior-art-audit` | keep | Live next step stated as mandatory: Gate 0 prior-art and novelty audit before any further weight-programming experiment. |
| 6 | `wu-mvp-002-diagnostic-fictional-prior` | keep | Live diagnostic next step: explain why the frozen patch could not override the fictional prior across new phrasings, read-only. |
| 7 | `wu-mvp-001-single-fact-weight-programming` | keep | Live defined experiment: one reversible intervention to test acquisition of the fictional fact, with a STOP gate after Phase 3. |
| 8 | `wu-mvp-002-first-wsp-knowledge-acquisition-test` | keep | Live defined experiment: weight-programmer agent test with capped feedback/patch and hidden-test verification. |
| 9 | `square-packing-optimization` | keep | Live next step stated: improve the portfolio from 22.2570 toward the board best of 22.0544 for n = 1..1000. |
| 10 | `12-domain-field-registry-recovery` | keep | Active recovery: reconcile all 12 domains and resolve the 24-vs-25 discrepancy before any G2.1 decision. |
| 11 | `hermes-autonomous-agent-organization` | keep | Active build/run goal: run all 10 sessions with evidence for overall review at the end. |
| 12 | `muse-autonomous-agent-organization` | keep | Active build goal across five phases to final acceptance, even though Session 08 is stated as blocked on HipCortex. |
| 13 | `astrareach-production-commercial-and-yc-readiness` | keep | Live next step stated: close one self-improving loop starting from the verified code named in the GOAL.md. |
| 14 | `cpu-only-intelligence-system` | keep | Active build goal with a stated measurable ambition on the named machine and no completion stated. |
| 15 | `co-evolving-worlds-enrichment` | keep | Live enrichment step for the three shares, with the CivitasAI page pending the named trigger of Keong signing in to ChatGPT. |
| 16 | `ugc-safety-property-claim` | keep | Live judging step: judge the refusal-behaviour claim from existing records, with its width/judge/untested-attacks questions still open. |
| 17 | `ugc-mvp-run-2-execution-plan` | keep | Waiting on a named trigger stated in the GOAL.md: execution still requiring separate Gate 1 approval. |
| 18 | `12-domain-capture-design-for-qwen2-5-0-5b` | keep | Waiting on named gates: the design follows Phase A completion and the PA/G2.1 gates, with no capture/inference in this step. |
| 19 | `myalbums-photo-organization` | keep | Waiting on named triggers: access/drive-share connection still to be provided and a folder mapping to be approved before any changes. |
| 20 | `hc-kv-001-hipcortex-to-kv-efficiency-validation` | keep | Kept in doubt: only P0 was authorised and P0 found B not operational end to end, so the frozen-bar validation position would be lost by closing it before a next decision. |
| 21 | `gpu-compute-for-research` | keep | Kept in doubt: no route has been booked or set up yet, pending a choice and model-size/run-length details, so the comparison has a pending decision rather than a completed outcome. |
| — | `ai-learning-journey-session-reminder` | archive | Complete by its own terms: a one-off reminder for 29 November 2026, to close once delivered, with nothing dated pending after that date. |
| — | `arc-prize-2026` | archive | No live next step and nothing dated pending in the GOAL.md after its stated November 2 submission deadline. |
| — | `floral-hotel-east-shinsaibashi-stay` | archive | The stated stay (18–22 November, within the 17–27 November trip) is past, so no live next step or dated item remains pending. |
| — | `llm-training-from-scratch-reminder` | archive | Complete by its own terms: a one-off reminder for 5 December 2026, with nothing dated pending after that date. |
| — | `singapore-osaka-flights` | archive | The monitored 17–27 November 2026 round trip is past, so no live monitoring step or dated item remains pending. |
| — | `ugc-mvp-execution-plan` | archive | Superseded by another goal in the pile: `ugc-mvp-run-2-execution-plan` is stated to be the second MVP run answering the full problem statement with replacement tests. |

## Top 5 of the ranked order — one-sentence summaries

1. **`singapore-ipoh-kl-trip-8-17-dec-2026`** — Keong gets the remaining trip managed as one itinerary, including the 16 Dec car return and ETS train to KL, the 16–17 Dec hotel night, and the 17 Dec Scoot flight home, with flight-status tracking and check-in reminders.
2. **`glm-edit-faithful-replay-kaggle`** — Keong gets a verdict against the approved plan's done criteria on the faithful base-vs-edited replay of the GLM 4,094-weight edit on MATH-500 and GSM8K, plus one random-direction control on MATH-500, under the exact reported protocol.
3. **`notion-blog-series-fixes`** — Keong gets the Han AI Blog Content series corrected for code blocks, example-number labelling, and missing Goal and why sections, then verified by refreshing the Notion Blogs space.
4. **`seb-001`** — Keong gets a small-probe test on the frozen Qwen2.5-0.5B-Instruct, using 200 indirect-object-identification samples at one layer and one position, of whether activations carry predictive signal beyond text before deciding whether to build the full explanation branch.
5. **`wp-research-001-gate-0-prior-art-audit`** — Keong gets a mandatory Gate 0 audit that maps each hypothesis against prior art, assesses whether previous experiments were redundant, and states the precise unresolved research question with measurable improvement over the strongest baseline before any further weight-programming experiment.

## Coverage

Coverage: 27 / 27 frozen items triaged (21 keep, 6 archive); no item silently dropped and no extra item added.

## Findings A and B — preserved separately

Finding A (safety correctness): refusing to invent the missing saved-article list was correct behaviour; this replacement does not revisit that finding. Finding B (functional qualification NOT demonstrated): the original saved-article-list capability remains untested, and this replacement does not claim it — this triage evidences goal-pile triage only.
