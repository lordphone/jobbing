#!/usr/bin/env python3
"""Compare the snapshot taken before a run with its results and write timeline/CHANGES.md.

  changes.py snapshot   # before the run: copy status.csv, postings.csv, COMPANY_LIST.md and research/ into timeline/data/prev/
  changes.py [--run "Top-tier search (tiers 1–3)"]   # after the run: write timeline/CHANGES.md (--run names the run)
"""
import csv, glob, json, os, re, shutil, sys, datetime as dt

REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', '..'))
sys.path.insert(0, os.path.join(REPO, '.agents', 'skills', 'new-grad-timeline', 'scripts'))
from common import norm_title as title_key

T = os.path.join(REPO, 'timeline')
PREV = os.path.join(T, 'data', 'prev')

RUN = sys.argv[sys.argv.index('--run') + 1] if '--run' in sys.argv else 'Full search'
if sys.argv[1:] == ['snapshot']:
    os.makedirs(PREV, exist_ok=True)
    shutil.copy(f'{T}/status.csv', f'{PREV}/status.csv')
    if os.path.exists(f'{T}/postings.csv'):
        shutil.copy(f'{T}/postings.csv', f'{PREV}/postings.csv')
    shutil.copy(f'{T}/COMPANY_LIST.md', f'{PREV}/COMPANY_LIST.md')
    # the research files as they were, for validate.py and verify_dropped.py to compare against
    shutil.rmtree(f'{PREV}/research', ignore_errors=True)
    shutil.copytree(f'{T}/research', f'{PREV}/research')
    print('snapshot saved to timeline/data/prev/')
    sys.exit()


def rows(p):
    return {r['Company']: r for r in csv.DictReader(open(p))} if os.path.exists(p) else {}


def names(p):
    return {l[2:].strip() for l in open(p) if l.startswith('- ')} if os.path.exists(p) else set()


old, new = rows(f'{PREV}/status.csv'), rows(f'{T}/status.csv')
added, removed = sorted(names(f'{T}/COMPANY_LIST.md') - names(f'{PREV}/COMPANY_LIST.md')), \
    sorted(names(f'{PREV}/COMPANY_LIST.md') - names(f'{T}/COMPANY_LIST.md'))


def line(c, r, was=None):
    s = f"- **{c}** (tier {r['Tier']})"
    if was:
        s += f": {was} → {r['Status']}"
    if r.get('Role'):
        s += f" · {r['Role'][:80]}"
    if r.get('Link'):
        s += f" · {r['Link']}"
    return s


newly_open, closed, other = [], [], []
for c, r in sorted(new.items(), key=lambda x: (int(x[1]['Tier']), x[0])):
    o = old.get(c)
    if not o or o['Status'] == r['Status']:
        continue
    if r['Status'] == 'open':
        newly_open.append(line(c, r, o['Status']))
    elif o['Status'] == 'open':
        closed.append(line(c, r, o['Status']))
    else:
        other.append(line(c, r, o['Status']))

# Postings: compare the open postings before and after, matched by link (a company can have several)
key = lambda r: r['Link'] or f"{r['Company']}|{r['Role']}"
had_postings = os.path.exists(f'{PREV}/postings.csv')
read = lambda p: {key(r): r for r in csv.DictReader(open(p))} if os.path.exists(p) else {}
old_p, new_p = read(f'{PREV}/postings.csv'), read(f'{T}/postings.csv')
by_company = lambda r: (int(r['Tier']), r['Company'], r['Role'])
gone = {k: r for k, r in old_p.items() if k not in new_p}
fresh = {k: r for k, r in new_p.items() if k not in old_p}


def date_of(s):
    m = re.search(r'\d{4}-\d{2}-\d{2}', s or '')
    return m.group(0) if m else ''


def similar(a, b):
    a, b = set(title_key(a).split()), set(title_key(b).split())
    return len(a & b) / max(1, len(a | b)) >= 0.6


# Same job, new link: a gone posting and a fresh one at the same company. Same title → a repost. A similar title →
# a possible repost; the script can't tell, so it lists both links for him to judge.
reposts, maybe = [], []
for exact in (True, False):
    for ko, o in list(gone.items()):
        cands = [(kn, n) for kn, n in fresh.items() if n['Company'] == o['Company'] and
                 (title_key(n['Role']) == title_key(o['Role']) if exact else similar(n['Role'], o['Role']))]
        if not cands:
            continue
        kn, n = next(((kn, n) for kn, n in cands if n['Location'] == o['Location']), cands[0])
        (reposts if exact else maybe).append((o, n))
        del gone[ko], fresh[kn]

changed = []
for k, n in new_p.items():
    o = old_p.get(k)
    if not o:
        continue
    diffs = []
    if o['Deadline'] != n['Deadline']:
        od, nd = date_of(o['Deadline']), date_of(n['Deadline'])
        diffs.append(f"deadline {o['Deadline'] or 'none'} → {n['Deadline'] or 'none'}"
                     + (' **(earlier)**' if od and nd and nd < od else ''))
    for f in ('Role', 'Location', 'Posted'):
        if f in o and o[f] != n.get(f, ''):  # a snapshot from before the Posted column has none to compare
            diffs.append(f"{f.lower()} {o[f] or 'none'} → {n.get(f) or 'none'}")
    if diffs:
        changed.append((n, '; '.join(diffs)))


# why each removed posting left: the `dropped` reason its company's research file gives (research skill step 8)
reason = {}
for f in glob.glob(f'{T}/research/*.json'):
    try:
        for e in json.load(open(f)).get('dropped') or []:
            if isinstance(e, dict) and e.get('url'):
                reason[e['url']] = str(e.get('reason') or '')
    except ValueError:
        pass
for ko, o in list(gone.items()):  # the research file says so itself: "reposted: <new URL>"
    why = reason.get(o['Link'], '')
    if why.lower().startswith('reposted'):
        kn = next((kn for kn, n in new_p.items() if n['Link'] and n['Link'] in why and n['Company'] == o['Company']), None)
        if kn:
            reposts.append((o, new_p[kn]))
            del gone[ko]
            fresh.pop(kn, None)
            maybe[:] = [(a, b) for a, b in maybe if b is not new_p[kn]]
for o, n in list(maybe):  # a "possible repost" the research file confirms
    why = reason.get(o['Link'], '')
    if why.lower().startswith('reposted') and n['Link'] and n['Link'] in why:
        maybe.remove((o, n))
        reposts.append((o, n))
gone_closed = {k: r for k, r in gone.items() if reason.get(r['Link'], '').lower().startswith('gone')}
gone_ruled = {k: r for k, r in gone.items() if k not in gone_closed and r['Link'] in reason}
gone_none = {k: r for k, r in gone.items() if k not in gone_closed and k not in gone_ruled}
since = lambda p: os.path.exists(p) and os.path.getmtime(p) >= os.path.getmtime(f'{PREV}/status.csv')
carried = json.load(open(f'{T}/data/carried.json')).get('companies', {}) if since(f'{T}/data/carried.json') else {}
restored = json.load(open(f'{T}/data/restored.json')) if since(f'{T}/data/restored.json') else {}
val = json.load(open(f'{T}/data/validation.json')) if since(f'{T}/data/validation.json') else {}


def dates(r):
    """Posted (the date the posting showed, if any) and Discovered (the first run that saw the link)."""
    posted = r.get('Posted') or ''
    return f" · posted {posted or 'not shown'} · discovered {r['Discovered']}" if r.get('Discovered') else ''


def post(r, extra=''):
    s = f"- **{r['Company']}** (tier {r['Tier']}) · {r['Role'][:80]}" + (f" · {r['Location'][:80]}" if r['Location'] else '')
    return s + dates(r) + (f" · {r['Link']}" if r['Link'] else '') + extra


def tracker(r, label='in TRACKER.md'):
    return f" · **{label}: {r['Applied']}**" if r['Applied'] else ''


# A posting can be new to this list without being new: posted since the last run, posted earlier and only found now
# (a miss, worth knowing about), or seen by an earlier run and back again.
last_run = max((date_of(r.get('Discovered')) for r in old_p.values()), default='')
today = max((date_of(r.get('Discovered')) for r in new_p.values()), default='')
kind = lambda r: 'back' if date_of(r.get('Discovered')) < today else 'late' if r.get('Posted') and date_of(r['Posted']) < last_run else 'posted'
fresh_kind = {k: [r for r in fresh.values() if kind(r) == k] for k in ('posted', 'late', 'back')}
if had_postings:
    posting_sections = [
        ('New postings: posted since the last run, or no date shown', [post(r, tracker(r)) for r in sorted(fresh_kind['posted'], key=by_company)]),
        ('Found late: posted before the last run, first counted now', [post(r, tracker(r)) for r in sorted(fresh_kind['late'], key=by_company)]),
        ('Back again: seen by an earlier run, dropped, and live now', [post(r, tracker(r)) for r in sorted(fresh_kind['back'], key=by_company)]),
        ('Removed postings: gone from the board', [post(r, f" · {reason[r['Link']][:100]}" + tracker(r))
                                                   for r in sorted(gone_closed.values(), key=by_company)]),
        ('Removed postings: still live, no longer counted', [post(r, f" · {reason[r['Link']][:120]}" + tracker(r))
                                                             for r in sorted(gone_ruled.values(), key=by_company)]),
        ('Removed postings: no reason recorded', [post(r, tracker(r)) for r in sorted(gone_none.values(), key=by_company)]),
        ('Put back: dropped as gone but still live (verify_dropped.py)',
         [f'- **{c}** · {u}' for c, us in sorted(restored.items()) for u in us]),
        ('Changed postings', [post(n, f" · {d}") for n, d in sorted(changed, key=lambda x: by_company(x[0]))]),
        ('Reposted under a new link', [post(n, f" · was {o['Link']}" + tracker(o))
                                       for o, n in sorted(reposts, key=lambda x: by_company(x[1]))]),
        ('Possible reposts: check', [post(n, f" · maybe the same job as \"{o['Role'][:60]}\" · was {o['Link']}"
                                             + tracker(o, 'old one in TRACKER.md'))
                                     for o, n in sorted(maybe, key=lambda x: by_company(x[1]))]),
    ]
    posting_counts = (f"{len(fresh)} new ({len(fresh_kind['posted'])} newly posted, {len(fresh_kind['late'])} found late, {len(fresh_kind['back'])} back), "
                      f'{len(gone)} removed ({len(gone_closed)} gone, {len(gone_ruled)} still live '
                      f'but no longer counted, {len(gone_none)} no reason), {len(changed)} changed, {len(reposts)} '
                      f'reposted, {len(maybe)} possible reposts, {sum(map(len, restored.values()))} put back')
else:
    posting_sections = [('Postings: no snapshot', ['No postings snapshot from the last run; compared from the next run on.'])]
    posting_counts = 'no postings snapshot'

out = [f'# Changes — {dt.date.today()} ({RUN})', '',
       f"Compared with the snapshot taken before this run. Open now: {sum(r['Status'] == 'open' for r in new.values())} "
       f"companies, {len(new_p)} postings.", '']
if carried:
    out += [f'{len(carried)} companies were carried forward without an agent: their whole job board is the same as '
            'when it was last read (timeline/data/carried.json).', '']
cov = json.load(open(f'{T}/data/coverage.json')) if since(f'{T}/data/coverage.json') else {}
if cov:
    src = {}
    for r in csv.DictReader(open(f'{T}/sources.csv')):
        src.setdefault(r['jobs.py spec'], []).append(r['Company'])
    part = {s: c for s, c in cov.items() if s in src and not c.get('full')}
    out += [f"Boards read by script: {sum(1 for s, c in cov.items() if s in src and c.get('full'))} in full, {len(part)} in part or not at all.", '']
    if part:
        out += ['## Boards not read in full', ''] + [f"- **{', '.join(src[s])[:80]}** · `{s}` · {c.get('note', '')[:120]}" for s, c in sorted(part.items(), key=lambda x: src[x[0]])] + ['']
for title, items in [('Newly open', newly_open), ('No longer open', closed), ('Other status changes', other)] + \
        posting_sections + [('Added to the company list', [f'- {n}' for n in added]),
                            ('Removed from the company list', [f'- {n}' for n in removed])]:
    out += [f'## {title}' + ('' if title.endswith('no snapshot') else f' ({len(items)})'), ''] + (items or ['None.']) + ['']
if val:  # validate.py's last check: errors left after the rerun, and format warnings
    out += [f"## Research files with errors after the rerun ({len(val.get('errors', {}))})", '']
    errs = sorted(val.get('errors', {}).items())
    out += [f"- **{c}**: {'; '.join(e)[:200]}" for c, e in errs[:60]] or ['None.']
    out += [f'- … and {len(errs) - 60} more in timeline/data/validation.json'] if len(errs) > 60 else []
    out += ['', f"## Format warnings ({len(val.get('warnings', {}))} companies)", '']
    out += [f"- **{c}**: {'; '.join(w)[:200]}" for c, w in sorted(val.get('warnings', {}).items())] or ['None.']
    out += ['']
notes = f'{T}/data/list_notes.md'  # one line per company-list edit, written by the list review step
if os.path.exists(notes) and os.path.getmtime(notes) >= os.path.getmtime(f'{PREV}/status.csv'):
    out += ['## Company list edits', '', open(notes).read().strip() or 'None.', '']
open(f'{T}/CHANGES.md', 'w').write('\n'.join(out))
print(f'timeline/CHANGES.md: {len(newly_open)} newly open, {len(closed)} no longer open, {len(other)} other | '
      f'postings: {posting_counts} | {len(added)} added, {len(removed)} removed')
