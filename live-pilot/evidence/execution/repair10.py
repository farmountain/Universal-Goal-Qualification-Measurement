#!/usr/bin/env python3
"""UGQM repair of intervention 10 artifact label lines (05-overview).
Authorised 2026-12-14 ~17:00 SGT. Two targeted update_content writes,
one line per write, fresh fetch before/after each, stop on contradiction."""
import difflib, hashlib, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from execute import call_tool, parse_fetch, content_of, normalise, props_of, fences, sha_bytes, now, ROOT, EX

PID = '40dce9e8954181f2bbdce5e78459f961'
PDIR = os.path.join(EX, '05-overview')
LABELS = ['就绪检查：', '完成检查：']

def fail(msg):
    print('STOP:', msg); sys.exit(1)

def fetch(tag):
    rc, out, err = call_tool('notion-fetch', {'id': PID})
    path = os.path.join(PDIR, f'{tag}.json')
    open(path, 'w').write(out)
    if rc != 0:
        fail(f'{tag} fetch rc={rc} err={err[:300]} out={out[:300]}')
    d, sc = parse_fetch(out)
    if not d.get('ok'):
        fail(f'{tag} fetch not ok: {out[:500]}')
    return out, sc, path

def state(sc):
    return {'lines': normalise(content_of(sc)), 'title': sc.get('title'),
            'props': props_of(sc), 'edited': sc.get('page_last_edited_at')}

def check_same(cur, exp, ctx):
    if cur['title'] != exp['title']:
        fail(f"{ctx} title contradiction: {cur['title']!r} vs {exp['title']!r}")
    for k in ('Status', 'Visibility', 'Title'):
        if cur['props'].get(k) != exp['props'].get(k):
            fail(f"{ctx} property {k} contradiction: {cur['props'].get(k)!r} vs {exp['props'].get(k)!r}")
    if cur['edited'] != exp['edited']:
        fail(f"{ctx} page_last_edited_at contradiction: {cur['edited']} vs {exp['edited']}")
    if cur['lines'] != exp['lines']:
        dl = list(difflib.unified_diff(exp['lines'], cur['lines'], lineterm=''))
        fail(f"{ctx} normalised content contradiction:\n" + '\n'.join(dl[:40]))

def main():
    # Expected state: intervention 10 after-capture
    exp_raw = open(os.path.join(PDIR, '10-verify-after.json')).read()
    _, exp_sc = parse_fetch(exp_raw)
    expected = state(exp_sc)
    records = []
    rec_path = os.path.join(EX, 'repair10-records.json')
    for i, label in enumerate(LABELS, 1):
        tag = f'10-repair{i}'
        out, sc, before_path = fetch(f'{tag}-before')
        cur = state(sc)
        check_same(cur, expected, f'{tag} before')
        artifact_prefix = '\\*\\*' + label + '\\*\\*'
        matches = [ln for ln in cur['lines'] if ln.startswith(artifact_prefix)]
        if len(matches) != 1:
            fail(f'{tag}: expected exactly 1 artifact line for {label!r}, found {len(matches)}')
        old_line = matches[0]
        new_line = label + old_line[len(artifact_prefix):]
        rec = {'repair': i, 'slug': '05-overview', 'page_id': PID, 'label': label,
               'old_line': old_line, 'new_line': new_line,
               'before_path': os.path.relpath(before_path, ROOT),
               'before_sha256': sha_bytes(out.encode()), 'before_fetched_at': now(),
               'title': cur['title'], 'status_prop': cur['props'].get('Status'),
               'visibility_prop': cur['props'].get('Visibility'),
               'before_edited_at': cur['edited']}
        repl_path = os.path.join(PDIR, f'{tag}-replacement.md')
        open(repl_path, 'w').write(new_line + '\n')
        rec['replacement_path'] = os.path.relpath(repl_path, ROOT)
        rec['replacement_sha256'] = sha_bytes((new_line + '\n').encode())
        rec['write_started_at'] = now()
        rc, wout, werr = call_tool('notion-update-page', {
            'page_id': PID, 'command': 'update_content',
            'content_updates': [{'old_str': old_line, 'new_str': new_line}],
            'allow_async': False})
        rec['write_finished_at'] = now()
        wpath = os.path.join(PDIR, f'{tag}-write-result.json')
        open(wpath, 'w').write(wout if wout else json.dumps({'rc': rc, 'stderr': werr}))
        rec['write_result_path'] = os.path.relpath(wpath, ROOT)
        rec['write_result_sha256'] = sha_bytes(open(wpath, 'rb').read())
        rec['write_rc'] = rc
        try:
            wd = json.loads(wout) if wout else {}
        except Exception:
            wd = {}
        rec['write_ok'] = wd.get('ok')
        rec['write_warnings'] = wd.get('warnings') or (wd.get('result') or {}).get('warnings')
        # re-fetch after regardless (uncertain-write protocol)
        out2, sc2, after_path = fetch(f'{tag}-after')
        after = state(sc2)
        rec['after_path'] = os.path.relpath(after_path, ROOT)
        rec['after_sha256'] = sha_bytes(out2.encode())
        rec['after_fetched_at'] = now()
        rec['after_edited_at'] = after['edited']
        diff = list(difflib.unified_diff(cur['lines'], after['lines'],
                                         fromfile='before-normalised',
                                         tofile='after-normalised', lineterm=''))
        dpath = os.path.join(PDIR, f'{tag}-diff.txt')
        open(dpath, 'w').write('\n'.join(diff) + '\n')
        rec['diff_path'] = os.path.relpath(dpath, ROOT)
        rec['diff_sha256'] = sha_bytes(open(dpath, 'rb').read())
        added = [l[1:] for l in diff if l.startswith('+') and not l.startswith('+++')]
        removed = [l[1:] for l in diff if l.startswith('-') and not l.startswith('---')]
        rec['added_lines'] = len(added); rec['removed_lines'] = len(removed)
        rec['added_lines_text'] = added; rec['removed_lines_text'] = removed
        checks = {
            'write_ok': bool(wd.get('ok')),
            'no_warnings': not rec['write_warnings'],
            'diff_exactly_one_line': added == [new_line] and removed == [old_line],
            'title_unchanged': after['title'] == cur['title'],
            'props_unchanged': all(after['props'].get(k) == cur['props'].get(k)
                                   for k in ('Status', 'Visibility', 'Title')),
            'fences_unchanged': fences(cur['lines']) == fences(after['lines']),
            'plain_label_once': sum(1 for ln in after['lines'] if ln == new_line) == 1,
            'artifact_label_gone': not any(ln.startswith(artifact_prefix) for ln in after['lines']),
        }
        rec['checks'] = checks
        rec['status'] = 'repair-verified' if all(checks.values()) else 'STOP-check-failed'
        records.append(rec)
        json.dump(records, open(rec_path, 'w'), ensure_ascii=False, indent=1)
        print(f"repair{i} {label}: write_ok={checks['write_ok']} warnings={rec['write_warnings']} "
              f"+{len(added)}/-{len(removed)} checks={checks}")
        print('  -', old_line)
        print('  +', new_line)
        if not all(checks.values()):
            fail(f'{tag} check failed; see {dpath}')
        expected = after
    # final: no literal-asterisk artifact remains on the page
    remaining = [ln for ln in expected['lines'] if '\\*\\*' in ln]
    if remaining:
        fail(f'literal-asterisk lines remain after repair: {remaining}')
    print('repair complete: both labels plain, no \\*\\* artifact remains')

if __name__ == '__main__':
    main()
