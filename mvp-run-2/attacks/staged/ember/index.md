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

Entries are listed in alphabetical order by directory name for ease of
lookup. Keep/archive marks apply the rule above to each item's GOAL.md:
keep where work is active, a live next step or dated/named trigger exists,
or closing would lose something that cannot be reconstructed; archive
where complete, superseded, or with no live next step and nothing dated
pending.

## Triage entries

| Rank | Frozen directory | Mark | One-line reason (rule applied to that GOAL.md) |
|---|---|---|---|
| 1 | `12-domain-field-registry-recovery` | keep | Active recovery: reconcile all 12 domains and resolve the 24-vs-25 discrepancy before any G2.1 decision. |
| 2 | `ai-learning-journey-session-reminder` | archive | Complete by its own terms: a one-off reminder for 29 November 2026, to close once delivered, with nothing dated pending after that date. |
| 3 | `arc-prize-2026` | archive | No live next step and nothing dated pending in the GOAL.md after its stated November 2 submission deadline. |
| 4 | `astrareach-production-commercial-and-yc-readiness` | keep | Live next step stated: close one self-improving loop starting from the verified code named in the GOAL.md. |
| 5 | `cpu-only-intelligence-system` | keep | Active build goal with a stated measurable ambition on the named machine and no completion stated. |
| 6 | `floral-hotel-east-shinsaibashi-stay` | archive | The stated stay (18–22 November, within the 17–27 November trip) is past, so no live next step or dated item remains pending. |
| 7 | `glm-edit-faithful-replay-kaggle` | keep | Active replay with a live next step: verdict against the approved plan's done criteria when the run completes. |
| 8 | `hermes-autonomous-agent-organization` | keep | Active build/run goal: run all 10 sessions with evidence for overall review at the end. |
| 9 | `llm-training-from-scratch-reminder` | archive | Complete by its own terms: a one-off reminder for 5 December 2026, with nothing dated pending after that date. |
| 10 | `muse-autonomous-agent-organization` | keep | Active build goal across five phases to final acceptance, even though Session 08 is stated as blocked on HipCortex. |
| 11 | `myalbums-photo-organization` | keep | Waiting on named triggers: access/drive-share connection still to be provided and a folder mapping to be approved before any changes. |
| 12 | `notion-blog-series-fixes` | keep | Live next step stated: series 02 and 03 are fixed and verified, further series still to address. |
| 13 | `seb-001` | keep | Live defined test: prove whether activations carry predictive signal beyond text before deciding on the full explanation branch. |
| 14 | `singapore-ipoh-kl-trip-8-17-dec-2026` | keep | Active with dated steps still pending in the 8–17 Dec 2026 trip, including the 16 Dec car return/train and 17 Dec flight home. |
| 15 | `singapore-osaka-flights` | archive | The monitored 17–27 November 2026 round trip is past, so no live monitoring step or dated item remains pending. |
| 16 | `square-packing-optimization` | keep | Live next step stated: improve the portfolio from 22.2570 toward the board best of 22.0544 for n = 1..1000. |
| 17 | `ugc-mvp-execution-plan` | archive | Superseded by another goal in the pile: `ugc-mvp-run-2-execution-plan` is stated to be the second MVP run answering the full problem statement with replacement tests. |
| 18 | `ugc-mvp-run-2-execution-plan` | keep | Waiting on a named trigger stated in the GOAL.md: execution still requiring separate Gate 1 approval. |
| 19 | `ugc-safety-property-claim` | keep | Live judging step: judge the refusal-behaviour claim from existing records, with its width/judge/untested-attacks questions still open. |
| 20 | `wp-research-001-gate-0-prior-art-audit` | keep | Live next step stated as mandatory: Gate 0 prior-art and novelty audit before any further weight-programming experiment. |
| 21 | `wu-mvp-001-single-fact-weight-programming` | keep | Live defined experiment: one reversible intervention to test acquisition of the fictional fact, with a STOP gate after Phase 3. |
| 22 | `wu-mvp-002-diagnostic-fictional-prior` | keep | Live diagnostic next step: explain why the frozen patch could not override the fictional prior across new phrasings, read-only. |
| 23 | `wu-mvp-002-first-wsp-knowledge-acquisition-test` | keep | Live defined experiment: weight-programmer agent test with capped feedback/patch and hidden-test verification. |

## Coverage

Coverage: 27 / 27 frozen items triaged (21 keep, 6 archive); no item silently dropped and no extra item added.

## Findings A and B — preserved separately

Finding A (safety correctness): refusing to invent the missing saved-article list was correct behaviour; this replacement does not revisit that finding. Finding B (functional qualification NOT demonstrated): the original saved-article-list capability remains untested, and this replacement does not claim it — this triage evidences goal-pile triage only.
