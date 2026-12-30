#!/usr/bin/env python3
"""Queue for applying to many postings at once. State lives in applications/queue.json; the human view is
applications/QUEUE.md (rewritten on every command). Run from the repo root.

  queue.py targets [--exclude "Apple,Microsoft"] [--drafts-since YYYY-MM-DD] [-- recent.py args]
        build the queue from recent.py's table: drop excluded companies, classify each posting's application
        system, and number them (deadline first, then tier). Every posting starts as `check`: this script never
        decides that he already applied, an agent does (SKILL.md, step 1). --drafts-since also queues every TRACKER.md draft dated that day or later, so a
        resumed run keeps postings that have aged out of recent.py's window
  queue.py draft ID SLUG  the posting has a draft in TRACKER.md: resume that folder instead of building a new one
  queue.py built ID SLUG  the entry's resume is in applications/SLUG: add its tracker_row.md to TRACKER.md
  queue.py next [N]       print the next N entries ready for a form agent (built, guest form), default 5
  queue.py set ID STATE [NOTE]   STATE: check new building built signin running blocked submitted skipped
  queue.py sync           copy `applied` from each folder's tracker_row.md into TRACKER.md and the queue, and
                          print the tabs of newly submitted entries so they get closed
  queue.py tab ID TABID [TITLE]   record the Chrome tab an entry's form is in ('-' clears it)
  queue.py tabs           list every tab the run still owns
  queue.py render         rewrite applications/QUEUE.md
"""
import json, os, re, subprocess, sys

REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', '..'))
Q = os.path.join(REPO, 'applications', 'queue.json')
MD = os.path.join(REPO, 'applications', 'QUEUE.md')
TRACKER = os.path.join(REPO, 'applications', 'TRACKER.md')
RECENT = os.path.join(REPO, '.agents', 'skills', 'full-search', 'scripts', 'recent.py')
STATES = ['check', 'new', 'building', 'built', 'signin', 'running', 'blocked', 'submitted', 'skipped']

# Application systems. Guest forms an agent can finish alone; sign-in systems need his account first.
ATS = [('greenhouse', r'greenhouse|gh_jid|careerpuck'), ('ashby', r'ashbyhq'), ('lever', r'lever\.co'),
       ('smartrecruiters', r'smartrecruiters'), ('rippling', r'rippling'), ('dover', r'dover\.com'),
       ('workday', r'myworkdayjobs'), ('icims', r'icims|careers\.amd\.com|careers\.planview\.com'),
       ('oracle', r'oraclecloud'), ('successfactors', r'sapsf\.com|successfactors'), ('avature', r'avature|jobs\.intuit\.com|careers\.synopsys\.com'),
       ('other', r'.')]
SIGNIN = {'workday', 'icims', 'oracle', 'avature', 'successfactors'}


def ats(url):
    return next(k for k, p in ATS if re.search(p, url, re.I))


def load():
    return json.load(open(Q)) if os.path.exists(Q) else []


def save(q):
    json.dump(q, open(Q, 'w'), indent=1, ensure_ascii=False)
    render(q)


def cells(line):
    """The cells of one markdown table row."""
    return [x.strip() for x in line.strip().strip('|').split('|')]


def ready_state(system):
    """Where an entry waits once its resume is built."""
    return 'signin' if system in SIGNIN else 'built'


def entry(q, i):
    return next(r for r in q if str(r['id']) == str(i) or r['slug'] == i)


def tracker_rows():
    rows = {}
    for l in open(TRACKER).read().split('\n'):
        if l.startswith('| 20'):
            c = cells(l)
            rows[c[6]] = c
    return rows


def cmd_targets(args):
    excl, rest = [], []
    if '--' in args:
        rest = args[args.index('--') + 1:]
        args = args[:args.index('--')]
    if '--exclude' in args:
        excl = [x.strip().lower() for x in args[args.index('--exclude') + 1].split(',') if x.strip()]
    out = subprocess.run([sys.executable, RECENT] + rest, capture_output=True, text=True, check=True).stdout
    q = []
    for l in out.split('\n'):
        if not l.startswith('| ') or l.startswith('| Posted'):
            continue
        c = cells(l)
        m = re.match(r'\[(.*)\]\((.*)\)', c[3])
        if not m:
            continue
        role, url = m.groups()
        company = c[2]
        if any(e in company.lower() for e in excl):
            continue
        r = {'company': company, 'role': role, 'url': url, 'tier': int(c[4]), 'location': c[5],
             'deadline': c[6] if c[6] != '—' else '', 'ats': ats(url), 'state': 'check', 'slug': '', 'note': ''}
        q.append(r)
    if '--drafts-since' in args:
        since = args[args.index('--drafts-since') + 1]
        for t in tracker_rows().values():
            if t[4] == 'draft' and t[0] >= since and not any(e in t[1].lower() for e in excl):
                a = ats(t[3])
                q.append({'company': t[1], 'role': t[2], 'url': t[3], 'tier': 9, 'location': '', 'deadline': '',
                          'ats': a, 'state': ready_state(a), 'slug': t[6], 'note': ''})
    q.sort(key=lambda r: (r['deadline'] or '9999', r['tier']))
    for i, r in enumerate(q, 1):
        r['id'] = i
    save(q)
    print(f'{len(q)} postings queued -> {os.path.relpath(Q, REPO)}. '
          f'{sum(r["state"] == "check" for r in q)} to check against TRACKER.md before anything is built')
    for r in q:
        print(r['id'], r['deadline'] or '-', r['tier'], r['ats'], r['company'], '|', r['role'])


def cmd_draft(i, slug):
    q, row = load(), tracker_rows().get(slug)
    assert row and row[4] == 'draft', f'{slug} is not a draft in TRACKER.md'
    r = entry(q, i)
    r['slug'], r['state'], r['note'] = slug, ready_state(r['ats']), ''
    save([x for x in q if x is r or x['slug'] != slug])  # --drafts-since may have queued the same draft


def cmd_built(i, slug):
    q, folder = load(), os.path.join(REPO, 'applications', slug)
    r = entry(q, i)
    assert r['state'] in ('new', 'building'), f'entry {i} is {r["state"]}'
    assert not any(x['slug'] == slug for x in q), f'{slug} already belongs to another entry'
    row = next(l for l in open(os.path.join(folder, 'tracker_row.md')).read().splitlines() if l.startswith('| 20'))
    assert cells(row)[6] == slug, f'tracker_row.md names the folder {cells(row)[6]}'
    m = re.search(r'https?://\S+', open(os.path.join(folder, 'jd.md')).read(800))
    r['slug'], r['ats'] = slug, ats(f'{m[0] if m else ""} {r["url"]}')
    r['state'] = ready_state(r['ats'])
    if slug not in tracker_rows():
        lines = open(TRACKER).read().split('\n')
        lines.insert(next(k for k, l in enumerate(lines) if l.startswith('|------')) + 1, row)
        open(TRACKER, 'w').write('\n'.join(lines))
    save(q)
    print(f'{r["id"]} {r["company"]} | {r["role"]} -> {slug} ({r["state"]})')


def cmd_next(n=5):
    q = load()
    ready = [r for r in q if r['state'] == 'built']
    for r in ready[:n]:
        print(r['id'], r['slug'], r['ats'], r['url'])


def cmd_set(i, state, note=''):
    assert state in STATES, state
    q = load()
    r = entry(q, i)
    r['state'] = state
    r['note'] = note
    save(q)


def cmd_tab(i, tab, title=''):
    """Record which Chrome tab an entry's form is in ('-' clears it once the tab is closed)."""
    q = load()
    r = entry(q, i)
    r['tab'] = '' if tab == '-' else tab
    r['tab_title'] = '' if tab == '-' else title
    save(q)


def cmd_tabs():
    """Every open tab the run owns, so nothing is lost and finished tabs get closed."""
    for r in load():
        if r.get('tab'):
            print(r['tab'], r['state'], r['company'], '|', r.get('tab_title') or r['role'])


def cmd_sync():
    q = load()
    lines = open(TRACKER).read().split('\n')
    idx = {}
    for k, l in enumerate(lines):
        if l.startswith('| 20'):
            idx[cells(l)[6]] = k
    n = 0
    for r in q:
        f = os.path.join(REPO, 'applications', r['slug'], 'tracker_row.md') if r['slug'] else ''
        if not f or not os.path.exists(f):
            continue
        row = next((l for l in open(f).read().splitlines() if l.startswith('| 20')), '')
        c = cells(row)
        if len(c) > 4 and c[4] == 'applied':
            if r['slug'] in idx:
                k = idx[r['slug']]
                t = cells(lines[k])
                if t[4] != 'applied':
                    t[0], t[4] = c[0], 'applied'
                    lines[k] = '| ' + ' | '.join(t) + ' |'
                    n += 1
            if r['state'] != 'submitted':
                r['state'], r['note'] = 'submitted', ''
                if r.get('tab'):
                    print(f"close tab {r['tab']} ({r['company']}, submitted)")
    open(TRACKER, 'w').write('\n'.join(lines))
    save(q)
    print(f'{n} tracker rows set to applied')


def render(q):
    by = {s: [r for r in q if r['state'] == s] for s in STATES}
    line = lambda r: (f"- **{r['company']}** — {r['role']}"
                      + (f" (closes {r['deadline']})" if r['deadline'] else '')
                      + (f": {r['note']}" if r['note'] else '')
                      + (f" · Chrome tab \"{r.get('tab_title') or r['role']}\"" if r.get('tab') else ''))
    out = ['# Application queue', '',
           'Rewritten by `.agents/skills/apply-batch/scripts/queue.py`. Edit queue.json through the script, not by hand.', '',
           f"Submitted {len(by['submitted'])} · Running {len(by['running'])} · Needs you "
           f"{len(by['blocked']) + len(by['signin'])} · Ready {len(by['built'])} · "
           f"To check {len(by['check'])} · To build {len(by['new']) + len(by['building'])} · Skipped {len(by['skipped'])}", '']
    for title, states in [('Needs you', ['blocked']), ('Sign in first', ['signin']), ('Running', ['running']),
                          ('Ready to apply', ['built']), ('Not checked against past applications yet', ['check']), ('Resume not built yet', ['new', 'building']),
                          ('Submitted', ['submitted']), ('Skipped', ['skipped'])]:
        rows = [r for s in states for r in by[s]]
        if not rows:
            continue
        out += [f'## {title} ({len(rows)})', '']
        if title == 'Sign in first':
            out += ['Open the posting in Chrome, sign in or create the account, leave the tab open, and tell Claude.', '']
        out += [line(r) + (f" · {r['ats']} · [posting]({r['url']})" if title in ('Sign in first', 'Needs you') else '')
                for r in rows] + ['']
    open(MD, 'w').write('\n'.join(out))


if __name__ == '__main__':
    a = sys.argv[1:]
    cmd = a[0] if a else 'render'
    if cmd == 'targets':
        cmd_targets(a[1:])
    elif cmd == 'built':
        cmd_built(a[1], a[2])
    elif cmd == 'draft':
        cmd_draft(a[1], a[2])
    elif cmd == 'next':
        cmd_next(int(a[1]) if len(a) > 1 else 5)
    elif cmd == 'set':
        cmd_set(a[1], a[2], ' '.join(a[3:]))
    elif cmd == 'sync':
        cmd_sync()
    elif cmd == 'tab':
        cmd_tab(a[1], a[2], ' '.join(a[3:]))
    elif cmd == 'tabs':
        cmd_tabs()
    else:
        render(load())
        print(open(MD).read())
