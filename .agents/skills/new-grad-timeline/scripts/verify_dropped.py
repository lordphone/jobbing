#!/usr/bin/env python3
"""Re-check every posting this run's research dropped as gone, and put back the ones that are still live.

Run after the research workflow, before validate.py. For each company in timeline/data/worklist.json, it looks at the
research file's `dropped` entries whose reason starts with "gone" and asks the job board's API (jobs.py posting()).
If the API returns the posting as live, the agent was wrong (Bank of America's live Quantitative Engineer req was
dropped as "page doesn't exist"): the posting goes back into `postings` from the previous file
(timeline/data/prev/research/), the status becomes open if it wasn't, and evidence says so. The same goes for a
posting from the previous file that the new file left out without a `dropped` entry at all (Snap's live Applications
Engineer, Level 3 vanished that way and the company went to closed). Postings with no API,
lookups that still fail after three tries and "ruled out" drops are left alone.

Writes timeline/data/restored.json ({company: [url, ...]}) for changes.py.
  verify_dropped.py
"""
import json, os, re, time, concurrent.futures as cf
from common import *
from jobs import posting

PREV = f'{DATA}/prev/research'
work = json.load(open(f'{DATA}/worklist.json'))
todo = []  # (slug, dropped entry)
for x in work:
    f = f'{TIMELINE}/research/{x["slug"]}.json'
    try:
        d = json.load(open(f))
    except (OSError, ValueError):
        continue
    for e in d.get('dropped') or []:
        if isinstance(e, dict) and e.get('url') and str(e.get('reason', '')).lower().startswith('gone'):
            todo.append((x['slug'], e))
    # left out silently: in the previous file, in neither postings nor dropped now
    kept = [q.get('url') for k in ('postings', 'dropped') for q in d.get(k) or [] if isinstance(q, dict) and q.get('url')]
    try:
        old = json.load(open(f'{PREV}/{x["slug"]}.json')).get('postings') or []
    except (OSError, ValueError):
        old = []
    tk = lambda t: re.sub(r'[^a-z0-9]+', ' ', str(t).lower()).strip()
    titles = {tk(q.get('title')) for q in d.get('postings') or [] if isinstance(q, dict)}
    for q in old:  # a same-titled posting in the new file is a repost under a new link (MITRE), not an omission
        if isinstance(q, dict) and q.get('url') and tk(q.get('title')) not in titles \
                and not any(same_posting(q['url'], k) for k in kept):
            todo.append((x['slug'], {'url': q['url'], 'left_out': True}))

with cf.ThreadPoolExecutor(8) as ex:
    def state(t):
        try:
            for pause in (3, 15, 0):  # 'failed' is a timeout or rate limit: 55 of 172 lookups failed with no retry
                p = posting(t[1]['url'])
                if p != 'failed':
                    break
                time.sleep(pause)
            return p
        except Exception as err:  # a URL jobs.py can't parse is unverified, not a reason to stop the run
            print(f'  {t[0]}: could not check {t[1]["url"]} ({type(err).__name__}: {err})')
            return 'unparsed url'
    states = list(ex.map(state, todo))

restored, counts = {}, {}
for (slug, e), p in zip(todo, states):
    k = 'live' if isinstance(p, dict) else p
    counts[k] = counts.get(k, 0) + 1
    if k != 'live':
        continue
    f = f'{TIMELINE}/research/{slug}.json'
    d = json.load(open(f))
    old = json.load(open(f'{PREV}/{slug}.json')) if os.path.exists(f'{PREV}/{slug}.json') else {}
    back = next((q for q in old.get('postings') or [] if same_posting(q.get('url'), e['url'])), None)
    if d.get('status') == 'excluded':
        print(f'  {d["company"]}: {e["url"]} is live, but the company is excluded; left for the report')
        continue
    if not back:
        print(f'  {d["company"]}: {e["url"]} is live but not in the previous file; left for the report')
        continue
    d['postings'] = (d.get('postings') or []) + [{**back, 'live_verified': 'api'}]
    d['dropped'] = [x for x in d.get('dropped') or [] if x.get('url') != e['url']]
    if d.get('status') != 'open':
        d['status'] = 'open'
    d['evidence'] = (d.get('evidence') or '') + f' verify_dropped: put back "{back.get("title")}", its API shows it live.'
    json.dump(d, open(f, 'w'), indent=2, ensure_ascii=False)
    restored.setdefault(d['company'], []).append(e['url'])

# keep this run's earlier restores (the main pass) when a rerun's check writes the file again
path, snap = f'{DATA}/restored.json', f'{DATA}/prev/status.csv'
if os.path.exists(path) and os.path.exists(snap) and os.path.getmtime(path) >= os.path.getmtime(snap):
    for c, us in json.load(open(path)).items():
        restored.setdefault(c, []).extend(u for u in us if u not in restored.get(c, []))
json.dump(restored, open(path, 'w'), indent=1)
print(f'checked {len(todo)} postings dropped as gone or left out: {counts}; put back {sum(map(len, restored.values()))} '
      f'at {len(restored)} companies -> timeline/data/restored.json')
for c, us in restored.items():
    print(f'  {c}: {", ".join(us)}')
