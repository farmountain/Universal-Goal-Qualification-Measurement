# UGQM live pilot — Tier 2 measurement & baseline specification (Phase 1)

**Status: SPECIFICATION ONLY. This document authorises nothing.** No Notion
edit was made in producing it (all Notion access was read-only fetch/search/
version-changes). Execution requires Gate 1 approval by Keong of the frozen
contract, with A1–A10 resolved. This spec does not amend the Tier 1 draft
contract, UGC v0.1, the plan, the brief, or the verified inventory; where the
live baseline contradicts them, the contradiction and a proposed adjustment
are stated openly for Gate 1 (§1.3).

- Programme: UGQM / Universal Goal Contract ONLY. Pilot goal: Notion blog
  series fixes, Option A residual close-out set.
- Role: Tier 2 Evaluator. Tier 2 specifies measurement and freezes the
  baseline; it does not execute.
- Inputs read: Tier 1 draft contract; live-pilot brief; live-pilot plan v0.1
  (APPROVED, §5 Phase 1, §6 Gate 1); verified inventory 2026-12-14; UGC v0.1
  (FROZEN); Notion connector doc; November records in
  `~/workspace/notion_review/` (read-only), including the frozen metric code
  `compute_metrics_v2.py`.

## Headline findings (read before Gate 1)

1. **All 10 contracted page IDs resolve live to the expected pages.** No page
   was unfetchable; no ID is dead or points elsewhere. Baseline evidence is
   frozen under `~/workspace/ugc-live-pilot/baseline/` (§1).
2. **One material contradiction: series 09 overview already has a Goal
   section** ("课程最终能力目标", 10 stated learner outcomes). The November
   inventory/draft contract list 09 as Goal-missing. Under any honest
   section definition that gap is already closed, so keeping it would make
   Target = Baseline for that item — an invalid metric (UGC v0.1 §4).
   Proposed adjustment (§1.3): remove the 09 Goal intervention; core set
   becomes **10 pages, 22 interventions** (Goal gaps 5, not 6), unless
   Keong instead contracts a *different* target (e.g. a top-of-page
   orientation Goal) explicitly at Gate 1.
3. **The frozen November presence metrics are substring tests, not section
   tests** (§2.1). "Goal present" on 02/06/07 is the incidental word
   *goal* in prose/diagram; "verify present" on 04/06/09 is 验证/check in
   body text. None of those pages has a Goal/verify *section*. Mandatory
   measurement must therefore be section-based (heading/label + rubric),
   with the frozen substring metrics reported as advisory continuity
   numbers only. Otherwise M1–M4 could pass by accident or fail despite a
   real section.
4. **Series 08 overview Status is live "Done", not "In progress"** as the
   inventory states; all 9 overviews 02–10 are live Visibility "Public"
   (resolving the inventory's unstated visibility for 02–07). M7 baseline
   values are the live ones in §1.2.
5. **M6 ("zero edits elsewhere") is settleable only over a frozen page
   universe, at a real cost, with named blind spots** (§5). The cheap route
   (search filtered by editor) is unavailable on this Notion plan —
   verified live, read-only. If Keong does not accept the universe method
   in §5, M6 must be expected INCONCLUSIVE and the contract cannot PASS;
   that choice belongs at Gate 1, before execution, not after.
6. **Glossary sizing is now priced on named pages** (§7): the 40
   heavy-jargon pages are enumerated with IDs; exactly 1 overlaps the core
   10 (series 05 overview), so G-linked touches **49 distinct pages**
   (10 core + 1 new + 40 linking − 1 overlap), not "41–51".

## 1. Baseline freeze

### 1.1 Method (re-derivable identically by the Phase 3 verifier)

- Connector status checked first (`notion-cli status`: connected). Tools
  listed, `notion-fetch` described before first use, per connector doc and
  the AGENTS.md lesson. No tool name was guessed.
- Each contracted page fetched read-only by its draft-contract page ID via
  `notion-fetch` on 2026-12-14 (Asia/Kuala_Lumpur). Raw tool output saved
  verbatim as one evidence file per page under `baseline/`; SHA-256 below
  is over the saved file bytes (`sha256sum` reproducible).
- Per-page metrics derived from the fetched text itself by applying the
  frozen November metric function (`compute_metrics_v2.py: metrics()`,
  unmodified) to the fetch `text` field. That function: takes text from
  `<content>` to end of file, replaces tags with a space, collapses
  whitespace; `has_goal` = "goal" (ci) or 学习目标; `has_why` = 为什么 /
  "why" (ci) / 原因; `has_verify` = 验证 / 验收 / "acceptance" (ci) /
  "check" (ci); `code_before_concept` = first ``` fence precedes first of
  Goal/学习目标/why/为什么/概念/Concept; pct and jargon per §3.4/§7.
- Section presence (§2.1) derived separately by heading/label scan of the
  `<content>...</content>` body with code fences removed.
- Machine-readable record: `baseline/baseline-metrics.json`
  (SHA-256 `69f75d0a2491f99e102d42b8fce85686fdddc15e168e0f2f0cc753bca41e32be`),
  containing every value in the table below plus headings and code-parse
  results. Glossary enumeration: `baseline/glossary-enumeration-november.json`
  (SHA-256 `e097a14b00c8535de99182afbf816f61cf6321b5da0b7b919bd90fd7183ee0df`).

### 1.2 Frozen baseline per contracted page

Metric triple is frozen-substring has_goal/has_why/has_verify (advisory,
see §2.1); CBC = code_before_concept; pct = mentions/strict-labelled.

| Page | Page ID | Live title | Status / Visibility | page_last_edited_at (UTC) | Goal/why/verify (substring) | CBC | Code blocks | pct | Evidence file SHA-256 |
|---|---|---|---|---|---|---|---|---|---|
| 02-overview | `40ece9e8954181fd9daeea141e564bde` | 02 · LangChain Agentic Workflow Development | Done / Public | 2026-11-13T01:23:32.950Z | Y/—/— | — | 0 | 0/0 | `a441e4087593c1f6128b5b4d976371db138cfea777484281ba492fb56391b71a` |
| 03-overview | `40ece9e895418195b260e2b7ef45e10f` | 03 · LLM Engineering Course — 18-Week Learning Path | Done / Public | 2026-11-13T01:23:42.086Z | —/—/— | — | 0 | 0/0 | `84d8ff1c9c812f2e9457917753c3e51f5a89739b0846ce10abdf7548fa7cae26` |
| 04-overview | `40dce9e895418144ac94dc7c9133a714` | 04 · AI Agents 与 Tool Calling 完整技术全景：从架构设计到企业级生产落地 | Done / Public | 2026-11-13T01:23:50.509Z | —/—/Y | — | 0 | 0/0 | `ab6f6d8a503915d615fefecbdce5fcb121de3a3d15713079f1d3261ed81ef58d` |
| 05-overview | `40dce9e8954181f2bbdce5e78459f961` | 05 · MCP（模型上下文协议）企业级完整指南 | Done / Public | 2026-11-13T01:24:08.725Z | —/—/— | — | 0 | 0/0 | `923d9db5c52c7fd665cc52a488cb2761027f861e8e6f41561fcad965f1c6aa5a` |
| 06-overview | `3f2ce9e8954180e5bcc9c5c01ff93e2f` | 06 · Hermes Agent - From Zero to Hero | Done / Public | 2026-11-13T01:25:16.405Z | Y/—/Y | Y | 10 | 0/0 | `6466d8ff636fcfd85333e7343274e7b9c2d1034b67cf4162fc34bc4aadeca227` |
| 07-overview | `40dce9e8954181828c0dca8eb412626a` | 07 · Enterprise RAG & Agentic AI: A Decision Framework for Heterogeneous Enterprise Knowledge | Done / Public | 2026-11-13T01:24:40.988Z | Y/—/— | — | 0 | 0/0 | `8c3a2dc36d7f1cfac7f333a92615c59cf43d30ebd618df119c9f9b383684e3af` |
| 08-overview | `40dce9e89541818bb71bec7f260c8242` | 08 · LLM, RAG & Agentic AI Evaluation: Metrics, Formulas and Interpretation | Done / Public | 2026-11-13T01:24:59.533Z | —/—/— | — | 0 | 0/0 | `4d2948428cd52c3ec98b95c13108039280d5db7716eae88719026f5deb23e7c6` |
| 09-overview | `40dce9e895418110ab6fe1f11a635e9d` | 09 · AI 推理与生产部署全景：从模型上线到企业级 LLMOps | In progress / Public | 2026-11-13T01:25:42.965Z | Y/—/Y | — | 0 | 0/0 | `e84dedf4ea79a55a2ca901eb325bc595e2dca9912099b9bce6f89e57e26a92d8` |
| 10-overview | `40dce9e895418122bf63e9964258b135` | 10 · 云原生 AI（Cloud-Native AI）企业级全景指南 | In progress / Public | 2026-11-13T01:26:00.542Z | —/—/— | — | 0 | 0/0 | `80439d74ad47ecccbf2a3da123f8a37cf75719d465d524de62de9390e45524ea` |
| 02-lab0 | `277ce9e8954180988abadfb6d7d085d8` | Lab 0: Pre-requisites (Provider SDKs, .env, Model Router) | (child page, no Status property) / inherited | 2026-11-12T02:23:11.131Z | Y/Y/— | — | 6 | 0/0 | `506a69f4ab5acc33b544aecf77224cfd8dbd95992f7bb83e4d525941867e1822` |

Evidence files: `baseline/fetch_<slug>_<page-id>.json` for each row.
Section-level baseline (the mandatory-measurement baseline, §2.1):

- Overviews 02–08, 10: **no Goal, why, or verify section** (no matching
  heading or label; 03 has only "## Sessions", 06 only
  "### Advanced Hands on Labs"). Every contracted overview gap in the
  draft contract is confirmed live, except 09 Goal (below).
- Overview 09: **Goal section present** — "### 课程最终能力目标" with 10
  numbered learner outcomes, located after the child-page list inside
  "## 学习与实施计划：15 Sessions". No why section, no verify section
  (verify substring hit is 结果验证 in intro prose). Contracted fix
  reduces to: add why only.
- Lab 0 (series 02): Goal section present ("### Goal & Concepts" +
  "**Goal:** …"), why present as a labelled opening paragraph
  ("Why start here? …"), **no verify section** — contracted gap confirmed.
- Series 06 overview CBC = true, confirmed live: the first fence is a
  ```txt architecture diagram (USER/GOAL → HERMES AGENT → …) appearing
  after a prerequisite callout and the line "1. Understand Hermes Agent",
  before any Goal/why/概念/Concept marker (the first marker, "GOAL", is
  inside the diagram itself). The metric treats the diagram as a code
  block because it is fenced; a concept lead-in containing a marker
  （概念/Concept/why/为什么/Goal/学习目标） placed before that fence flips
  the flag. §4 rubric additionally requires the lead-in to actually
  explain the architecture — a bare marker word does not pass M5.
- Code-parse baseline (M9): Lab 0 — 6 blocks (3 bash, 3 py), all parse
  (bash -n / Python ast). Series 06 overview — 10 blocks (8 bash, all
  parse; 2 txt diagrams, unchecked by design). Other 8 pages: 0 code
  blocks. Contracted-set parse failures at baseline: **0**.
- pct baseline (M8/M9): **0 pct mentions on every contracted page.**
  There is no pre-existing labelling state to regress on these pages;
  M8's audit scope is therefore purely the added text.
- Language: overviews 02–10 zh+en by the frozen CJK test (02/06/07/08
  contain Chinese in prerequisite callouts/child titles even where body
  prose is English — see §4 language rule); Lab 0 en.

### 1.3 Contradictions with inventory / draft contract, and proposed adjustments

Nothing below was silently absorbed; each item needs Gate 1 acknowledgement
or a contrary Keong decision recorded in the frozen contract.

1. **09 Goal already present (material).** November metric said
   has_goal=False for 09 (chars 2,919); live fetch has_goal=True
   (chars 8,176) with a real Goal section. The November overview extract
   predates the "学习与实施计划" expansion and was not refreshed for this
   page. *Proposal:* delete the 09 Goal intervention and restate M1 as
   5/5 (03,04,05,08,10); total interventions 23 → 22; 09's existing Goal
   section becomes M9-protected. *Alternative Keong may choose:* contract
   a top-of-page orientation Goal for 09 as a new, distinct target —
   that is a scope decision, not a gap closure, and must be worded as
   such. Keeping "add Goal to 09" unchanged is not available: Target =
   Baseline invalidates the metric (UGC v0.1 §4).
2. **08 Status Done (not In progress).** Inventory: 08–12 In progress +
   Public. Live: 08 Done/Public; 09, 10 In progress/Public; 02–07
   Done/Public. *Proposal:* M7 baseline = live values in §1.2; the
   draft's Q6 note about reader-visible edits now applies to all 9
   overviews (all Public), strengthening the short-window argument.
   No scope change.
3. **Titles fuller than draft shorthand** (e.g. 04 "…完整技术全景：从架构
   设计到企业级生产落地", 08 "LLM, RAG & Agentic AI Evaluation: …").
   IDs match; titles in §1.2 govern for M7 title checks.
4. **Chars not comparable November ↔ live.** Live chars exceed November
   on every overview (e.g. 02: 3,812 vs 3,440) because the current fetch
   renders mention titles inline where November extracts normalised
   mentions to self-closing tags, and the parent-data-source-schema tail
   differs. This is a rendering artifact, not content drift:
   `page_last_edited_at` for all 10 pages is 2026-11-12/13, i.e. no
   contracted page has been edited since the November fix window —
   except that 09's expansion also dates to that window and simply was
   not in the November extract (item 1). *Consequence:* chars is
   excluded from mandatory measurement; before/after diffs must use the
   normalisation in §3.1, never raw fetch bytes.
5. **Substring "present" ≠ section present** (02/06/07 goal, 04/06/09
   verify). Draft §2 counts are unaffected (those were never contracted
   gaps), but draft M9 wording ("every section present at baseline")
   must be read with §2.1: the protected sections are 09 Goal and
   Lab 0 Goal/why only. The incidental substring hits are protected
   separately as metric flags (§3.3, M9) so an edit cannot quietly
   delete the prose containing them without detection.

No page failed to fetch, so no qualification consequence arises from
fetchability. If a page becomes unfetchable at execution-start
re-confirmation, execution must not start on that page; the item returns
to Keong (stop condition, draft C9) rather than being dropped silently.

## 2. Presence definition (what counts as a section)

### 2.1 Section presence — mandatory measurement basis

A Goal/why/verify section is **present** on a page iff, in the fetched
`<content>` body with code fences removed, there is a heading
(`#`–`####`) or a standalone bold-label line whose text matches the
section's marker set, followed by non-empty body text before the next
heading of equal/higher level:

- Goal markers: `Goal`, `学习目标`, `能力目标`, `目标` (heading/label only —
  bare 目标 in prose does not count), `Learning goals/objectives`.
- why markers: `Why`, `为什么`, `为何`, `原因` (heading/label only), or a
  labelled opening paragraph of the Lab 0 form ("Why start here? …") —
  this paragraph form counts for teaching pages; for overviews added
  under this contract, heading/label form is required so the verifier's
  scan is mechanical.
- verify markers: `Verify`, `验证`, `验收`, `自测`, `Acceptance`,
  `Checklist`, `完成标准`, `就绪检查` (heading/label only).

Presence is necessary, not sufficient: a present section must also pass
the §4 rubric to count as closing a gap (draft §5.4 already requires
this). A section that is present but rubric-failing counts as a gap.

### 2.2 Frozen substring metrics — advisory continuity only

has_goal/has_why/has_verify/code_before_concept/pct/jargon are recomputed
exactly as in November (§1.1) and reported for continuity with the
272-page library numbers. They never gate A(G) except CBC under M5,
where the frozen definition *is* the criterion (plus §4 lead-in rubric).
Known artifacts and their handling:

- **Tag-strip swallowing** (November: 09 p.07 why, 14 Week 2 verify —
  a `<` in code makes the tag-strip regex eat following text): cannot
  bite mandatory measurement because §2.1 scans headings/labels in the
  raw body, not the tag-stripped text. If substring and section results
  disagree on a contracted page, the section result governs and the
  disagreement is reported as an artifact instance, not a content gap.
- **Strict pct undercount / merged adjacent labels:** handled by the
  two-standard rule in §3.4; strict metric is advisory.
- **Mention-rendering nondeterminism:** all diffs and hashes of *content*
  use §3.1 normalisation; raw evidence files are hashed as saved.

## 3. Measurement methods per mandatory metric (M1–M10, G1/G2)

Common rules: every mandatory metric's target differs from its §1.2
baseline (checked: M1 5→0 gaps after §1.3 adjustment, M2 9→0, M3 6→0,
M4 1→0, M5 1→0, G1 0→1.0 coverage, G2 0→1.0; M6–M10 are 0-violation
constraints with no Pi, per draft §5.4). Pi is reported per metric during
execution for drift detection and never averaged into A(G). The verifier
re-derives every value from its own live fetch (§6); executor-reported
values are claims, not measurements.

### 3.1 Content normalisation for all diffs

From fetched `text`: take `<content>...</content>`; collapse
`<mention url="X">Title</mention>` → `<mention url="X" />`; strip the
`<parent-data-source-schema>` tail (outside `<content>`, so already
excluded); normalise trailing whitespace per line. Diff = line-level
diff of normalised baseline vs normalised verification fetch. "Added
text" = added lines; "removed/changed text" = removed lines. This is
the same normalisation November used, so diffs are comparable.

### 3.2 M1–M4 (section gaps)

Method: verifier fetches each contracted page, applies §2.1 scan, then
applies §4 rubric to each contracted added section. Gap count = pages
in the criterion's set lacking a present-and-rubric-passing section.
Pass iff gap count = 0 (M1: 03,04,05,08,10; M2: 02–10 overviews;
M3: 02,03,05,07,08,10; M4: Lab 0). Each section judgement is recorded
with the heading text and a quoted excerpt in the verification pack so
the judgement is auditable, not asserted.

### 3.3 M5, M9 (code-before-concept; no regression)

- M5: frozen CBC metric on series 06 overview = false, **and** the
  added lead-in passes §4.5, **and** CBC remains false on the other 9
  contracted pages (baseline all false). Note the interaction: adding
  the M2 why section at the top of 06 would flip CBC by itself; M5
  still requires the concept lead-in immediately before the diagram
  (§4.5), so M5 cannot be satisfied as a side effect of M2 alone.
- M9 checks, each binary, all must hold on every contracted page:
  (a) protected sections still present per §2.1 (09 Goal; Lab 0
  Goal/why; plus every section added under M1–M4);
  (b) frozen substring flags has_goal/has_why/has_verify do not flip
  True→False vs §1.2 (protects incidental-marker prose from silent
  deletion);
  (c) code-parse failures do not increase vs §1.2 baseline (0):
  py via ast.parse, bash via bash -n, json via json.loads; txt/other
  fences unchecked, as in November; any new code block in added text
  is parse-checked the same way;
  (d) no duplication introduced: no added heading duplicates an existing
  heading on the page, and the normalised diff contains no added block
  identical to an existing block on the same page (November
  check_duplicates.py logic, contracted pages only);
  (e) removed/changed lines in the normalised diff are zero except
  where the contract explicitly allows (06 lead-in insertion removes
  nothing; no contracted intervention requires deletion). Any removed
  line is a regression unless Keong's Gate 1 record authorises it.

### 3.4 M8 pct-labelling standard (A9) — both standards specified

Tier 1 proposes actual-coverage audit mandatory, strict metric advisory.
Tier 2 specifies both precisely; Keong confirms at Gate 1.

- **Mandatory (actual-coverage audit, added text only):** every
  percentage token (`\d+(\.\d+)?%`) in added text must be labelled
  inline at the number with 示例，非实测 / "example, not measured" (or
  equivalent explicit label in the page's language) **unless** it is
  definitional: a threshold, formula value, SLO/acceptance bound, or
  arithmetic identity that the surrounding added text itself qualifies
  as a definition/target. Page-note/fence-note coverage does **not**
  satisfy the mandatory standard for added text (stricter than November
  practice, deliberately: it makes the audit per-token mechanical).
  Simplest compliant execution: put no example percentages in added
  text at all. Audit: verifier lists every pct token in added text
  with its classification (labelled / definitional / violation);
  M8 passes iff violations = 0. Baseline pct on contracted pages is
  0 (§1.2), so no pre-existing token can fail the executor.
- **Advisory (strict 40-char metric):** `pct_labelled_near` recomputed
  by the frozen regex `(例如|示例|example).{0,40}\d+(\.\d+)?%` or
  reverse, reported per contracted page and whole-library if recomputed.
  Known defects (undercounts page/fence-note coverage, merges adjacent
  labels, tag-strip swallowing) are why it cannot gate: an executor
  could fail it on coverage the metric cannot see. A strict-metric
  movement inconsistent with the audit is reported as artifact, not
  failure.
- M8 also covers, by the same added-text diff audit: zero version pins
  (regex for `name==version`, `tested with`, 版本锁定 claims, plus
  verifier read), zero fabricated series facts (every factual claim in
  added text must be traceable to the page's/series' existing content
  or be plainly generic orientation — verifier spot-traces each
  section's claims and records the trace; untraceable specific claim =
  violation). The trace step is judgement-shaped; §4.6 flags it.

### 3.5 M6, M7, M10 measurement

- M6: §5 method; measured as count of out-of-scope changed pages in the
  frozen universe during the execution window. Pass iff 0.
- M7: verifier compares Status/Visibility/Title properties from its
  fetch against §1.2 live baseline for the 9 overviews; Lab 0 title
  against §1.2 (it has no Status/Visibility property). Any change =
  fail. (Glossary page initial properties iff module included: as set
  in Keong's Gate 1 record.)
- M10: evidence checklist (§6.3); each mandatory criterion must map to
  named primary evidence in the verification pack. Unmapped criterion =
  INCONCLUSIVE for that criterion, never PASS.

### 3.6 G1/G2 (only iff glossary included at Gate 1)

- G1: verifier fetches the glossary page by its Gate 1-recorded ID;
  term coverage = frozen-list terms with a present definition section/
  entry passing §4.7, divided by frozen-list size; pass iff 1.0.
  Frozen candidate term list: §7.1 (Keong confirms/prunes at Gate 1;
  the frozen list is whatever his record says).
- G2: for each of the frozen 40 pages (§7.2, live-confirmed at
  execution start if included), verifier fetches the page and checks
  for a mention/link resolving to the glossary page ID; coverage =
  linked/40; pass iff 1.0. M6–M9 methods apply to those 40 pages with
  baselines captured at execution start (not from November records).

## 4. Section-quality rubric (Gate 1 condition)

Applies to every added section. A section passes iff **all** applicable
items pass. Items marked [J] are judgement-shaped: the verifier must
record a one-line justification with a quoted excerpt per [J] item, so
disagreement is inspectable. Everything else is mechanical.

### 4.0 Common items (all added sections)

1. Heading/label matches §2.1 markers and names the section's function
   (not a generic "Introduction").
2. Placement: in the page's opening orientation zone — after any
   prerequisite callout, before the child-page list / first teaching
   section (06 lead-in: immediately before the diagram, §4.5). A
   section appended after the child list does not pass for overviews
   (09's existing Goal is grandfathered as baseline, not a precedent
   for added sections). [Placement is mechanical given the fetched
   block order.]
3. Length: 40–600 characters of body text (CJK chars count 1 each).
   Below 40 is a stub; above 600 is a new teaching section, out of
   scope. (Lab 0 verify: 40–800, it must carry concrete checks.)
4. Language: the page's dominant body language (02,03,06,07,08 English-
   dominant; 04,05,09,10 Chinese-dominant; Lab 0 English). Mixed
   technical terms as already used on the page are fine. [J at the
   margin; verifier states dominant language from baseline fetch.]
5. Specificity [J]: the section names this series' actual subject,
   audience, or content (traceable to the overview's existing text /
   child titles). Generic text that could be pasted onto any series
   ("this series teaches important AI skills") fails.
6. No M8 violation inside the section (§3.4); no new factual claim
   about tools/versions/results beyond what the series itself states.

### 4.1 Overview Goal (M1) — A1-adapted definition

States what the reader will be able to do/understand after the series:
≥2 concrete outcomes (verb + object), consistent with the child-page
list. [J: concreteness/consistency.] A restatement of the title fails
item 5/this item.

### 4.2 Overview why (M2)

States why this series exists / for whom / how it relates to
neighbouring series or prerequisites: ≥1 audience or problem statement
and ≥1 positioning statement (prerequisite, successor, or contrast),
traceable to existing page content (prerequisite callouts already on
02,04,05,06,07,08,09,10 are a legitimate source). [J.]

### 4.3 Overview verify (M3) — definition depends on Keong's A1 pick

Tier 2 specifies all three variants so Gate 1 picks one mechanically:
- *Readiness:* ≥2 checkable prerequisites (knowledge, tools, prior
  series) the reader can self-test before starting.
- *Completion:* ≥2 demonstrable end-state checks (artefact, task, or
  question set) tied to the Goal outcomes.
- *Both:* ≥1 readiness + ≥1 completion check, labelled as such.
Checks must be decidable by the reader without the author ("you can
explain X / your Y runs"), not aspirational ("you feel confident").
[J: decidability.] Until Keong picks, M3 is not freezable — this is
the single rubric item Gate 1 must resolve beyond A1 in/out.

### 4.4 Lab 0 verify (M4, teaching-page form)

≥3 concrete checks covering the lab's three deliverables (SDKs
installed, .env configured, model router wired), each with an expected
observable result (command output, import success, router response).
Must not require real API spend to verify (a check that only passes
with a paid call fails this item; key-presence/shape checks are the
compliant form). [J: coverage adequacy.]

### 4.5 Series 06 concept lead-in (M5)

Placed immediately before the architecture-diagram fence; 80–600 chars;
explains in prose what the diagram shows (user/goal → Hermes Agent
reasoning/planning/memory/skills/tools/delegation → files/shell/
GitHub/browser/MCP → real world) and the autonomous-agent distinction
the page itself makes after the diagram. Contains a §2.1 CBC marker
（概念/Concept/why/为什么/Goal/学习目标） so the frozen metric flips.
Diagram itself unmoved and unedited (diff proves it). [J: explanation
adequacy.]

### 4.6 Honest judgement flags

Rubric items 4.0.5, 4.1–4.5 [J] elements and the M8 claim-trace are
judgement, not measurement. Mitigations specified, not wished away:
quoted-excerpt justification per judgement; binary pass/fail per item
(no partial credit to average); verifier blind to executor claims
(§6). Residual risk: two honest verifiers could split on a borderline
section. That risk is inherent to contracting content quality and is
recorded as friction; the alternative (presence-only) is gameable and
was rejected by Tier 1 Q4.

### 4.7 Glossary definitions (G1, iff included)

Each frozen term: definition in 30–300 chars, consistent with how the
series themselves use the term (verifier spot-checks against one
heavy-jargon page per term), no version-specific claim, expansion of
acronyms on first use (MCP, RAG, LoRA, MoE, KV-cache). [J: consistency.]

## 5. Constraint verification methods, incl. M6 settleability

| Criterion | Method (primary evidence) | Blind spots |
|---|---|---|
| M6 boundary | §5.1 universe method | §5.2, named |
| M7 publishing | Property comparison vs §1.2 (§3.5) | Property change reverted before verification fetch is invisible unless version-changes is also checked — specified: verifier runs `notion-get-version-changes` on each contracted page over the execution window and checks property changes there too |
| M8 invented claims | Added-text diff audit (§3.4) | Claim-trace is [J]; a fabricated claim phrased generically may pass — mitigated by specificity rubric, not eliminated |
| M9 no regression | §3.3 checks (a)–(e) | Semantic regression with identical headings/flags (e.g. prose weakened in place) is caught only by diff item (e): any removed line fails, so in-place weakening cannot hide |
| M10 evidence | §6.3 checklist mapping | None material: absence ⇒ INCONCLUSIVE by construction |
| C6 no spend / no contact | Executor log + absence of any spend/contact artefact; no tool in the edit route spends or contacts | Cannot prove a negative outside the workspace; scoped to pilot artefacts, recorded as such |
| C8 independence | Run ledger role assignments; verifier attests no executor context/claims read before its own derivation (§6) | Attestation-based; a breach undetectable from artefacts voids the verdict if later shown |

### 5.1 M6 method (specified now, executed around Phase 2)

Verified live (read-only, 2026-12-14): `notion-search` with
`filters.edited_by_user_ids=["me"]` + `sort=last_edited` is **refused
on this plan** ("Business-plan options were omitted… No search was
run"). There is no workspace-wide "what did the executor edit" query
available. `notion-get-version-changes` per page **works** (tested
read-only on series 02 overview: empty change list for 2026-12-13→14,
authors/sources fields available, `sources` filter includes `mcp`).

Therefore M6 is specified as a **frozen-universe sweep**:

1. Universe U = the 272 page IDs in November `space_data_v2.json`
   `pages[]` (the whole blog library as inventoried), frozen by hash at
   Gate 1. Contracted pages ⊂ U (all 10 verified in U). If G-linked is
   included, the 40 linking pages ⊂ U likewise (§7.2).
2. At execution start (before first edit): fetch every page in U
   read-only; record `page_last_edited_at` per ID. This is the M6
   pre-snapshot. (272 fetches; at the observed ~1.4 s/fetch this is
   roughly 7 minutes of tool time — a real cost, priced in §8.)
3. Execution window [start, submission] timestamps recorded in the
   ledger. Executor edits only contracted pages.
4. At verification: verifier re-fetches every page in U, records
   `page_last_edited_at`; changed set = IDs whose timestamp advanced
   into/through the window. For each changed non-contracted page,
   verifier runs `notion-get-version-changes` over the window to
   inspect what changed and its source (`mcp` vs other).
5. M6 passes iff changed set ⊆ contracted pages. Any changed
   non-contracted page fails M6 **unless** version-changes evidence
   proves the change was not the executor's (e.g. source not `mcp`
   and author not the connected user) — attribution burden is on
   proof, not assertion; unprovable attribution = M6 FAIL if the
   change is content-bearing, INCONCLUSIVE only if the evidence
   itself is unobtainable (tool failure), never assumed PASS.
   Concurrent editing by Keong during the window therefore risks
   failing M6 unless provably his — the draft D condition (no
   concurrent edits, or pause + record) is load-bearing and must be
   confirmed at Gate 1.

### 5.2 M6 blind spots — stated before Gate 1

- **Outside U:** a new page created elsewhere, or an edit to a page
  never in the November 272, is invisible to the sweep. (Creating the
  glossary page iff contracted is inside scope by Gate 1 record; any
  other creation is undetectable by this method.)
- **Edit-and-revert:** version-changes lists each block once (start vs
  end state); an edit fully reverted inside the window may show no
  net change, though `page_last_edited_at` would still advance and
  flag the page into step 4 inspection.
- **Comments/discussions, moves, trash/restore, sharing changes** on
  non-contracted pages: not covered by last-edited sweep reliably.
- **Attribution:** executor, Keong, and any other agent all act as the
  same connected Notion user via MCP; `sources=["mcp"]` narrows but
  does not individuate. Hence step 5's proof burden.
- **Cost:** ~544 fetches (pre+post) plus version-changes on changed
  pages. Cheaper variants (sweep only overviews + contracted series'
  pages) weaken the claim proportionally and must be named as a
  reduced M6 if Keong chooses one.

**Settleability verdict:** with the universe method accepted at Gate 1
(including its blind spots as the contracted meaning of "elsewhere" =
"elsewhere in the frozen 272-page library"), M6 is settleable to
PASS/FAIL from obtainable evidence. Without it — e.g. if "elsewhere"
means the whole Notion workspace — M6 can only return INCONCLUSIVE,
A(G) can never be 1, and the contract should not be frozen in that
form. Keong decides at Gate 1; Tier 2 recommends the universe method.

## 6. Q8/Q9 specification (before execution, per UGC v0.1)

### 6.1 Q8 sustainability

One-off close-out: sustainability = persistence + repeatable
measurement (draft Q8). Specified checks:
- Drift detectors during execution: after each page edit, executor
  re-fetches that page and checks §2.1 presence + CBC + properties
  against contract expectation; any unexpected diff (removed lines,
  property change, another hand's edit) stops execution and is
  recorded before continuing (plan §7). Detector results are logged
  per page; the log is a claim, re-checked by the verifier.
- Persistence at verification: verifier's own fetch (§6.2) is the
  persistence check. No durability beyond verification is claimed
  unless Keong sets a delayed re-fetch interval in D at Gate 1; if
  set, the same §2.1+rubric+property checks repeat at that interval
  and a section removed in the interval fails Q8 (reported against
  the Sustainability dimension; whether it retro-fails A(G) is
  Keong's Gate 1 decision — Tier 2 proposes reporting-only, since
  post-verdict edits are the blog programme's, not the pilot's).
- Repeatability: every metric in §3 is a deterministic function of a
  fetched page + this spec; a second verifier re-running §1.1/§2.1/§3
  on the same fetches must get identical mechanical values. [J] items
  are the stated exception (§4.6).

### 6.2 Q9 independent verification

- Verifier (AEG) shares no agent/context/evidence source with executor
  or qualifier for claims under test (ledger-enforced). It does **not**
  read the executor log or summary before completing its own derivation.
- Frozen vs re-fetched: **frozen** = this spec, Gate 1 contract record,
  §1.2 baseline evidence + hashes, M6 universe + pre-snapshot, glossary
  lists iff included. **Re-fetched live by the verifier itself** =
  every contracted page (M1–M5, M7–M9), every universe page's
  last-edited (M6), version-changes on contracted + changed pages,
  glossary/link pages iff included. Baseline evidence files are the
  comparison anchor; the verifier never substitutes executor captures
  for its own fetch.
- Order of work: (1) hash-check frozen artefacts; (2) own fetches;
  (3) mechanical metrics (§2.1, §3); (4) rubric judgements with quoted
  excerpts; (5) constraint checks (§5); (6) only then open executor
  log and reconcile every logged edit against primary evidence —
  unlogged change or logged-but-absent change is a finding (M6/M10);
  (7) verdict PASS/FAIL/INCONCLUSIVE applying mandatory gating
  mechanically, per-criterion traceability table.
- Economic value: none claimed, none verified; zero-spend constraint
  checked per §5 table. Intent preservation: verdict against the
  Gate 1-frozen contract including A1–A10 resolutions and §1.3
  adjustments as Keong decided them — not against this spec's
  proposals where Keong decided otherwise.

### 6.3 Evidence checklist (M10)

Baseline pack (this spec + `baseline/` files + hashes); Gate 1 record
(A1–A10 resolutions, D, M6 universe acceptance, glossary lists iff
included); M6 pre-snapshot; executor log (page ID, timestamp,
before/after normalised diff per edit); drift-detector records;
verifier pack (own fetch evidence files + hashes, metric table, rubric
judgements, constraint checks, log reconciliation, verdict). Retention
under `~/workspace/ugc-live-pilot/` per draft §5.6. November records
remain read-only inputs.

## 7. Glossary sizing evidence (November records; A2 priced)

Records-based only. Live confirmation (re-derive jargon/def per page,
confirm IDs/titles) happens **only if Keong includes the glossary at
Gate 1**, at execution-start baseline capture for the 40 pages (§3.6).
November state may have drifted; the lists below price the decision,
they do not freeze execution scope by themselves.

### 7.1 Candidate term list

The tracked-jargon set from the frozen November metric (12 terms):
RAG (620 mentions / 90 pages), MCP (1178 mentions / 57 pages), LoRA (54 mentions / 18 pages), checkpointer (89 mentions / 11 pages), subgraph (36 mentions / 4 pages), trajectory (188 mentions / 33 pages), embedding (321 mentions / 71 pages), token (1121 mentions / 162 pages), temperature (102 mentions / 37 pages), KV-cache (31 mentions / 9 pages), MoE (158 mentions / 29 pages), vector (247 mentions / 66 pages).

The November priority-fix text proposed a glossary of: RAG, MCP, LoRA,
checkpointer, subgraph, trajectory, embedding, token, temperature vs
top_p, ChatOpenAI/ChatOllama class-name vs provider-name. Tier 2
candidate frozen list for Keong to confirm/prune at Gate 1 = the 12
tracked terms **plus** top_p (1 mention library-wide; included only as
the temperature contrast) **plus** ChatOpenAI/ChatOllama-vs-provider
as one entry: **14 entries**. Series 19's local 10-term glossary
(SCW-MoE, INR, 连续权重函数， Coordinate, Expert, Router and Top-K,
Residual, Latent code/decoder, Token, Embedding) is series-specific
precedent, not merged in; Token/Embedding overlap is intentional
(whole-library definitions govern outside series 19). Definition
standard: §4.7.

### 7.2 The 40 heavy-jargon pages

Rule reproducing the inventory count exactly from November records:
`jargon_total >= 10 AND has_def == False`, where jargon_total is the
sum of word-boundary case-insensitive counts of the 12 tracked terms
(so "10+ terms" in the inventory means 10+ tracked-term *mentions*,
not 10 distinct terms — distinct-term count ≥10 matches 0 pages).
Sorted by jargon_total desc. Full machine-readable list:
`baseline/glossary-enumeration-november.json`.

| # | Jargon mentions | Series | Page ID | Title |
|---|---|---|---|---|
| 1 | 109 | 07 | `40dce9e89541814b9ce6c3556c74f8cc` | 5. Embedding approaches |
| 2 | 85 | 02 | `40ece9e895418175988dd83f59b5bf82` | Lab 7: RAG |
| 3 | 69 | 02 | `40ece9e8954181aabe82e291a144d51f` | Lab 27: Agent Trajectory Evaluation |
| 4 | 47 | 02 | `40ece9e895418151aff4fa39082dad37` | Lab 17: Subgraphs |
| 5 | 35 | 08 | `40dce9e895418183adacec490ec9c1db` | 11. Latency, throughput, cost and production SLOs |
| 6 | 35 | 08 | `40dce9e89541813687b9cea9f8e5d64a` | 4. RAG retrieval evaluation metrics |
| 7 | 34 | 02 | `40ece9e8954181c387e0d738543d013f` | Lab 30: Final Open Agent Reliability Lab |
| 8 | 34 | 08 | `40dce9e89541814a97e7c4b05f7420bf` | 3. LLM capability and answer-quality metrics |
| 9 | 30 | 19 | `416ce9e8954181d58071ccd6a324996b` | 🧪 S11 — DeepSeek-Inspired Training and Numerical Optimizations |
| 10 | 27 | 03 | `261ce9e89541809ba929e8028bbd7cf2` | Session 1 — LLM Components Primer + Tiny Transformer + “DeepSeek-style” Optimization 101 |
| 11 | 27 | 14 | `414ce9e895418151ae90f60fce3a97d0` | 📐 Week 1 — Mathematical Foundations for Physical Intelligence |
| 12 | 26 | 19 | `416ce9e89541818eaa7aca1e18480be3` | 🧪 S07 — Sparse Continuous Weight MoE: Router, Top-K, and Expert Specialization |
| 13 | 25 | 02 | `40ece9e895418140b902c95a1d38a873` | Lab 13: Persistence |
| 14 | 24 | 07 | `40dce9e895418164a33df07ff8fd35e0` | 1. Reference architecture |
| 15 | 24 | 16 | `416ce9e8954181e0b30bd5da88e7b2b3` | 🧪 WSP Session 09 — Knowledge Distillation Implementation: Teacher-to-Student Capability Transfer |
| 16 | 22 | 07 | `40dce9e895418111a4f8d0ec63e2ca2a` | 8. Agentic RAG versus GraphRAG versus deterministic query execution |
| 17 | 21 | 03 | `40ece9e895418115aba5d52beaec53c7` | Session 7 — Inference Speedups (KV-cache, Speculative Decoding, vLLM Ideas) |
| 18 | 20 | 02 | `40ece9e8954181589e6ad255a8110f37` | Lab 14: Human-in-the-Loop |
| 19 | 20 | 02 | `40ece9e8954181d1a202ca1c5e184af4` | Lab 8: Retrieval Experiments |
| 20 | 20 | 08 | `40dce9e895418191b80ff1cee50759ff` | 6. Agentic AI evaluation metrics |
| 21 | 19 | 02 | `40ece9e895418102abc9c2dfe4661f30` | Lab 9: First LangGraph |
| 22 | 18 | 19 | `416ce9e8954181609483caf9a5f3f3e1` | 🧪 S02 — Teacher Model Selection, Reproducible Environment, and Baseline Capture |
| 23 | 17 | 02 | `40ece9e895418199bcbff9e88ad07b30` | Lab 23: Goal-Driven Coding Agent |
| 24 | 17 | 03 | `40ece9e8954181d3b503d87224a94e4d` | Session 8 — Parameter-Efficient Fine-Tuning (LoRA, QLoRA, DoRA) |
| 25 | 17 | 19 | `416ce9e8954181ca92def513d5774bf3` | 🧪 S08 — Shared Experts, Latent Decoder, and DeepSeek-Inspired Routing Balance |
| 26 | 16 | 05 | `40dce9e8954181f2bbdce5e78459f961` | 05 · MCP（模型上下文协议）企业级完整指南 (overview) |
| 27 | 16 | 19 | `416ce9e8954181a99a98fbfa80d255ff` | 🧪 S10 — Joint Training: Weight Reconstruction, Functional Distillation, and Task Loss |
| 28 | 15 | 02 | `40ece9e8954181608be4fbb039547a7a` | Lab 20: Local Models |
| 29 | 15 | 02 | `40ece9e8954181779d62ea894db2d4ca` | Lab 28: Observability |
| 30 | 15 | 19 | `416ce9e89541813c9c81dc1dd2826d74` | 🧪 S05 — Single Continuous INR Expert: First Weight-Function Baseline |
| 31 | 14 | 02 | `40ece9e8954181e69d9cf2ad5f842fab` | Lab 10: Conditional Edges |
| 32 | 14 | 08 | `40dce9e8954181a1a19be2bf239f9460` | 1. The complete evaluation landscape |
| 33 | 14 | 14 | `415ce9e89541814396a3f37669d7cdbd` | 🧭 Week 7 — Causal Modeling & Structural Causal Models |
| 34 | 14 | 19 | `416ce9e89541814eb528f985a3012132` | 🧪 S06 — Basis Functions, Multi-Scale Coordinates, and Structured Weight Fields |
| 35 | 13 | 12 | `40fce9e895418027b9afd6511640a22d` | 12. Recursive Self Improving Autonomous Agent Organization Implementation in Hermes, LangChain, Grok Bot & Muse.ai (overview) |
| 36 | 12 | 08 | `40dce9e895418148a794c68c17213480` | 5. RAG generation, grounding and hallucination metrics |
| 37 | 11 | 02 | `40ece9e895418152bd63d68126da2ec3` | Lab 26: Evaluation Framework |
| 38 | 11 | 04 | `40dce9e89541812f9e7ccbd2be46b987` | 7. Cost & Latency Control：成本、延迟与吞吐量优化 |
| 39 | 11 | 14 | `415ce9e89541810eb78fd510951717db` | 🧭 Week 14 — Motion & Path Planning |
| 40 | 10 | 08 | `40dce9e895418101a73ffdb44db2fb65` | 2. Mathematical notation used throughout |

**Overlap with core 10: exactly 1 page** — series 05 overview
(`40dce9e8954181f2bbdce5e78459f961`, 16 mentions). G-linked distinct
pages touched = 10 + 1 + 40 − 1 = **49**. Two of the 40 are overviews
(05, and 12 Recursive Self-Improving…); the rest are teaching pages in
series 02 (13), 03 (3), 04 (1), 07 (3), 08 (7), 14 (3), 16 (1),
19 (7). Linking edits therefore land mostly on finished teaching
pages — the boundary widening Tier 1 warned about, now named page by
page. Note the November key-findings example "8. 开源 MCP Gateway…
(249 mentions)" is **not** in the 40 because that page has_def=True;
the rule, not the anecdote, governs.

## 8. Prerequisite confirmation

Confirmed present (evidence, not assumption):
- All 10 contracted pages fetchable read-only by ID; titles/status/
  visibility/language confirmed live (§1.2). No contracted page edited
  since 2026-11-13.
- Notion connector connected; `notion-fetch` (read), `notion-search`,
  `notion-get-version-changes` (read) all exercised read-only in this
  phase. Edit route exists in principle: `notion-update-page` is in
  the connected tool list with `update_content` / `insert_content`
  commands (described from its schema; **not test-edited**, per task
  limits). November precedent applied exactly this edit kind across
  these series. Residual risk: first contracted edit is the true test;
  stop condition covers failure (draft C9).
- Metric code, November records, and baseline evidence all in hand;
  rubric/methods specified above before execution (UGC v0.1 Q8/Q9 rule).
- Content derivability: Goal/why/verify text is derivable from each
  overview's existing intro, prerequisite callout, and child titles
  (inspected in baseline fetches); no absent source material needed
  for the core set.

Missing / not yet existing (Gate 1 must supply or accept):
- Keong's A1–A10 resolutions, incl. overview-verify variant (§4.3),
  M6 universe acceptance (§5.2), D confirmation, §1.3 adjustments.
- M6 pre-snapshot (taken at execution start by design, §5.1) and,
  iff glossary included, live-confirmed 40-page baselines + glossary
  placement/title/status decisions.
- AEG readiness check (separate role; not Tier 2's to self-certify).
- No reader-outcome evidence exists; none is contracted (draft Q1
  non-claim stands).

## 9. Friction observations (for coordinator; friction-log.md not edited)

- **Caught:** 09 Goal already present — November extract staleness
  would have contracted a Target = Baseline metric and a redundant
  edit on a Public page. Also caught: substring-presence masquerading
  as section-presence (02/06/07, 04/06/09); 08 status drift vs
  inventory; M6's cheap proof route (editor-filtered search) does not
  exist on this Notion plan — discovered in Phase 1 for the cost of
  one read-only call, instead of at verification when it would have
  forced INCONCLUSIVE.
- **Cost:** baseline freeze + methods + rubric for 22 small edits is
  heavy apparatus; M6 universe sweep adds ~544 fetches to prove a
  negative. The discipline's price is now itemised (§5.1) so Keong
  can decide whether the proof is worth it — that pricing is itself
  pilot evidence for the engine decision.
- **Silent:** UGC v0.1 has nothing to say about (a) content-quality
  judgement beyond "specify a rubric" — §4.6 residual disagreement
  risk is unmanaged by the contract formalism; (b) attribution when
  all agents share one connected account (M6 step 5 is Tier 2
  invention, not UGC guidance); (c) rendering nondeterminism of the
  evidence source itself (mention titles) — hash-of-fetch is not
  hash-of-page, and the contract model assumes stable evidence.

---

*End of Tier 2 specification. Next: AEG readiness check, Gate 1
decisions by Keong (A1–A10, §1.3 adjustments, §4.3 verify variant,
§5.2 M6 acceptance, D). No Notion edit is authorised by this document.*
