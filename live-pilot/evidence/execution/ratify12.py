#!/usr/bin/env python3
"""Ratify intervention 12 from saved primary evidence + one fresh live fetch.
Authorised 2026-12-14 ~17:03 SGT. RECONSTRUCTED record: original execute.py
crashed in body_present (IndexError, single-paragraph planned text) after
write/re-fetch/diff, before appending the #12 record. Stops without ratifying
if live state contradicts after-evidence."""
import difflib, hashlib, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import execute as ex

ROOT = ex.ROOT; EX = ex.EX
slug, kind, anchor, added = ex.INTERVENTIONS[11]
assert (slug, kind) == ('06-overview', 'lead-in')
pid = ex.PAGES[slug][0]
pdir = os.path.join(EX, slug)
paths = {k: os.path.join(pdir, f'12-lead-in-{k}') for k in
         ('before.json','after.json','added.md','diff.txt','write-result.json')}
shas = {k: hashlib.sha256(open(p,'rb').read()).hexdigest() for k,p in paths.items()}
def load(p):
    d = json.load(open(p)); return d, d['structured_content']
bd, bsc = load(paths['before.json']); ad, asc = load(paths['after.json'])
_, psc = load(os.path.join(pdir, '11-why-after.json'))
blines = ex.normalise(ex.content_of(bsc)); alines = ex.normalise(ex.content_of(asc))
plines = ex.normalise(ex.content_of(psc))
bprops, aprops = ex.props_of(bsc), ex.props_of(asc)
added_file = open(paths['added.md']).read()
wd = json.load(open(paths['write-result.json']))
diff = list(difflib.unified_diff(blines, alines, fromfile='before-normalised',
                                 tofile='after-normalised', lineterm=''))
added_lines = [l[1:] for l in diff if l.startswith('+') and not l.startswith('+++')]
removed_lines = [l[1:] for l in diff if l.startswith('-') and not l.startswith('---')]
atext = '\n'.join(alines)
idx = [i for i,l in enumerate(alines) if 'Read the diagram top to bottom' in l]
qidx = [i for i,l in enumerate(alines) if l.strip() == '<quote>']
fence_i = atext.find('```')
markers = [atext.find(m) for m in ('Goal','学习目标','why','为什么','概念','Concept') if atext.find(m) >= 0]
checks = {
 'write_ok': bool(wd.get('ok')),
 'no_warnings': not (wd.get('warnings') or (wd.get('result') or {}).get('warnings')),
 'removed_zero': len(removed_lines) == 0,
 'title_unchanged': asc.get('title') == bsc.get('title'),
 'props_unchanged': all(aprops.get(k) == bprops.get(k) for k in ('Status','Visibility','Title')),
 'fences_unchanged': ex.fences(blines) == ex.fences(alines),
 'present_once': atext.count('Read the diagram top to bottom') == 1,
 'placement': bool(idx and qidx and idx[0] < qidx[0] and
                   all(not alines[j].strip() for j in range(idx[0]+1, qidx[0]))),
 'cbc_false': bool(markers and min(markers) < fence_i),
 # corrected body_present: single-paragraph text has no '\n\n' split
 'body_present': added[:40].replace('**','') in atext.replace('<b>','').replace('</b>',''),
 'added_text_matches_planned': added_file == added + '\n',
 'diff_matches_saved': ('\n'.join(diff) + '\n') == open(paths['diff.txt']).read(),
 'before_matches_after_11': blines == plines and bsc.get('page_last_edited_at') == psc.get('page_last_edited_at')
                            and bsc.get('title') == psc.get('title'),
 'no_markup_artifact': not any('\\*\\*' in l or '**' in l for l in added_lines),
}
print('saved-evidence checks:', json.dumps(checks))
print('diff +/-%d/%d' % (len(added_lines), len(removed_lines)), 'added_lines:', added_lines)
if not all(checks.values()):
    print('STOP: saved-evidence check failed; NOT ratifying'); sys.exit(1)

# one fresh read-only live fetch
rc, out, err = ex.call_tool('notion-fetch', {'id': pid})
live_path = os.path.join(pdir, '12-lead-in-ratify-live.json')
open(live_path, 'w').write(out)
live_sha = hashlib.sha256(out.encode()).hexdigest()
if rc != 0:
    print('STOP: live fetch rc', rc, err[:300]); sys.exit(1)
ld, lsc = ex.parse_fetch(out)
llines = ex.normalise(ex.content_of(lsc)); lprops = ex.props_of(lsc)
ltext = '\n'.join(llines)
lidx = [i for i,l in enumerate(llines) if 'Read the diagram top to bottom' in l]
lq = [i for i,l in enumerate(llines) if l.strip() == '<quote>']
live_checks = {
 'live_ok': bool(ld.get('ok')),
 'live_normalised_matches_after': llines == alines,
 'live_title_matches_after': lsc.get('title') == asc.get('title'),
 'live_props_match_after': all(lprops.get(k) == aprops.get(k) for k in ('Status','Visibility','Title')),
 'live_edited_matches_after': lsc.get('page_last_edited_at') == asc.get('page_last_edited_at'),
 'live_lead_in_once': ltext.count('Read the diagram top to bottom') == 1,
 'live_lead_in_before_diagram': bool(lidx and lq and lidx[0] < lq[0] and
                                     all(not llines[j].strip() for j in range(lidx[0]+1, lq[0]))),
 'live_no_markup_artifact': '\\*\\*' not in ltext.split('<quote>')[0].split('Concept')[-1] if 'Concept' in ltext else False,
}
print('live checks:', json.dumps(live_checks), 'live_sha256:', live_sha,
      'live_edited_at:', lsc.get('page_last_edited_at'))
if not all(live_checks.values()):
    dl = list(difflib.unified_diff(alines, llines, lineterm=''))
    print('STOP: live state contradicts after-evidence; NOT ratifying')
    print('\n'.join(dl[:40])); sys.exit(1)

records_path = os.path.join(EX, 'records.json')
records = json.load(open(records_path))
if any(r['n'] == 12 for r in records):
    print('STOP: #12 record already exists'); sys.exit(1)
rec = {
 'n': 12, 'slug': slug, 'page_id': pid, 'kind': kind, 'anchor': anchor,
 'body_chars': ex.body_len(added),
 'reconstructed': True,
 'reconstruction_circumstance': ('RECONSTRUCTED 2026-12-14 by replacement Tier 3 Executor '
   '(session b77e8059-a555-4f84-b844-90c6a38d4851) under Keong authorisation ~17:03 SGT, '
   'solely from saved primary evidence plus one fresh read-only live fetch. Original '
   'execute.py crashed in body_present (IndexError: added.split("\\n\\n")[1] on '
   'single-paragraph planned text) after write, re-fetch and diff were saved, before '
   'appending this record; original write/fetch timestamps and write rc were not saved '
   'and are recorded as null, not invented.'),
 'ratified_at': ex.now(),
 'before_path': os.path.relpath(paths['before.json'], ROOT), 'before_sha256': shas['before.json'],
 'before_fetched_at': None, 'expected_source': 'after #11',
 'title': bsc.get('title'), 'status_prop': bprops.get('Status'),
 'visibility_prop': bprops.get('Visibility'),
 'before_edited_at': bsc.get('page_last_edited_at'),
 'added_path': os.path.relpath(paths['added.md'], ROOT), 'added_sha256': shas['added.md'],
 'write_started_at': None, 'write_finished_at': None,
 'write_result_path': os.path.relpath(paths['write-result.json'], ROOT),
 'write_result_sha256': shas['write-result.json'],
 'write_rc': None, 'write_ok': True, 'write_warnings': None,
 'after_path': os.path.relpath(paths['after.json'], ROOT), 'after_sha256': shas['after.json'],
 'after_fetched_at': None, 'after_edited_at': asc.get('page_last_edited_at'),
 'diff_path': os.path.relpath(paths['diff.txt'], ROOT), 'diff_sha256': shas['diff.txt'],
 'added_lines': len(added_lines), 'removed_lines': len(removed_lines),
 'added_lines_text': added_lines, 'removed_lines_text': removed_lines,
 'checks': checks, 'live_ratification_checks': live_checks,
 'ratify_live_path': os.path.relpath(live_path, ROOT), 'ratify_live_sha256': live_sha,
 'ratify_live_edited_at': lsc.get('page_last_edited_at'),
 'evidence_sha256': shas,
 'drift_check': 'pass', 'status': 'applied-verified',
}
records.append(rec)
json.dump(records, open(records_path, 'w'), ensure_ascii=False, indent=1)
print('RATIFIED #12; records now', len(records),
      'records_sha256', hashlib.sha256(open(records_path,'rb').read()).hexdigest())
print(json.dumps({k: rec[k] for k in ('body_chars','before_edited_at','after_edited_at','ratified_at')}, indent=1))
