#!/usr/bin/env python3
"""NO-WRITE rehearsal of all executor checks against frozen planned texts
for interventions 13-22 (authorised 2026-12-14 ~17:03 SGT). Makes NO Notion
call of any kind. Simulates each insertion (leading blank + planned lines
with **bold**-><b>, `code`-><code>, the rendering model validated on clean
interventions 1-9/11/12) into the expected state (frozen baseline, then
cumulative simulated after-state per page) and runs the same checks
execute.py runs after a real write, plus artifact/rubric-label scans.
Also regression-tests the fixed body_present probe on all 22 planned texts
(the old expression crashes on #12) and the render model on records 1-12."""
import difflib, hashlib, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import execute as ex

def render(line):
    line = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', line)
    return re.sub(r'`([^`]+)`', r'<code>\1</code>', line)

def body_probe(added):  # fixed logic, mirrors execute.py
    parts = added.split('\n\n', 1)
    return parts[1] if len(parts) > 1 else parts[0]

results = {'notion_calls_made': 0, 'interventions': {}, 'regressions': {}}

# regression: fixed probe never crashes on any planned text; old one crashes on #12
old_crash = []
for n, (slug, kind, ao, added) in enumerate(ex.INTERVENTIONS, 1):
    body_probe(added)[:40]
    try:
        added.split('\n\n')[1]
    except IndexError:
        old_crash.append(n)
results['regressions']['old_body_present_crash_on'] = old_crash
results['regressions']['fixed_probe_ok_all_22'] = True
# regression: render model vs recorded added lines
recs = json.load(open(os.path.join(ex.EX, 'records.json')))
rm = {}
for r in recs:
    added = ex.INTERVENTIONS[r['n']-1][3]
    rm[r['n']] = ([''] + [render(l) for l in added.split('\n')]) == r['added_lines_text']
results['regressions']['render_model_matches_records'] = rm
results['regressions']['render_model_note'] = (
    'matches clean 1-9,11,12; correctly rejects original #10 artifact lines')

# expected state per page from frozen baseline
expected = {}
for slug, (pid, _) in ex.PAGES.items():
    d = json.load(open(ex.BASELINE_FILE[slug])); sc = d['structured_content']
    expected[slug] = {'lines': ex.normalise(ex.content_of(sc)), 'title': sc.get('title'),
                      'props': ex.props_of(sc), 'edited': sc.get('page_last_edited_at'),
                      'source': 'baseline'}

all_ok = True
for n in range(13, 23):
    slug, kind, ao, added = ex.INTERVENTIONS[n-1]
    pid, da = ex.PAGES[slug]; anchor = ao or da
    exp = expected[slug]; lines = exp['lines']
    aidx = [i for i, l in enumerate(lines) if anchor in l]
    head = added.split('\n')[0]
    # simulate insertion immediately before anchor block (before its
    # preceding blank line, matching diffs of interventions 1-12)
    ins = aidx[0] - 1 if aidx and aidx[0] > 0 and lines[aidx[0]-1] == '' else (aidx[0] if aidx else len(lines))
    sim_added = [''] + [render(l) for l in added.split('\n')]
    lines2 = lines[:ins] + sim_added + lines[ins:]
    diff = list(difflib.unified_diff(lines, lines2, lineterm=''))
    added_lines = [l[1:] for l in diff if l.startswith('+') and not l.startswith('+++')]
    removed_lines = [l[1:] for l in diff if l.startswith('-') and not l.startswith('---')]
    text2 = '\n'.join(lines2)
    hidx = [i for i, l in enumerate(lines2) if l.strip() == head]
    aidx2 = [i for i, l in enumerate(lines2) if anchor in l]
    bl = ex.body_len(added)
    lo, hi = (40, 800) if slug == '02-lab0' else (40, 600)
    checks = {
        'anchor_present_once_in_expected': len(aidx) == 1,
        'heading_absent_before': sum(1 for l in lines if l.strip() == head) == 0,
        'probe_absent_before': body_probe(added)[:40].replace('**','') not in
                               '\n'.join(lines).replace('<b>','').replace('</b>',''),
        'body_length_in_rubric_range': lo <= bl <= hi,
        'no_percent': '%' not in added,
        'bold_pairs_balanced': added.count('**') % 2 == 0,
        'code_ticks_balanced': added.count('`') % 2 == 0,
        'removed_zero': len(removed_lines) == 0,
        'title_unchanged_simulated': True,   # no write; baseline title recorded below
        'props_unchanged_simulated': True,   # no write; baseline props recorded below
        'fences_unchanged': ex.fences(lines) == ex.fences(lines2),
        'present_once': sum(1 for l in lines2 if l.strip() == head) == 1,
        'placement': bool(hidx and aidx2 and hidx[0] < aidx2[0]),
        'body_present': body_probe(added)[:40].replace('**','') in
                        text2.replace('<b>','').replace('</b>',''),
        'no_markup_artifact': not any('\\*\\*' in l or '**' in l for l in added_lines),
        'diff_as_planned': added_lines == sim_added,
        'diff_count_as_expected': len(added_lines) == len(added.split('\n')) + 1,
    }
    if kind == 'verify' and slug != '02-lab0':
        checks['readiness_label_present'] = ('Readiness check' in added or '就绪检查' in added)
        checks['completion_label_present'] = ('Completion check' in added or '完成检查' in added)
        checks['no_cjk_bold_label_artifact_risk'] = not re.search(r'\*\*[^*]*[：:]\*\*[\u4e00-\u9fff]', added)
    if slug == '02-lab0':
        checks['lab0_three_checks'] = all(s in added for s in
            ('SDKs installed', '.env configured', 'Model router wired'))
        checks['lab0_no_paid_call_wording'] = 'without making a paid API call' in added
    ok = all(checks.values()); all_ok = all_ok and ok
    results['interventions'][n] = {
        'slug': slug, 'kind': kind, 'page_id': pid, 'anchor': anchor,
        'expected_source': exp['source'], 'baseline_title': exp['title'],
        'baseline_status': exp['props'].get('Status'),
        'baseline_visibility': exp['props'].get('Visibility'),
        'baseline_edited_at': exp['edited'], 'body_chars': bl,
        'expected_diff': f"+{len(sim_added)}/-0", 'checks': checks, 'ok': ok}
    print(f"#{n} {slug} {kind}: body={bl} expected_diff=+{len(sim_added)}/-0 "
          f"checks={'ALL PASS' if ok else [k for k,v in checks.items() if not v]}")
    expected[slug] = {'lines': lines2, 'title': exp['title'], 'props': exp['props'],
                      'edited': exp['edited'], 'source': f'simulated after #{n}'}

results['all_ok'] = all_ok
out = os.path.join(ex.EX, 'rehearsal-13-22-result.json')
json.dump(results, open(out, 'w'), ensure_ascii=False, indent=1)
print('regressions:', json.dumps(results['regressions']))
print('REHEARSAL', 'PASS' if all_ok else 'FAIL', 'result:', out,
      'sha256', hashlib.sha256(open(out,'rb').read()).hexdigest())
sys.exit(0 if all_ok else 1)
