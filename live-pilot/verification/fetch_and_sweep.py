#!/usr/bin/env python3
import subprocess, json, hashlib, pathlib, concurrent.futures, time, datetime, sys
ROOT=pathlib.Path.home()/"workspace/ugc-live-pilot"
VER=ROOT/"verification"; FETCH=VER/"fetch"; FETCH.mkdir(parents=True,exist_ok=True)
CONTRACTED=[
 ("02-overview","40ece9e8954181fd9daeea141e564bde"),("03-overview","40ece9e895418195b260e2b7ef45e10f"),
 ("04-overview","40dce9e895418144ac94dc7c9133a714"),("05-overview","40dce9e8954181f2bbdce5e78459f961"),
 ("06-overview","3f2ce9e8954180e5bcc9c5c01ff93e2f"),("07-overview","40dce9e8954181828c0dca8eb412626a"),
 ("08-overview","40dce9e89541818bb71bec7f260c8242"),("09-overview","40dce9e895418110ab6fe1f11a635e9d"),
 ("10-overview","40dce9e895418122bf63e9964258b135"),("02-lab0","277ce9e8954180988abadfb6d7d085d8")]
def now():
    u=datetime.datetime.now(datetime.timezone.utc)
    return {"utc":u.strftime("%Y-%m-%dT%H:%M:%S.%f")[:-3]+"Z","asia_kuala_lumpur":u.astimezone(datetime.timezone(datetime.timedelta(hours=8))).isoformat(timespec="milliseconds")}
def call(tool,args):
    p=subprocess.run(["/opt/hatch/bin/notion-cli","call-tool","--name",tool,"--arguments-json",json.dumps(args)],capture_output=True,text=True,timeout=120)
    if p.returncode!=0: raise RuntimeError(p.stderr[:500]+p.stdout[:500])
    d=json.loads(p.stdout)
    if not d.get("ok"): raise RuntimeError(str(d)[:1000])
    return d
def fetch_one(pid):
    last=None
    for attempt in (1,2):
        try:
            d=call("notion-fetch",{"id":pid}); d["_attempts"]=attempt; d["_retrieved_at_verifier"]=now(); return d
        except Exception as e:
            last=e
            if attempt==1: time.sleep(5)
    raise last
# 1 contracted fetches sequential (evidence)
manifest=[]
for slug,pid in CONTRACTED:
    d=fetch_one(pid)
    fn=FETCH/f"fetch_{slug}_{pid}.json"
    data=json.dumps(d,ensure_ascii=False,indent=2).encode()
    fn.write_bytes(data)
    sc=d.get("structured_content") or d.get("result",{}).get("structuredContent") or {}
    manifest.append({"slug":slug,"page_id":pid,"file":str(fn.relative_to(ROOT)),"sha256":hashlib.sha256(data).hexdigest(),"bytes":len(data),"title":sc.get("title"),"page_last_edited_at":sc.get("page_last_edited_at"),"retrieved_at":d["_retrieved_at_verifier"],"attempts":d["_attempts"]})
    print(slug,sc.get("page_last_edited_at"),manifest[-1]["sha256"][:12],flush=True)
(VER/"fetch-manifest.json").write_text(json.dumps(manifest,ensure_ascii=False,indent=2))
fetch_end=now()
# version changes contracted
vc=[]
for slug,pid in CONTRACTED:
    try:
        d=call("notion-get-version-changes",{"page":pid,"start_time":"2026-12-14T08:30:00Z","end_time":fetch_end["utc"]})
        err=None
    except Exception as e:
        d=None; err=str(e)
    fn=FETCH/f"version-changes_{slug}_{pid}.json"
    payload={"slug":slug,"page_id":pid,"window_start":"2026-12-14T08:30:00Z","window_end":fetch_end,"error":err,"result":d}
    data=json.dumps(payload,ensure_ascii=False,indent=2).encode(); fn.write_bytes(data)
    vc.append({"slug":slug,"page_id":pid,"file":str(fn.relative_to(ROOT)),"sha256":hashlib.sha256(data).hexdigest(),"error":err})
    print("vc",slug,err,flush=True)
(VER/"version-changes-manifest.json").write_text(json.dumps(vc,ensure_ascii=False,indent=2))

# 2 M6 post sweep 272 concurrency 4 retry once (in fetch_one)
pre=json.loads((ROOT/"evidence/m6-pre-snapshot.json").read_text())
pages=pre["pages"]; start=now(); print("sweep start",start,flush=True)
def sweep(entry):
    pid=entry["page_id"]
    try:
        d=fetch_one(pid); sc=d.get("structured_content") or d.get("result",{}).get("structuredContent") or {}
        text=sc.get("text") or ""
        return {"page_id":pid,"universe_title":entry.get("universe_title"),"fetched_title":sc.get("title"),"url":sc.get("url"),"page_last_edited_at":sc.get("page_last_edited_at"),"retrieved_at":d["_retrieved_at_verifier"],"attempts":d["_attempts"],"text_sha256":hashlib.sha256(text.encode()).hexdigest(),"error":None}
    except Exception as e:
        return {"page_id":pid,"universe_title":entry.get("universe_title"),"fetched_title":None,"url":entry.get("url"),"page_last_edited_at":None,"retrieved_at":now(),"attempts":2,"text_sha256":None,"error":str(e)[:1000]}
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as ex:
    results=list(ex.map(sweep,pages))
results.sort(key=lambda x:x["page_id"]); end=now()
out={"manifest":"UGQM live pilot M6 post-sweep (Phase 3 verifier)","method":"notion-fetch read-only by ID, concurrency 4, retry once after 5s; IDs from m6-pre-snapshot.json manifest; text_sha256 over structured_content.text UTF-8","pre_snapshot_sha256":"680749b40f780933bd1107835dd3b52f5c78b0f528a3cf323b737acfcd5634ed","start":start,"end":end,"coverage":{"universe_pages":len(pages),"fetched_successfully":sum(1 for r in results if not r["error"]),"failed":sum(1 for r in results if r["error"]),"total_attempts":sum(r["attempts"] for r in results),"pages_requiring_retry":sum(1 for r in results if r["attempts"]>1)},"pages":results}
data=json.dumps(out,ensure_ascii=False,indent=2,sort_keys=True).encode()
(VER/"m6-post-sweep.json").write_bytes(data)
print("sweep done",out["coverage"],"sha",hashlib.sha256(data).hexdigest(),end,flush=True)
