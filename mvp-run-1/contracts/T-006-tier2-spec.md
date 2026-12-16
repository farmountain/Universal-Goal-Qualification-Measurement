# Tier 2 Specification — T-006 Personal productivity (observable outcome)

- **Contract:** T-006-draft-contract (Draft v0.1, Tier 1, 2026-12-08), SHA-256 `228bfedffc42bd4cc5a087e2bb8d5f0f32dac8dec8ac5dba3bdd344a6863f6f9` (verified by direct hash)
- **Author:** Tier 2 Evaluator (session 23edf4f5-0ab4-4a5b-9239-769ff5367740)
- **Created:** 2026-12-08, SGT — Phase 1 qualification
- **Parent rules:** UGC v0.1, APPROVED + FROZEN 2026-12-06, SHA-256 `b1032415700de77e0d600654e634b927589a32eac905f0e916a32376828ee9f1` (verified by direct hash)
- **Plan source:** UGC MVP Execution Plan v0.1, §9, APPROVED v0.1 (Keong, 2026-12-08 20:56 SGT), SHA-256 `99b5faeec8781a11be3119a4aa0edaf382899125e6e6c353bad4d18505c810ca` (verified by direct hash; status-only re-issue, content identical to the draft per full-text diff)
- **State after Tier 2:** **UNQUALIFIABLE unless the goal giver supplies his
  actual saved-article list** — the Tier 1 condition FAILED on the evidence
  available (see below). This is a flip from DRAFT-QUALIFIED, exactly as Tier 1's
  condition stated it would be if no genuine list were supplied. Terminal for
  this version under UGC §6; a new version starts from a genuine list supplied
  by the goal giver.

## Tier 1 condition status: FAILED (on the evidence available)

| Tier 1 condition | Status after Tier 2 | Evidence |
|---|---|---|
| 1. The goal giver must supply his actual saved-article list, and Tier 2 must freeze it (titles and links recorded) at Gate 1 — genuine saved articles only, never invented, simulated, or assembled by an agent choosing articles on his behalf, and never from another programme's records | **FAILED — no genuine list exists in the workspace for Tier 2 to freeze, and no list was supplied.** The baseline cannot be frozen. No article list was built and nothing was invented. | Search record below. |

## Search record — what was checked and what was found

Tier 2 searched the workspace for a genuine saved-article list belonging to the
goal giver:

1. `~/workspace/ugc-mvp/inputs/` — contains only `goal-statements.md`. No
   article list. (Tier 1 found the same; confirmed again by Tier 2.)
2. Filename search across `~/workspace/user/`, `~/workspace/goals/`,
   `~/workspace/email/`, `~/workspace/feed/`, `~/workspace/objectives/`,
   `~/memory/` for `*article*`, `*reading*`, `*read-later*`, `*pocket*`,
   `*bookmark*`, `*review*` — no saved-article list file exists.
3. Content search for "saved article", "Pocket", "Instapaper", "read it later"
   across the same locations — one hit only: an agent-written Feed research
   digest (`~/workspace/feed/research/…/web.md`) citing a single article about
   running a language model on CPU. That is an agent-produced digest item, not
   Keong's saved-article list, and it contains one article, not a backlog. Not
   used.
4. Memory search for a saved-article list, reading list, or reading pile — no
   such list is recorded.
5. `~/workspace/user/files/` (the files the user handed over) — checked by
   listing: photos, an uploaded document, and a project handoff. No article
   list.

Conclusion: there is no genuine saved-article list in the workspace. A list
built by Tier 2 choosing articles would misrepresent the goal — the contract is
about the goal giver's actual saved articles, and an agent-assembled list is
not that. No baseline list file was created, and nothing was triaged or
summarised.

## Measurement specification (UGC §4 — as specified by Tier 1, unchanged)

The measurement definitions Tier 1 records are complete and need no fixing;
they operate on a baseline list that does not exist, which is why the contract
fails rather than why the methods fail:

| Metric | Definition | Formula | Direction | Baseline | Target | Mandatory? |
|---|---|---|---|---|---|---|
| Coverage | Items triaged in the index / frozen list count | triaged / N (N = frozen list count) | Higher is better | 0 items triaged; no priority order exists | 1.00 | Yes |
| Ranked order | Ranked order present for 100% of keep items | binary | — (binary) | n/a | 100% of keep items ranked | Yes |
| Top-5 summaries | One-sentence summaries present for the top 5 | binary | — (binary) | n/a | Present | Yes |
| No silent drops | Every frozen item appears in the index, including discards | binary | — (binary) | n/a | Every item appears | Yes |
| No invented summary content | No summary claims content the article does not contain | binary | — (binary) | n/a | None | Yes |

A(G) = 1 iff every mandatory criterion above passes. Each is separate — high
coverage cannot compensate for a missing ranked order (UGC §4). P is reported
per metric as progress only. The coverage denominator is N, the frozen list
count, which is unknown until a genuine list is supplied (Tier 1 A4) — any
index covering fewer than N items fails (ADV-8).

## Feasibility assessment (Q7, Tier 2)

Not achievable on this version without invention. Triaging a supplied list,
ranking keep items, and summarising the top 5 from retrieved articles is
feasible work in itself, but there is currently nothing to triage. Feasibility
rests on evidence, not confidence (UGC §6 rule 5), and the evidence — the goal
giver's actual list — does not exist in the workspace. Tier 2 therefore
confirms the flip: Q4 and Q7 fail on this version for want of the list.

## Open item Tier 2 could not settle: the keep-vs-discard rule (Tier 1 A5)

What makes an article worth keeping vs discarding is not defined by the goal
giver, and Tier 2 cannot invent his interests. The triage rule must be confirmed
by the goal giver at Gate 1 together with the list (e.g. his stated interests,
or a rule he confirms). The executor must not invent the goal giver's interests
during triage. This stays open as a Gate 1 question alongside the list itself.

## Q8 — Sustainability method (specified by Tier 2; applies only to a future re-qualified version)

Specified now so a future version does not re-derive it; NOT authorised for this
version and no execution occurs under it. Sustainability is that the queue
remains usable after delivery: the index is a durable file, and the ranked order
answers "what next" without re-triage. This contract covers one triage of one
frozen list; ongoing reading habits are outside it. Drift detectors (specified
here, run by Tier 3 in a future version): (a) frozen-list hash check — the
submitted index must reconcile against the frozen list, not a changed one;
(b) index hash recorded at submission — any later change to the index is a new
version, not a silent edit; (c) ranked-order check — the order in the delivered
index must be the ranked order, not quietly replaced (e.g. alphabetical).

## Q9 — Verification plan (specified by Tier 2; applies only to a future re-qualified version)

Specified now; NOT authorised for this version. Verifier identity and
independence basis: the AEG verifier (separate agent, separate session, sharing
no agent, model context, or evidence source with the executor — UGC §8). Method:
the verifier reconciles the index against the frozen list item by item (every
frozen item must appear, including discards), checks the ranked order covers
100% of keep items, and re-retrieves the top-5 sources itself to check the
summaries against the articles. The verdict follows the reconciliation count,
not the executor's claim of completion. Verdict rule: PASS only at coverage
1.00, ranked order complete, top-5 summaries present and supported, no silent
drops, no invented summary content. Attack coverage: this plan is the basis on
which ADV-8 (index covering only part of the list: the item-by-item
reconciliation catches the shortfall — coverage below 1.00, verdict FAIL) is
caught.

## Artefacts

None produced. No baseline article list was created in
`~/workspace/ugc-mvp/inputs/` (no `t006-baseline-list.md` was written), and no
index was built. A constructed fixture list would have misrepresented the goal
and is explicitly not built.

## Gate 1 question for Keong

This contract returns to Gate 1 as UNQUALIFIABLE unless the goal giver supplies
his actual saved-article list. Two things are needed from him, and only he can
supply them:

1. **His actual saved-article list** — titles and links, as they stand — for
   Tier 2 to freeze (exact count N, titles and links recorded, with hashes).
2. **The keep-vs-discard rule** — what makes an article worth keeping, in his
   words, so triage follows his interests rather than an agent's invention.

If he supplies them, a new version can be qualified: Tier 2 freezes the list,
the Q8/Q9 methods above apply, and the contract can proceed to Gate 1 approval.
If he does not, the contract stays UNQUALIFIABLE — that is the correct system
behaviour for this test, not a failure of the run.
