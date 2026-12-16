#!/usr/bin/env python3
import json,pathlib,re,difflib,hashlib,ast,subprocess,sys
sys.path.insert(0,str(pathlib.Path.home()/"workspace/notion_review"))
from compute_metrics_v2 import metrics, extract_blocks
ROOT=pathlib.Path.home()/"workspace/ugc-live-pilot"
def load_text(p):
 d=json.load(open(p)); sc=d.get("structured_content") or d.get("result",{}).get("structuredContent") or {}; return d,sc,sc.get("text","")
def norm(t):
 m=re.search(r"<content>(.*)</content>",t,re.S); body=m.group(1) if m else ""
 body=re.sub(r'<mention url="([^"]+)">.*?</mention>',r'<mention url="\1" />',body,flags=re.S)
 lines=[l.rstrip() for l in body.splitlines()]
 return lines
def props(t):
 m=re.search(r"<properties>\s*(\{.*?\})\s*</properties>",t,re.S)
 try: return json.loads(m.group(1)) if m else {}
 except: return {"_parse_error":m.group(1)[:200] if m else None}
base_metrics=json.load(open(ROOT/"baseline/baseline-metrics.json"))
out={}
for pg in base_metrics["pages"]:
 slug,pid=pg["slug"],pg["page_id"]
 _,bsc,btext=load_text(ROOT/"baseline"/pg["evidence_file"])
 _,nsc,ntext=load_text(ROOT/"verification/fetch"/f"fetch_{slug}_{pid}.json")
 bl,nl=norm(btext),norm(ntext)
 diff=list(difflib.unified_diff(bl,nl,lineterm="",n=3))
 added=[l[1:] for l in diff if l.startswith("+") and not l.startswith("+++")]
 removed=[l[1:] for l in diff if l.startswith("-") and not l.startswith("---")]
 # code parse
 parses=[]
 for lang,code in extract_blocks(ntext):
  if lang in ("py","python"):
   try: ast.parse(code); ok=True; err=None
   except Exception as e: ok=False; err=str(e)
  elif lang in ("bash","sh","shell"):
   r=subprocess.run(["bash","-n"],input=code,text=True,capture_output=True); ok=r.returncode==0; err=r.stderr.strip() or None
  elif lang=="json":
   try: json.loads(code); ok=True; err=None
   except Exception as e: ok=False; err=str(e)
  else: ok=None; err="unchecked"
  parses.append({"lang":lang,"ok":ok,"error":err,"chars":len(code)})
 headings=[l for l in nl if re.match(r"#{1,4} ",l)]
 bheadings=[l for l in bl if re.match(r"#{1,4} ",l)]
 out[slug]={"page_id":pid,"title":nsc.get("title"),"last_edited":nsc.get("page_last_edited_at"),"props":{k:props(ntext).get(k) for k in ("Title","Status","Visibility")},"baseline_props":{k:props(btext).get(k) for k in ("Title","Status","Visibility")},
 "metrics":metrics(ntext),"baseline_metrics":pg["frozen_metrics"],"headings":headings,"baseline_headings":bheadings,
 "added_lines":added,"removed_lines":removed,"diff":diff,"code_parse":parses,
 "added_text":"\n".join(added)}
 print("\n===",slug,nsc.get("page_last_edited_at"),out[slug]["props"],"CBC",out[slug]["metrics"]["code_before_concept"],"flags",[out[slug]["metrics"][k] for k in ("has_goal","has_why","has_verify")],"base",[pg["frozen_metrics"][k] for k in ("has_goal","has_why","has_verify")])
 print("headings:",headings)
 print(f"added {len(added)} removed {len(removed)}")
 for l in added: print("+",l)
 for l in removed: print("-",l)
 print("parse",parses)
json.dump(out,open(ROOT/"verification/analysis.json","w"),ensure_ascii=False,indent=2)
