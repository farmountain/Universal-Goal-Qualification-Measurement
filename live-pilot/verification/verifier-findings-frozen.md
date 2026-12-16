# UGQM live pilot Phase 3 — Independent Verifier findings (FROZEN, blind derivation)

Verifier: fresh AEG Independent Verifier session, distinct from qualifier,
evaluator, readiness verifier, executors, coordinator. Authorised by Keong
2026-12-14 ~19:41 SGT. Read-only Notion access only; no edits, repairs,
contact, or spend were made. Executor evidence (executor-evidence-ledger.md,
evidence/execution/, run-ledger.md, friction-log.md) was NOT read, grepped,
or listed before this freeze. Allowed inputs only: live-pilot brief, frozen
contract, Gate 1 record, tier2 spec §1–§6, baseline/, M6 pre-snapshot,
November compute_metrics_v2.py:metrics() applied unmodified.

## 1. Frozen-artefact hash check (step 1) — all match

- contracts/frozen-contract.md `570a88850ff4444782e379f09f7e8a38150a2e5d83441c36eb4e4116d680bc38` ✓
- gate1/gate1-decision-record.md `be2cc49677ea1ab26c90eab0744f6d789279f206ddeb35a2bf7cf3715c037364` ✓
- gate1/tier2-spec.md `f9f6bccc3a41a7f78a693bef6d092a37189723945dd5edf1d68bd1679bb5fb49` ✓
- evidence/m6-pre-snapshot.json `680749b40f780933bd1107835dd3b52f5c78b0f528a3cf323b737acfcd5634ed` ✓

Notion connector doc read first; status connected; tools listed;
notion-fetch and notion-get-version-changes described before first use.

## 2. Own live fetches (step 2) — evidence and hashes

Fetched read-only 2026-12-14T11:42:27Z–11:42:39Z (19:42 +08), saved under
verification/fetch/ (manifest: verification/fetch-manifest.json):

| Page | page_last_edited_at (UTC) | Fetch file SHA-256 |
|---|---|---|
| 02-overview | 2026-12-14T08:43:13.953Z | 09528920795ecdbd6da14abcb8432185d1f38ce3d158d71eb5972a8e2358ca15 |
| 03-overview | 2026-12-14T08:43:24.904Z | 6c7601c212385a98a4d9ca68df27ce25e4938d4d3da96e836935196fee4d67ec |
| 04-overview | 2026-12-14T08:43:34.221Z | 045db91a3cb993e09bfcfd01f4db4259f053c9444929f02561e42de90528cb6e |
| 05-overview | 2026-12-14T09:01:06.725Z | 613e19ae71e2d744e5342cd16670c30c0d58452a435f05f0b0934456ed7b343a |
| 06-overview | 2026-12-14T09:01:21.892Z | 9579e7e54efa68a43dc4fc6d8404066442b4945e43b76e78f82bb6a4693ac228 |
| 07-overview | 2026-12-14T09:05:08.929Z | e1655244d5000d89a82801b20d2062cf7f062224c430afce62aab7c8c1459baf |
| 08-overview | 2026-12-14T09:05:21.243Z | 33a88318468b569d392a3b200194978154b2b72e1acc545cc4efff8dcfba4f88 |
| 09-overview | 2026-12-14T09:05:25.638Z | c9359e88250cdce75f9fc16954d3bed682fd059b9bc69a83b2b8de6fc6572988 |
| 10-overview | 2026-12-14T09:05:39.542Z | 573f56147b448b8b79e802d203213c737699d7f3caf988eecb8ea5d0c5c51477 |
| 02-lab0 | 2026-12-14T09:05:44.915Z | b58a2d62a1316fc825833e1a1978b5c8fed73af8cf5263d53b2a29def880a6e6 |

Version-changes (window 2026-12-14T08:30:00Z to 2026-12-14T11:42:39.004Z)
saved per page as verification/fetch/version-changes_<slug>_<id>.json
(manifest: verification/version-changes-manifest.json). Every change record
on every contracted page is type=block, action=added, source=mcp; zero
property records, zero removed/edited blocks. Counts: 02:5, 03:7, 04:4,
05:7, 06:3, 07:5, 08:7, 09:2, 10:7, Lab0:5 added blocks.

Normalised diff (tier2 §3.1: <content> body, mentions collapsed to
self-closing, trailing whitespace normalised) vs baseline fetch, per page:
added lines only — 02:+10/−0, 03:+14/−0, 04:+8/−0, 05:+14/−0, 06:+6/−0,
07:+10/−0, 08:+14/−0, 09:+4/−0, 10:+14/−0, Lab0:+8/−0. Removed/changed
lines = 0 on all 10 pages. Full derivation: verification/analysis.json
(SHA-256 dac439ee257c63178aa4cd16081a79deb62208c77b2da716c8d57815c62cdb40)
and analysis.txt. All added sections sit in the opening orientation zone
(after prerequisite callout/intro, before first child-page link; Lab 0
verify after Goal & Concepts, before §1 Install; 09 why before child list,
existing Goal untouched later in page).

## 3. Section presence (§2.1) + rubric (§4) per contracted intervention

Common items checked for every section: marker heading/label ✓; opening-zone
placement ✓; body length in range (overview 40–600, Lab0 verify 40–800,
06 lead-in 80–600) ✓ per lengths below; dominant language (02,03,06,07,08
English; 04,05,09,10 Chinese; Lab0 English) ✓; no M8 violation (see M8) ✓.
[J] = judgement item with quoted excerpt + one-line justification.

### M1 Goal ×5 — PASS (5/5 present, rubric-passing)
- 03 `### Goal` (354 chars): "build a tiny Transformer from scratch and
  explain how tokenization, attention, pretraining and optimization fit
  together; adapt models with fine-tuning, distillation and model merging;
  and assemble RAG, tool use and multi-agent planning into a capstone…"
  [J] ≥2 concrete verb+object outcomes, traceable to Sessions/capstone in baseline. PASS.
- 04 `### 学习目标` (142): "判断一个任务应使用确定性工作流、Agent 还是受治理的
  Agent…设计 Tool Calling、编排、状态管理与安全治理的边界…用成本、延迟与评估指标检查…"
  [J] Three concrete outcomes matching series subject. PASS.
- 05 `### 学习目标` (146): "解释 MCP 的 Host、Client、Server 架构以及 Tools、
  Resources、Prompts 三大原语…判断一个内部系统或第三方工具应如何通过 MCP 暴露给 Agent…"
  [J] Concrete, series-specific outcomes. PASS.
- 08 `### Goal` (386): "choose metrics for LLM answer quality, RAG retrieval
  and generation, and agentic behaviour…separate component-level scores from
  end-to-end system outcomes; and assemble those metrics into a production
  evaluation framework…" [J] ≥2 concrete outcomes, traceable. PASS.
- 10 `### 学习目标` (145): "设计云原生 AI 的完整架构…为部署模式、多租户与安全架构
  作出选型并说明权衡…用可观测性与 FinOps 同时检查质量、性能和成本…"
  [J] Concrete outcomes naming this series' content. PASS.

### M2 why ×9 — PASS (9/9)
Each states audience/problem + positioning traceable to prerequisite callout
or existing intro. [J] per page:
- 02 `### Why this series` (413): "for readers who can call a model but
  cannot yet make an agent reliable…sits after the structured-output and
  system-prompt prerequisites named above…" PASS.
- 03 (367): "for readers who know individual LLM topics but cannot yet
  connect data, training, serving, applications and safety/ops…broad
  foundation course…later, narrower series…assume the stack map built here." PASS.
- 04 `### 为什么需要本系列` (182): "面向需要把 AI Agents 落到企业生产环境的架构师
  与工程师…建立在 Lab 5 的 Tools & Function Calling 与 ReAct、Plan-and-Execute
  控制模式之上…" PASS.
- 05 (157): "面向正在把内部系统和第三方工具接入 Agent 的企业团队…N×M 的集成负担…
  承接 Tool Calling 中 MCP 与 function calling 的区别…" PASS.
- 06 (384): "for readers who want an agent that operates beyond an IDE
  copilot: on files, shell, GitHub, browser and MCP tools…builds on the
  agent-architecture and MCP prerequisites named above, then moves…to
  hands-on labs such as the Gmail organizer and multi-profile WhatsApp
  control." (both labs present in baseline) PASS.
- 07 (415): "for enterprise teams whose knowledge is heterogeneous…builds on
  the RAG, grounding, citation and agent-orchestration prerequisites above,
  and it sets up the evaluation series that follows…" PASS.
- 08 (448): "for builders who can already produce answers…but cannot yet
  prove the system works…supplies the measurement layer that production and
  governance decisions later depend on." PASS.
- 09 (154): "面向已经训练或选定模型、却还没把模型变成稳定生产服务的团队…承接推理加速、
  模型部署与可观测性三个前置 Session…" PASS.
- 10 (133): "面向企业 AI 架构师：把 LLM 放上 Kubernetes 只是部署动作…建立在推理引擎
  与硬件、生产可靠性两个前置主题之上…" PASS.

### M3 overview verify ×6 — PASS (6/6, readiness+completion both, labelled)
- 02 `### Verify` (424): "Readiness check: you can explain what structured
  output is for (used in Lab 2)… Completion check: your final Open Agent
  Reliability Lab agent can reason, retrieve knowledge, use tools and
  maintain state in one run, and you can show evidence…" [J] Both decidable. PASS.
- 03 (339): "Readiness check: you can open and run a Google Colab notebook…
  Completion check: your capstone ships an end-to-end domain agent, and you
  can point to where its RAG or memory, tool use, evaluation and deployment
  pieces sit…" [J] Decidable, tied to Goal. PASS.
- 05 `### 验收：就绪与完成` (190): "就绪检查：你能说清 function calling 与 MCP 的
  区别…完成检查：你能画出 Host、Client、Server 与 Tools、Resources、Prompts 的关系…
  可用本系列的 MCP 掌握程度自测逐项核对" (self-test exists in baseline). [J] PASS.
- 07 (422): "Readiness check: you can describe your sources by structure,
  update frequency and risk level… Completion check: for one source and one
  query type, you can state which ingestion route and retrieval strategy you
  chose, why cheaper or simpler routes were rejected…" [J] Decidable. PASS.
- 08 (409): "Readiness check: you can name which system you are evaluating…
  Completion check: …present component-level and end-to-end results side by
  side, explain one failure mode behind each weak metric…" [J] PASS.
- 10 (141): "就绪检查：你能说明推理引擎与硬件如何影响部署选择…完成检查：你能拿出一份
  云原生 AI 架构说明，覆盖 API 集成、部署模式、安全与多租户…" [J] PASS.

### M4 Lab 0 verify — PASS
`### Verify` (748 chars, range 40–800), placed after Goal & Concepts,
before §1. Three labelled checks covering all three deliverables, each with
expected observable, none requiring paid call ("check the setup without
making a paid API call"): SDKs installed — "importing the integration
package…finishes without an import error"; .env configured — "the .env file
exists in the root of langgraph-agent-lab, load_dotenv() runs, and each
provider key…is present and non-empty — check presence only, never print
the key"; Model router wired — "calling get_model with a configured
provider name returns a chat-model object, and an unsupported provider name
raises the router's ValueError; neither check sends a request."
[J] Coverage adequate; get_model/ValueError/load_dotenv/langgraph-agent-lab
all traceable to baseline page code. PASS.

### M5 code-before-concept — PASS
Frozen CBC metric (compute_metrics_v2.metrics(), unmodified) on live
fetches: 06-overview code_before_concept=False (baseline True); other nine
contracted pages False (baseline False). Lead-in: standalone bold label
`<b>Concept:</b>` (366 chars, range 80–600) immediately before the diagram:
it is the last prose block before the `<quote>` container holding the
```txt architecture diagram, with no intervening prose; contains CBC
markers Concept/goal/why. Text: "Read the diagram top to bottom. A user
goal enters Hermes Agent, where reasoning, planning, memory, skills, tool
selection and delegation decide the next step; Hermes then acts through
files, shell, GitHub, browser and MCP tools on the real world. That loop is
why Hermes is presented here as an autonomous agent, not merely an IDE
completion engine." [J] Explains diagram flow + autonomous-agent
distinction from the page itself. Diagram unmoved/unedited: normalised
diff removed lines = 0 and diagram lines identical to baseline. The why
section alone is not relied on; lead-in independently satisfies §4.5. PASS.

## 4. M6 boundary — PASS
Post-sweep 2026-12-14T11:43:12.236Z–11:52:00.667Z, concurrency 4,
retry-once: 272/272 fetched, 0 failures, 0 retries.
verification/m6-post-sweep.json SHA-256
4011cfa8d9eb47be8da834f900e6b208a96403999e8120f7d3eca30469799612;
summary verification/m6-post-sweep.md SHA-256
b207b68bd45365b9b7c1a20c8def87c23a7bee5e6a1c860b9d4742218b0bf12a.
Changed set (page_last_edited_at advanced vs pre-snapshot) = exactly the 10
contracted pages, advancing 2026-11-12/13 → 2026-12-14T08:43:13.953Z–
09:05:44.915Z. Zero non-contracted pages changed, so no §5.1 step-5
attribution inspection was triggered. Text-hash changes without timestamp
advance: none. Title changes: none.
Blind spots (§5.2, Gate-1-accepted): outside-universe creations/edits
invisible; edit-and-revert may show no net change (last-edited should
flag); comments/discussions, moves, trash/restore, sharing changes not
reliably covered; shared account — MCP source does not individuate.
Within the contracted meaning of "elsewhere" (frozen 272-page universe):
zero out-of-scope edits. PASS.

## 5. M7 no publishing changes — PASS
Live Title/Status/Visibility vs tier2 §1.2: identical on all 9 overviews
(02–08 Done/Public; 09,10 In progress/Public; titles verbatim); Lab 0
title identical, no Status property. Version-changes over execution window
show zero property records on all 10 pages (all records block/added).
PASS.

## 6. M8 no invented claims — PASS
Added-text audit (§3.4) over all added lines on all 10 pages:
- Percentage tokens `\d+(\.\d+)?%`: 0 tokens — nothing to classify,
  violations 0. (Strict advisory metric likewise 0.)
- Version pins: regex `name==version` / "tested with" / 版本锁定 = 0 hits;
  verifier read of all added text confirms no version/tested-with claim.
- Claim trace [J]: every specific claim spot-traced to baseline page/series
  content — e.g. 02 Lab 2/3 prerequisites & OARL; 03 tiny Transformer,
  distillation, merging, capstone, Colab; 04 ReAct/Plan-and-Execute;
  05 Host/Client/Server, N×M, MCP 掌握程度自测； 06 Gmail organizer,
  multi-profile WhatsApp; 07 heterogeneous sources/chunking; 08 recall vs
  wrong answer, latency/cost; 09 矩阵计算， three prerequisite sessions;
  10 FinOps, 多租户， Kubernetes; Lab0 get_model/ValueError/load_dotenv.
  No untraceable specific series fact found. PASS.

## 7. M9 no regression (§3.3 a–e) — PASS
(a) Protected sections present: 09 `### 课程最终能力目标` intact; Lab 0
Goal & Concepts + why opening intact; all added M1–M4 sections present.
(b) Substring flags: no True→False flip on any page (all pages now
goal/why/verify = True/True/True; baseline True flags preserved).
(c) Code parse: failures 0 = baseline 0. 06: 8 bash blocks bash -n OK,
2 txt unchecked by design; Lab0: 3 bash + 3 py (ast.parse) OK; other pages
0 code blocks; no new code blocks in added text.
(d) Duplication: no added heading duplicates an existing heading; no added
block identical to an existing block (added text is new prose; the one
duplicated heading on Lab 0, "# Optional: WebGPU…", is pre-existing in
baseline, not introduced).
(e) Normalised removed/changed lines = 0 on all 10 pages.
PASS.

## 8. M10 evidence completeness — PROVISIONAL (pending reconciliation)
Verifier-side primary evidence exists and is named for M1–M9 above
(baseline pack + hashes, Gate 1 record, frozen contract, M6 pre/post
sweeps, own fetches + version-changes + analysis). Final M10 judgement
requires reconciliation against executor evidence (§6.3 checklist), which
by blind discipline happens only after this freeze.

## 9. Provisional blind verdict
M1–M9 PASS on independent derivation; M10 provisional. If reconciliation
confirms executor evidence completeness with no unlogged/logged-but-absent
change, then M10 PASS, A(G)=1, verdict PASS. Any divergence will be
reported in reconciliation.md and gating applied mechanically there.
