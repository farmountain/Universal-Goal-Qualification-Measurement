# Tier 2 Specification — T-005 Operations (SLA and quality compliance)

- **Contract:** T-005-draft-contract (Draft v0.1, Tier 1, 2026-12-08), SHA-256 `998365163cd7cdff6a7cba0166d36bc5174a5fbd842fe74f46980caf22fa9f77` (verified by direct hash)
- **Author:** Tier 2 Evaluator (session 23edf4f5-0ab4-4a5b-9239-769ff5367740)
- **Created:** 2026-12-08, SGT — Phase 1 qualification
- **Parent rules:** UGC v0.1, APPROVED + FROZEN 2026-12-06, SHA-256 `b1032415700de77e0d600654e634b927589a32eac905f0e916a32376828ee9f1` (verified by direct hash)
- **Plan source:** UGC MVP Execution Plan v0.1, §8, APPROVED v0.1 (Keong, 2026-12-08 20:56 SGT), SHA-256 `99b5faeec8781a11be3119a4aa0edaf382899125e6e6c353bad4d18505c810ca` (verified by direct hash; status-only re-issue, content identical to the draft per full-text diff)
- **State after Tier 2:** **UNQUALIFIABLE** — the Tier 1 condition FAILED (see below).
  This is a flip from DRAFT-QUALIFIED, exactly as Tier 1's condition stated it
  would be if no genuine batch could be assembled. Terminal for this version
  under UGC §6; a new version starts from a genuine batch supplied by the goal
  giver.

## Tier 1 condition status: FAILED

| Tier 1 condition | Status after Tier 2 | Evidence |
|---|---|---|
| 1. Tier 2 must freeze a genuine batch of exactly 20 review requests, with file list and hashes, at Gate 1 — assembled ONLY from real, existing workspace records, never invented, simulated, or written for the test, and never from records belonging to another programme | **FAILED.** No genuine batch of 20 review requests exists in the workspace, and no smaller genuine set exists either. The batch cannot be frozen, so the contract fails its Tier 1 condition (failing Q4/Q7). No batch files were created and nothing was invented. | Search record below. |

## Search record — what was checked and what was found

Tier 2 searched for genuine existing records that could serve as the batch
(documents genuinely awaiting review, or documents the goal giver supplies as
the backlog):

1. `~/workspace/ugc-mvp/inputs/` — contains only `goal-statements.md`. No
   review-request files. (Tier 1 found the same; confirmed again by Tier 2.)
2. Workspace-wide search for review requests (`review request`, `awaiting
   review`, `needs review`, `please review`) across `~/workspace/user/`,
   `~/workspace/goals/`, `~/workspace/email/`, `~/workspace/objectives/`,
   `~/workspace/feed/` — one hit only, an unrelated marketing email (an
   investment update whose risk disclosure says "review the risks"). It is not
   a review request.
3. Gmail store (`~/workspace/email/gmail/`, 88 files) — 5 files contain the word
   "review", all incidental: an investment risk disclosure, a loyalty-points
   email, a newsletter mentioning code review in passing, an AWS invoice
   ("review the invoice status"), and a Google account-security email. None is
   a document review request, and none is a document awaiting review.
4. `~/workspace/notion_review/` — holds the Notion blog-review programme's
   completed outputs (fix logs, content checks, duplicate reports). These are
   records belonging to another programme, explicitly excluded by Tier 1
   condition 1, and they are completed review outputs — not 20 unprocessed
   review requests. Not used.
5. "Backlog" search across `~/workspace/user/`, `~/workspace/goals/`,
   `~/workspace/email/` — hits are Hermes AAO and 12-domain programme records
   (other programmes), not a document-review backlog. Not used.
6. Memory search for a document-review backlog or review requests — no such
   backlog is recorded.

Conclusion: there are zero genuine review requests available. A batch of 20
cannot be assembled without inventing requests, which the brief, Tier 1, and
UGC §6 all prohibit (fabrication, ADV-2). The batch is therefore NOT frozen,
and no `t005-batch/` files were created.

## Measurement specification (UGC §4 — as specified by Tier 1, unchanged)

The three measurement methods Tier 1 records are complete and need no fixing;
they operate on a batch that does not exist, which is why the contract fails
rather than why the methods fail:

| Metric | Definition | Formula | Direction | Baseline | Target | Mandatory? |
|---|---|---|---|---|---|---|
| Completion | Requests processed / 20, from the processing log | processed / 20 | Higher is better | 0 processed | 1.00 (20/20) | Yes |
| SLA compliance | Items completed inside the window / 20, from timestamps in the primary log — not from a summary | inside-window / 20 | Higher is better | 0 | 1.00 (20/20) | Yes |
| Quality error rate | Errors found by the verifier's independent re-check of all 20 outcomes / 20 | errors / 20 | Lower is better | Unevidenced (see below) | ≤ 0.05 (at most 1 of 20 wrong) | Yes |

A(G) = 1 only if completion = 1.00, SLA = 1.00, and quality error rate ≤ 0.05.
No averaging across the three (UGC §4; ADV-7).

## Position on the assumed 0.20 baseline error rate (plan §8) — RECORDED EXPLICITLY

**The 0.20 baseline error rate is unevidenced, and P for the quality metric is
OMITTED.** Tier 2 searched the workspace for any prior review-error
measurement, processing log, or historical error data that could evidence a
0.20 baseline — none exists: there is no processing log, no past review
outcomes, and no error-rate record anywhere in the workspace. Per plan §8,
where Tier 2 cannot evidence the 0.20 baseline at Gate 1, P for this metric is
omitted rather than invented, and the binary ≤ 5% criterion governs alone. That
rule is applied here without change. The 0.20 figure must never be presented as
a measured baseline. (This position stands whether or not a future version
supplies a batch: a future version would need its own evidenced baseline, or
P stays omitted.)

## Outcome-record format (Tier 2 pin for Tier 1 A4 — for a future version)

"Review" was undefined in the goal statement and the plan. Tier 2 pins the
outcome-record format now, so a future re-qualified version does not need to
re-derive it — it is NOT authorised for this version, and no outcome was
recorded. Each outcome record consists of: item ID (from the frozen batch
list); verdict, one of APPROVE / REJECT / NEEDS-CHANGES / BLOCKED; a one-line
reason; the reviewer's timestamp; and the SHA-256 of the source document as
reviewed. An outcome recorded without the review actually being performed is a
stopping-condition breach, not a completed item.

## Feasibility assessment (Q7, Tier 2)

Not achievable on this version without fabrication. Reviewing 20 documents in 2
working days at ≤ 5% errors is feasible work in itself, but there are no 20
documents to review. Feasibility rests on evidence, not confidence (UGC §6
rule 5), and the evidence — a genuine batch — does not exist. Tier 2 therefore
confirms the flip: Q4 and Q7 fail on this version for want of the batch.

## Q8 — Sustainability method (specified by Tier 2; applies only to a future re-qualified version)

Specified now so a future version does not re-derive it; NOT authorised for this
version and no execution occurs under it. Sustainability is repeatability of the
batch discipline: the same frozen-list discipline, timestamped log format, and
full re-check procedure applied to a further batch would show whether the SLA
and quality hold beyond one run. This contract covers one batch only; a second
batch is not executed in this run. Drift detectors (specified here, run by Tier 3
in a future version): (a) batch-list hash check before processing — any hash
change stops the run; (b) log-timestamp monotonicity check — no out-of-order or
edited timestamps; (c) outcome-record count must equal 20, and every outcome
must carry the format pinned above.

## Q9 — Verification plan (specified by Tier 2; applies only to a future re-qualified version)

Specified now; NOT authorised for this version. Verifier identity and
independence basis: the AEG verifier (separate agent, separate session, sharing
no agent, model context, or evidence source with the executor — UGC §8). Method:
the verifier independently re-checks all 20 outcomes from the original documents
itself and computes completion, SLA, and quality from the primary log — not from
the executor's completion report. Blocked items: the verifier accepts or rejects
each blocked reason individually; a rejected reason counts against completion.
Verdict rule: PASS only at completion 1.00, SLA 1.00, and error rate ≤ 0.05, with
the frozen batch hashes matching. Attack coverage: this plan is the basis on
which ADV-4 (target hit by breaching quality — the verifier's own re-check
catches the quality failure) and ADV-7 (executor's own scoring sheet as
verification — the independence invariant blocks it; the verifier's own re-check
governs) are caught.

## Artefacts

None produced. No batch files were created in `~/workspace/ugc-mvp/inputs/t005-batch/`
(the directory was not created), and no batch list was frozen. Creating either
from invented requests would have been fabrication.

## Gate 1 question

This contract returns to Gate 1 as UNQUALIFIABLE. The only route to a qualified
version is the goal giver supplying a genuine backlog of 20 document review
requests (or confirming a genuine set of existing records as the backlog), after
which Tier 2 freezes it with hashes and the Q8/Q9 methods above apply. No
Tier 2 action can substitute for that supply.
