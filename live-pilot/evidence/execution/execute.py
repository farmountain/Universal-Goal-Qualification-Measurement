#!/usr/bin/env python3
"""UGQM Tier 3 executor: one intervention per write, re-fetch + verify each.
Stops on any contradiction/failure. Usage: execute.py START END (1-based, inclusive)
Records accumulate in records.json beside this script."""
import difflib, hashlib, json, os, re, subprocess, sys
from datetime import datetime, timezone

ROOT = os.path.expanduser('~/workspace/ugc-live-pilot')
EX = os.path.join(ROOT, 'evidence/execution')
CLI = '/opt/hatch/bin/notion-cli'

PAGES = {
 '02-overview': ('40ece9e8954181fd9daeea141e564bde', '<page url="https://app.notion.com/p/277ce9e8954180988abadfb6d7d085d8">'),
 '03-overview': ('40ece9e895418195b260e2b7ef45e10f', '## Sessions'),
 '04-overview': ('40dce9e895418144ac94dc7c9133a714', '<page url="https://app.notion.com/p/40dce9e8954181499191e4ea34e5dc1e">'),
 '05-overview': ('40dce9e8954181f2bbdce5e78459f961', '<page url="https://app.notion.com/p/40dce9e8954181fdae05d1dfbd2e6e53">'),
 '06-overview': ('3f2ce9e8954180e5bcc9c5c01ff93e2f', '1. Understand Hermes Agent'),
 '07-overview': ('40dce9e8954181828c0dca8eb412626a', '<page url="https://app.notion.com/p/40dce9e895418164a33df07ff8fd35e0">'),
 '08-overview': ('40dce9e89541818bb71bec7f260c8242', '<page url="https://app.notion.com/p/40dce9e8954181a1a19be2bf239f9460">'),
 '09-overview': ('40dce9e895418110ab6fe1f11a635e9d', '<page url="https://app.notion.com/p/40dce9e8954181a9bbd2f873b1f08ed7">'),
 '10-overview': ('40dce9e895418122bf63e9964258b135', '<page url="https://app.notion.com/p/40dce9e895418138bea2ebc777825425">'),
 '02-lab0': ('277ce9e8954180988abadfb6d7d085d8', '### 1. Install Provider SDKs'),
}
BASELINE_FILE = {slug: os.path.join(ROOT, 'baseline', f'fetch_{slug}_{pid}.json')
                 for slug, (pid, _) in PAGES.items()}

# (slug, kind, anchor_override_or_None, added_text)
INTERVENTIONS = [
 ('02-overview','why',None,
  "### Why this series\n\nThis series is for readers who can call a model but cannot yet make an agent reliable: state, tools, recovery and proof of outcome are where demos usually break. It sits after the structured-output and system-prompt prerequisites named above, and it prepares the ground for later work on agent architecture and evaluation by building the LangChain components and the LangGraph control system hands-on, lab by lab."),
 ('02-overview','verify',None,
  "### Verify\n\n**Readiness check:** you can explain what structured output is for (used in Lab 2) and how a system prompt sets instruction hierarchy (used in Lab 3), the two prerequisites named above.\n\n**Completion check:** your final Open Agent Reliability Lab agent can reason, retrieve knowledge, use tools and maintain state in one run, and you can show evidence that it achieved its goal rather than only showing its final answer."),
 ('03-overview','goal',None,
  "### Goal\n\nBy the end of this series you will be able to build a tiny Transformer from scratch and explain how tokenization, attention, pretraining and optimization fit together; adapt models with fine-tuning, distillation and model merging; and assemble RAG, tool use and multi-agent planning into a capstone domain agent that you can evaluate, deploy and observe."),
 ('03-overview','why',None,
  "### Why this series\n\nThis series is for readers who know individual LLM topics but cannot yet connect data, training, serving, applications and safety/ops into one system. It is the broad foundation course in this library: later, narrower series on agents, MCP, RAG, evaluation and production assume the stack map and vocabulary built here, session by session in runnable Colab notebooks."),
 ('03-overview','verify',None,
  "### Verify\n\n**Readiness check:** you can open and run a Google Colab notebook, since every session in this series comes with runnable Colab code.\n\n**Completion check:** your capstone ships an end-to-end domain agent, and you can point to where its RAG or memory, tool use, evaluation and deployment pieces sit in the stack from data to safety/ops."),
 ('04-overview','goal',None,
  "### 学习目标\n\n完成本系列后，你将能够判断一个任务应使用确定性工作流、Agent 还是受治理的 Agent，并说明理由；能够设计 Tool Calling、编排、状态管理与安全治理的边界；并能够用成本、延迟与评估指标检查一个生产级 Agent Runtime 是否真正有效，而不是只看它能否完成演示。"),
 ('04-overview','why',None,
  "### 为什么需要本系列\n\n本系列面向需要把 AI Agents 落到企业生产环境的架构师与工程师：难点不在让模型调用一次工具，而在自主性、状态、安全、成本与延迟之间划清边界。它建立在 Lab 5 的 Tools & Function Calling 与 ReAct、Plan-and-Execute 控制模式之上，并为后续的 MCP、评估与生产部署系列提供 Agent 架构层面的判断框架。"),
 ('05-overview','goal',None,
  "### 学习目标\n\n完成本系列后，你将能够解释 MCP 的 Host、Client、Server 架构以及 Tools、Resources、Prompts 三大原语各自负责什么；能够判断一个内部系统或第三方工具应如何通过 MCP 暴露给 Agent；并能够从安全与治理角度检查这种暴露是否可控，而不只是能被调用。"),
 ('05-overview','why',None,
  "### 为什么需要本系列\n\n本系列面向正在把内部系统和第三方工具接入 Agent 的企业团队：每接一个工具就写一套定制集成，会形成 N×M 的集成负担，也会把安全边界留到最后。它承接 Tool Calling 中 MCP 与 function calling 的区别，把问题从单次工具调用推进到企业级 Agent 平台的协议、网关与实施路线。"),
 ('05-overview','verify',None,
  "### 验收：就绪与完成\n\n**就绪检查：**你能说清 function calling 与 MCP 的区别（前置阅读中已说明），并能举出一个你想暴露给 Agent 的内部系统或第三方工具。\n\n**完成检查：**你能画出 Host、Client、Server 与 Tools、Resources、Prompts 的关系，并指出你的企业 MCP 方案中安全架构与实施路线各自落在哪一步；可用本系列的 MCP 掌握程度自测逐项核对。"),
 ('06-overview','why',None,
  "### Why this series\n\nThis series is for readers who want an agent that operates beyond an IDE copilot: on files, shell, GitHub, browser and MCP tools, including remote machines and persistent gateways. It builds on the agent-architecture and MCP prerequisites named above, then moves from understanding and installing Hermes to hands-on labs such as the Gmail organizer and multi-profile WhatsApp control."),
 ('06-overview','lead-in','<quote>',
  "**Concept:** Read the diagram top to bottom. A user goal enters Hermes Agent, where reasoning, planning, memory, skills, tool selection and delegation decide the next step; Hermes then acts through files, shell, GitHub, browser and MCP tools on the real world. That loop is why Hermes is presented here as an autonomous agent, not merely an IDE completion engine."),
 ('07-overview','why',None,
  "### Why this series\n\nThis series is for enterprise teams whose knowledge is heterogeneous — many sources, structures, update rates and risk levels — so one ingestion pipeline, one chunking algorithm or one retrieval method cannot fit all of it. It builds on the RAG, grounding, citation and agent-orchestration prerequisites above, and it sets up the evaluation series that follows by defining what evidence an agent's claims must pass."),
 ('07-overview','verify',None,
  "### Verify\n\n**Readiness check:** you can describe your sources by structure, update frequency and risk level, and you have the RAG, grounding and citation prerequisites named above.\n\n**Completion check:** for one source and one query type, you can state which ingestion route and retrieval strategy you chose, why cheaper or simpler routes were rejected, and what evidence would have to pass before an agent may act on the result."),
 ('08-overview','goal',None,
  "### Goal\n\nBy the end of this series you will be able to choose metrics for LLM answer quality, RAG retrieval and generation, and agentic behaviour, and interpret each formula's failure modes; separate component-level scores from end-to-end system outcomes; and assemble those metrics into a production evaluation framework that also covers safety, robustness, latency, cost and evaluator quality."),
 ('08-overview','why',None,
  "### Why this series\n\nThis series is for builders who can already produce answers with an LLM, RAG pipeline or agent, but cannot yet prove the system works: good retrieval recall can still end in a wrong answer, and successful tool calls can still miss the business objective. It builds on the evaluation, prompt-evaluation and enterprise-RAG evaluation prerequisites above, and it supplies the measurement layer that production and governance decisions later depend on."),
 ('08-overview','verify',None,
  "### Verify\n\n**Readiness check:** you can name which system you are evaluating — LLM, RAG pipeline or agent — and state its intended outcome in one sentence, so metrics can be tied to that outcome.\n\n**Completion check:** for that system you can present component-level and end-to-end results side by side, explain one failure mode behind each weak metric, and show how latency and cost were measured alongside quality."),
 ('09-overview','why',None,
  "### 为什么需要本系列\n\n本系列面向已经训练或选定模型、却还没把模型变成稳定生产服务的团队：分类模型可能只需一次矩阵计算，企业级 AI Agent 却要同时处理多轮推理、知识检索、工具调用、状态管理与结果验证。它承接推理加速、模型部署与可观测性三个前置 Session，把性能、可靠性、经济性、可观测性与治理放进同一套生产架构中讨论。"),
 ('10-overview','goal',None,
  "### 学习目标\n\n完成本系列后，你将能够设计云原生 AI 的完整架构，把模型、数据、API、Agent 与工作流组织成可弹性扩展的系统；能够为部署模式、多租户与安全架构作出选型并说明权衡；并能够用可观测性与 FinOps 同时检查质量、性能和成本，而不是只把 LLM 部署到 Kubernetes 就算完成。"),
 ('10-overview','why',None,
  "### 为什么需要本系列\n\n本系列面向企业 AI 架构师：把 LLM 放上 Kubernetes 只是部署动作，真正的难点是计算资源、安全策略与运维体系能否支撑可持续交付的智能系统。它建立在推理引擎与硬件、生产可靠性两个前置主题之上，把单机推理与可靠性问题推进到平台层面的架构、治理与成本决策。"),
 ('10-overview','verify',None,
  "### 验收：就绪与完成\n\n就绪检查：你能说明推理引擎与硬件如何影响部署选择，并能举出一个生产可靠性问题（例如扩缩容或故障恢复）作为本系列要解决的例子。\n\n完成检查：你能拿出一份云原生 AI 架构说明，覆盖 API 集成、部署模式、安全与多租户，并指出可观测性与 FinOps 指标将如何同时检查质量、性能和成本。"),
 ('02-lab0','verify',None,
  "### Verify\n\nAfter sections 1–3, check the setup without making a paid API call:\n\n- **SDKs installed:** importing the integration package for each provider you installed (for example `langchain_anthropic` or `langchain_openai`) finishes without an import error.\n- **.env configured:** the `.env` file exists in the root of `langgraph-agent-lab`, `load_dotenv()` runs, and each provider key you plan to use is present and non-empty — check presence only, never print the key.\n- **Model router wired:** calling `get_model` with a configured provider name returns a chat-model object, and an unsupported provider name raises the router's `ValueError`; neither check sends a request."),
]

def sha_bytes(b): return hashlib.sha256(b).hexdigest()
def now(): return datetime.now(timezone.utc).isoformat().replace('+00:00','Z')

def call_tool(name, args):
    p = subprocess.run([CLI,'call-tool','--name',name,'--arguments-json',json.dumps(args,ensure_ascii=False)],
                       capture_output=True, text=True, timeout=180)
    return p.returncode, p.stdout, p.stderr

def parse_fetch(raw):
    d = json.loads(raw)
    sc = d.get('structured_content') or {}
    return d, sc

def content_of(sc):
    txt = sc.get('text','')
    m = re.search(r'<content>(.*?)</content>', txt, re.S)
    return m.group(1) if m else txt

def normalise(content):
    c = re.sub(r'<mention url="([^"]+)">.*?</mention>', r'<mention url="\1" />', content, flags=re.S)
    lines = [ln.rstrip() for ln in c.strip('\n').split('\n')]
    return lines

def props_of(sc):
    txt = sc.get('text','')
    m = re.search(r'<properties>\n(.*?)\n</properties>', txt, re.S)
    if not m: return {}
    try: return json.loads(m.group(1))
    except Exception: return {'_unparsed': m.group(1)[:200]}

def fences(lines):
    out, cur = [], None
    for ln in lines:
        if ln.startswith('```'):
            if cur is None: cur = [ln]
            else: cur.append(ln); out.append('\n'.join(cur)); cur = None
        elif cur is not None: cur.append(ln)
    if cur is not None: out.append('\n'.join(cur))
    return out

def body_len(added):
    parts = added.split('\n\n',1)
    body = parts[1] if len(parts)>1 else added
    return len(body.replace('\n',''))

def fail(msg):
    print('STOP:', msg); sys.exit(1)

def main():
    start, end = int(sys.argv[1]), int(sys.argv[2])
    assert len(INTERVENTIONS)==22
    # preflight lengths / no pct
    for i,(slug,kind,anchor,added) in enumerate(INTERVENTIONS,1):
        bl = body_len(added)
        lo,hi = (80,600) if kind=='lead-in' else (40,800) if slug=='02-lab0' else (40,600)
        if not (lo<=bl<=hi): fail(f'preflight length #{i} {slug} {kind} body={bl} not in {lo}-{hi}')
        if '%' in added: fail(f'preflight pct #{i}')
    records_path = os.path.join(EX,'records.json')
    records = json.load(open(records_path)) if os.path.exists(records_path) else []
    done = {r['n'] for r in records if r.get('status')=='applied-verified'}
    # expected state per page: from records' last after, else baseline
    expected = {}
    for slug,(pid,_) in PAGES.items():
        d = json.load(open(BASELINE_FILE[slug])); sc = d['structured_content']
        expected[slug] = {'lines': normalise(content_of(sc)), 'title': sc.get('title'),
                          'props': props_of(sc), 'edited': sc.get('page_last_edited_at'), 'source':'baseline'}
    for r in records:
        if r.get('status')=='applied-verified':
            d = json.load(open(os.path.join(ROOT,r['after_path']))); sc = d['structured_content']
            expected[r['slug']] = {'lines': normalise(content_of(sc)), 'title': sc.get('title'),
                                   'props': props_of(sc), 'edited': sc.get('page_last_edited_at'),
                                   'source': f"after #{r['n']}"}
    for n in range(start,end+1):
        if n in done: print(f'#{n} already done, skip'); continue
        slug,kind,anchor_override,added = INTERVENTIONS[n-1]
        pid, default_anchor = PAGES[slug]
        anchor = anchor_override or default_anchor
        pdir = os.path.join(EX,slug); os.makedirs(pdir,exist_ok=True)
        tag = f'{n:02d}-{kind}'
        rec = {'n':n,'slug':slug,'page_id':pid,'kind':kind,'anchor':anchor,'body_chars':body_len(added)}
        # 1 fresh fetch before
        rc,out,err = call_tool('notion-fetch',{'id':pid})
        before_path = os.path.join(pdir,f'{tag}-before.json')
        open(before_path,'w').write(out)
        rec['before_path']=os.path.relpath(before_path,ROOT); rec['before_sha256']=sha_bytes(out.encode())
        rec['before_fetched_at']=now()
        if rc!=0: fail(f'#{n} before-fetch rc={rc} err={err[:300]} out={out[:300]}')
        d,sc = parse_fetch(out)
        if not d.get('ok'): fail(f'#{n} before-fetch not ok: {out[:500]}')
        lines = normalise(content_of(sc)); props = props_of(sc)
        exp = expected[slug]
        if sc.get('title')!=exp['title']: fail(f"#{n} title contradiction: {sc.get('title')!r} vs {exp['title']!r}")
        for k in ('Status','Visibility','Title'):
            if props.get(k)!=exp['props'].get(k):
                fail(f"#{n} property {k} contradiction: {props.get(k)!r} vs {exp['props'].get(k)!r}")
        if sc.get('page_last_edited_at')!=exp['edited']:
            fail(f"#{n} page_last_edited_at contradiction vs {exp['source']}: {sc.get('page_last_edited_at')} vs {exp['edited']}")
        if lines!=exp['lines']:
            dl=list(difflib.unified_diff(exp['lines'],lines,lineterm=''))
            fail(f"#{n} content contradiction vs {exp['source']}:\n"+'\n'.join(dl[:40]))
        if anchor not in '\n'.join(lines): fail(f'#{n} anchor not found: {anchor!r}')
        rec['expected_source']=exp['source']; rec['title']=sc.get('title')
        rec['status_prop']=props.get('Status'); rec['visibility_prop']=props.get('Visibility')
        rec['before_edited_at']=sc.get('page_last_edited_at')
        # 2 added text evidence
        added_path=os.path.join(pdir,f'{tag}-added.md'); open(added_path,'w').write(added+'\n')
        rec['added_path']=os.path.relpath(added_path,ROOT); rec['added_sha256']=sha_bytes((added+'\n').encode())
        # 3 write
        rec['write_started_at']=now()
        rc,out,err = call_tool('notion-update-page',{
            'page_id':pid,'command':'insert_content','content':added,
            'position':{'type':'before_content','anchor':anchor},'allow_async':False})
        rec['write_finished_at']=now()
        wpath=os.path.join(pdir,f'{tag}-write-result.json'); open(wpath,'w').write(out if out else json.dumps({'rc':rc,'stderr':err}))
        rec['write_result_path']=os.path.relpath(wpath,ROOT); rec['write_result_sha256']=sha_bytes(open(wpath,'rb').read())
        rec['write_rc']=rc
        try: wd=json.loads(out) if out else {}
        except Exception: wd={}
        rec['write_ok']=wd.get('ok'); rec['write_warnings']=wd.get('warnings') or (wd.get('result') or {}).get('warnings')
        # 4 re-fetch after regardless (uncertain-write protocol)
        rc2,out2,err2 = call_tool('notion-fetch',{'id':pid})
        after_path=os.path.join(pdir,f'{tag}-after.json'); open(after_path,'w').write(out2)
        rec['after_path']=os.path.relpath(after_path,ROOT); rec['after_sha256']=sha_bytes(out2.encode())
        rec['after_fetched_at']=now()
        if rc2!=0: 
            rec['status']='STOP-after-fetch-failed'; records.append(rec); json.dump(records,open(records_path,'w'),ensure_ascii=False,indent=1)
            fail(f'#{n} after-fetch rc={rc2} err={err2[:300]}')
        d2,sc2=parse_fetch(out2); lines2=normalise(content_of(sc2)); props2=props_of(sc2)
        rec['after_edited_at']=sc2.get('page_last_edited_at')
        # diff
        diff=list(difflib.unified_diff(lines,lines2,fromfile='before-normalised',tofile='after-normalised',lineterm=''))
        dpath=os.path.join(pdir,f'{tag}-diff.txt'); open(dpath,'w').write('\n'.join(diff)+'\n')
        rec['diff_path']=os.path.relpath(dpath,ROOT); rec['diff_sha256']=sha_bytes(open(dpath,'rb').read())
        added_lines=[l[1:] for l in diff if l.startswith('+') and not l.startswith('+++')]
        removed_lines=[l[1:] for l in diff if l.startswith('-') and not l.startswith('---')]
        rec['added_lines']=len(added_lines); rec['removed_lines']=len(removed_lines)
        rec['added_lines_text']=added_lines; rec['removed_lines_text']=removed_lines
        # checks
        checks={}
        checks['write_ok']=bool(wd.get('ok'))
        checks['no_warnings']=not rec['write_warnings']
        checks['removed_zero']=len(removed_lines)==0
        checks['title_unchanged']=sc2.get('title')==exp['title']
        checks['props_unchanged']=all(props2.get(k)==exp['props'].get(k) for k in ('Status','Visibility','Title'))
        checks['fences_unchanged']=fences(lines)==fences(lines2)
        head=added.split('\n')[0]
        # rendered heading may keep ### ; lead-in bold may render <b>Concept:</b>
        if kind=='lead-in':
            checks['present_once']=('\n'.join(lines2).count('Read the diagram top to bottom')==1)
            idx=[i for i,l in enumerate(lines2) if 'Read the diagram top to bottom' in l]
            qidx=[i for i,l in enumerate(lines2) if l.strip()=='<quote>']
            checks['placement']=bool(idx and qidx and idx[0]<qidx[0] and all(not lines2[j].strip() for j in range(idx[0]+1,qidx[0])))
            # CBC false: marker before first fence
            text2='\n'.join(lines2); fence_i=text2.find('```')
            markers=[text2.find(m) for m in ('Goal','学习目标','why','为什么','概念','Concept') if text2.find(m)>=0]
            checks['cbc_false']=bool(markers and min(markers)<fence_i)
        else:
            checks['present_once']=sum(1 for l in lines2 if l.strip()==head)==1
            hidx=[i for i,l in enumerate(lines2) if l.strip()==head]
            aidx=[i for i,l in enumerate(lines2) if anchor in l]
            checks['placement']=bool(hidx and aidx and hidx[0]<aidx[0])
        # key phrase present (single-paragraph added text has no blank-line
        # split: probe the whole text, e.g. #12 lead-in; fix 2026-12-14)
        _parts=added.split('\n\n',1)
        _probe=_parts[1] if len(_parts)>1 else _parts[0]
        checks['body_present']=_probe[:40].replace('**','') in '\n'.join(lines2).replace('<b>','').replace('</b>','')
        # no raw-markup artifact in added lines (e.g. literal \*\* from #10)
        checks['no_markup_artifact']=not any('\\*\\*' in l or '**' in l for l in added_lines)
        # normalised diff exactly as planned: leading blank + planned lines
        # with bold/code rendered as Notion renders them (<b>/<code>);
        # model validated against clean interventions 1-9, 11, 12 and
        # correctly rejects the original #10 artifact lines
        def _render(line):
            line=re.sub(r'\*\*(.+?)\*\*',r'<b>\1</b>',line)
            return re.sub(r'`([^`]+)`',r'<code>\1</code>',line)
        checks['diff_as_planned']=added_lines==['']+[_render(l) for l in added.split('\n')]
        rec['checks']=checks
        rec['drift_check']='pass' if all(checks.values()) else 'FAIL'
        rec['status']='applied-verified' if all(checks.values()) else 'STOP-check-failed'
        records.append(rec); json.dump(records,open(records_path,'w'),ensure_ascii=False,indent=1)
        print(f"#{n} {slug} {kind}: write_ok={checks['write_ok']} warnings={rec['write_warnings']} "
              f"+{len(added_lines)}/-{len(removed_lines)} checks={checks}")
        if not all(checks.values()):
            fail(f'#{n} check failed; see {dpath}')
        expected[slug]={'lines':lines2,'title':sc2.get('title'),'props':props2,
                        'edited':sc2.get('page_last_edited_at'),'source':f'after #{n}'}
    print('range complete',start,end)

if __name__=='__main__': main()
