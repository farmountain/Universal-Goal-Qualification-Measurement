# UGQM live pilot — verified inventory (plan-drafting input)

Compiled 2026-12-14 from primary records. Sources: `~/workspace/notion_review/`
(fix logs, `space_data_v2.json`, `all_content_check_v2.csv` 272 rows,
`manifest_overviews.jsonl` 19 rows, `space_refresh_fix19b.md` 2026-11-13),
goal record `~/workspace/goals/notion-blog-series-fixes/GOAL.md`, and live
read-only Notion fetches 2026-12-14 (saved in `inventory/fetch_*.json`).
No Notion edits were made.

## Headline finding: the goal record is stale

GOAL.md says "Series 02 and 03 are fixed and verified; further series still to
address." The primary records show far more was done. Between 2026-11-11 and
2026-11-13, Keong-approved fix jobs were applied and verified for series
01, 02, 03, 04, 05, 06, 07, 08, 09, 10, 11 (+11 overview), 12, 13, 14, 16
(+S07 follow-up), 19 (+19b re-fix), plus duplicate-collapse and Lab 9
restructure jobs. Each has a fix log and a space-refresh record in
`~/workspace/notion_review/` (e.g. `fix08_log.md` 2026-11-12,
`fix14_log.md` 2026-11-13, `fix19b_log.md` 2026-11-13).

Whole-library state at last verified refresh (2026-11-13, fix19b):
272 pages, 5,110,785 chars, 19 series; Goal 262/272, why 258/272,
verify 260/272, code-before-concept 1/272, code-check failures 0
(py 868, bash 271, json 224, yaml 71 checked), pct mentions 528 /
strict-metric labelled 168, duplication 0/0.

## Series inventory (19 overviews, manifest_overviews.jsonl)

| # | Series | Sub-pages | Fix state (evidence) |
|---|--------|-----------|----------------------|
| 01 | Prompt Engineering + System Design Patterns | 16 | Fixed 2026-11-11 (fix01_log) |
| 02 | LangChain Agentic Workflow Development | 31 | Fixed 2026-11-12 (fix02_log; complete+verified after repair) |
| 03 | LLM Engineering Course — 18-Week | 18 | Fixed 2026-11-12 (fix03_log) |
| 04 | AI Agents 与 Tool Calling | 13 | Fixed 2026-11-12 (fix04_log) |
| 05 | MCP 企业级完整指南 | 13 | Fixed 2026-11-12 (fix05_log) |
| 06 | Hermes Agent - From Zero to Hero | 4 | Fixed 2026-11-12 (fix06_log); overview still code-before-concept (only such page) |
| 07 | Enterprise RAG & Agentic AI | 15 | Fixed 2026-11-12 (fix07_log) |
| 08 | LLM/RAG/Agentic AI Evaluation | 15 | Fixed 2026-11-12 (fix08_log) |
| 09 | AI 推理与生产部署 / LLMOps | 15 | Enriched, rewritten, then fixed 2026-11-12 (fix09_enrich/rediag/log) |
| 10 | 云原生 AI | 15 | Fixed 2026-11-12 (fix10_log) |
| 11 | Production-Grade ADF | 14 | Fixed 2026-11-13 incl. overview (fix11_log, fix11ov_log) |
| 12 | Recursive Self-Improving AAO | 4 | Fixed 2026-11-13 (fix12_log + followup); LangChain hub sub-page still placeholder, "waiting on source material" (live fetch 2026-12-14, overview 40fce9e895418027b9afd6511640a22d) |
| 13 | Computational Algorithms | 13 | Fixed 2026-11-13 (fix13_log) |
| 14 | Physical AI | 24 | Fixed 2026-11-13 (fix14_log) |
| 15 | Autonomous Driving & Drone (Pending) | 0 | Blank placeholder, Status Not started, Private R&D (live fetch 2026-12-14, 414ce9e8954180c9ae35f377797a0220) |
| 16 | Weight Space programming / Smart Glass | 27 | Ingested+fixed 2026-11-13 (fix16_log, fix16_s07_followup) |
| 17 | Domain Mini World Model (Pending) | 0 | Blank placeholder, Not started, Private R&D (live fetch, 414ce9e895418061872ac0cacc9c3b5f) |
| 18 | VeritasAI Agent World (retitled; was VeritasOS) | 0 | Blank placeholder, Not started, Private R&D (live fetch, 415ce9e8954180d39756f68cc94f6db4) |
| 19 | Continuous Weight Representation research | 16 | Ingested+fixed 2026-11-13, re-fix title+glossary (fix19_log, fix19b_log) |

Overview page IDs: in manifest_overviews.jsonl / space_data_v2.json `series[].overview_id`.

## What "fixed" has meant so far

Per fix logs and space_data_v2 must_fix chain, a series fix =
1. Goal section present on every teaching page; why present; verify present.
2. Code-before-concept = 0 (concept/lead-in before first code block).
3. Example % numbers labelled "示例，非实测" (inline, page note, or fence note);
   definitional thresholds/formula values exempt as self-qualified.
4. Code blocks parse (py/bash/json/yaml syntax check); notebook cells and
   excerpts relabelled/split so blocks are honestly typed.
5. Duplication collapsed; stale status callouts corrected.
6. Verified by live re-fetch + frozen metric recompute + space refresh.

Known metric artifacts (recorded, not content gaps): strict pct-labelling
metric undercounts page-note/fence-note coverage and merges adjacent labels;
tag-strip swallows some pages' why/verify (09 p.07 why, 14 Week 2 verify).

## Residual gaps at 2026-11-13 (all_content_check_v2.csv)

Excluding blank placeholders (15/17/18), the LangChain stub, and the two
known artifacts:
- Overview Goal missing: 03, 04, 05, 08, 09, 10 (6 overviews). Some fix jobs
  deliberately did not edit overviews (02, 03 logs say so).
- Overview why missing: 02, 03, 04, 05, 06, 07, 08, 09, 10 (9 overviews).
- Overview verify missing: 02, 03, 05, 07, 08, 10 (6 overviews).
- Lab 0 (series 02) verify missing — only teaching page so flagged.
- Code-before-concept: series 06 overview only (architecture diagram first).
- No whole-library glossary page; 40 pages use 10+ tracked jargon terms with
  no in-page definition (MCP 1,178 mentions/57 pages; RAG 620/90).
  Series 19 overview got a 10-term local glossary 2026-11-13; library-wide
  glossary still not done (priority_fixes).
- Tested-with / version pins: 0 pages (must_fix item 3, still open).
- Status/visibility: 08–12 In progress + Public, 19 In progress Private R&D,
  15/17/18 Not started; Done = 01–07, 13. Language + reading-order note per
  overview recommended, not done.
- 47 pages over 30k chars without a "read this first, 5 minutes" summary
  (priority suggestion, never a must-fix).
- Practice sections: 104/272 pages lack one; practice was tracked as a metric
  but was never part of the fix definition (series 13: 1/13, 16: 1/27,
  19: 0/16 by design of those series).

## Ambiguity list (for Keong at Gate 1 — never silently resolved)

A1. Do overview pages need Goal/why/verify sections at all, or are they
    navigation pages exempt from the teaching-page standard? (Past jobs
    treated this inconsistently: 11/12/13/16/19 overviews got them; 02/03
    overviews were deliberately untouched.)
A2. Is the whole-library glossary in pilot scope? Which terms, one page or
    per-series, and must pages link to it (40 pages) or is the page alone
    enough?
A3. Are tested-with/version pins in scope? They require knowing versions
    actually tested — evidence may not exist; inventing pins would be
    fabrication.
A4. Status/visibility changes (In progress → Done, Public/Private) are
    Keong's publishing decisions — in scope or explicitly out?
A5. Language + reading-order note per overview: in scope? Wording standard?
A6. 5-minute summaries for 47 long pages: in scope? (Large authoring load,
    judgement-shaped quality bar.)
A7. Practice sections: part of "fixed" or not? (104 pages — scope-changing.)
A8. Series 15/17/18 and the LangChain hub: authoring new content from absent
    source material is not a "fix"; confirm excluded, or supply source.
A9. What counts as a labelled example number going forward: strict 40-char
    metric, or actual-coverage audit as past jobs used?
A10. Series 06 overview code-before-concept: move diagram, add lead-in, or
     exempt overview diagrams?

## Scope options (Keong chooses at plan approval)

Option A — Residual close-out set (RECOMMENDED). The bounded set of verified
residual gaps on already-fixed series: overview Goal/why/verify gaps
(union: overviews 02–10 as listed), Lab 0 verify, series 06 overview
code-before-concept, plus the whole-library glossary page if Keong includes
it at Gate 1. ~11 pages touched. Completable in days; every item measurable
against the frozen metrics; genuine ambiguity (A1, A2, A9, A10) for
qualification to surface. Excludes 15/17/18, LangChain hub, status changes,
summaries, practice, version pins unless Keong adds them.
Pros: real remaining work, verified prerequisites, clean verdict.
Cons: smaller than "fix the blog" sounds — because most was already fixed;
pilot proves discipline on close-out work, not on a whole series.

Option B — Everything remaining. A plus 15/17/18 authoring, LangChain hub,
status/visibility, summaries, practice, version pins.
Pros: literally completes the goal as titled.
Cons: prerequisites do not exist (blank series, absent source material,
unknown tested versions); not completable in days; mixes authoring,
publishing decisions, and fixes — qualification would likely return
UNQUALIFIABLE in part, which is a finding but a muddled pilot.

Option C — One untouched item as a deep pilot: the whole-library glossary
alone (create page, define terms, link from the 40 heavy-jargon pages).
Pros: single coherent deliverable, measurable link coverage.
Cons: linking 40 pages is the bulk and the least ambiguous part; narrower
test of qualification than A.

Recommendation: Option A. It is the only scope whose prerequisites are all
verified present today, it finishes real work Keong cares about, and its
ambiguities are exactly the judgement-shaped kind the pilot exists to test.
