#!/usr/bin/env python3
"""Step 3: pick the companies for a research run and write timeline/data/worklist.json.

Reads timeline/data/merged.json (run merge.py first). Companies that already have a file in timeline/research/
are skipped unless --redo is given. Order is tier, then list order, then (more than 20 companies) regrouped into
balanced batches, the costliest first; see the batching block below.

  worklist.py [--status open,tracker_lead,unknown,...] [--source first-pass,tracker,api,none]
              [--tier 1-5] [--names "A|B|C"] [--limit 100] [--redo] [--blind] [--skip-unchanged]

--blind leaves out previous_result, so a second-opinion run (the top-tier check) researches without the last answer.

--skip-unchanged (the full search passes it) leaves out a company whose whole job board is the same as when an agent
last read it, and lists it in timeline/data/carried.json; its research file stands as it is. All of these must hold:
board_prints.py has a print for its saved board and the research file was checked on or after the day that print
first appeared; the file is at most CARRY_DAYS old, so every company still gets an agent about once a week; the file
names the same board; its status isn't unknown; its board isn't flagged; its evidence doesn't say the browser pane was
unavailable; and the last check found no error in it. --names always researches the companies named.

--skip-swept (the full search passes it) leaves out every company whose board sweep.py read today (in full, over 90% of it, or
by searching a very large one for software words): its postings
are already in the ledger with a verdict each, so an agent would only repeat the read. Agents get the rest: boards that
need a browser, refuse scripts, or were read in part.

--source picks by where the current answer came from: first-pass (first-pass agents), tracker (tracker only),
api (job-board API check), research (timeline/research files; implies --redo), none.

Prints a summary and writes timeline/data/workflow_args.json, the `args` for the saved workflow
.claude/workflows/new-grad-research.js. Fill its "approval" field with his request, quoted, before running.
"""
import json, os, re, sys
from common import *


def source_kind(src):
    if src.startswith('first-party'):
        return 'research'
    if 'API' in src:
        return 'api'
    if src.startswith('tracker'):
        return 'tracker'
    if src == 'first-pass agent':
        return 'first-pass'
    return 'none'


def opt(name, default=None):
    if name in sys.argv:
        return sys.argv[sys.argv.index(name) + 1]
    return default


rows = json.load(open(f'{DATA}/merged.json'))
statuses = set(opt('--status', '').split(',')) - {''}
sources = set(opt('--source', '').split(',')) - {''}
tiers = opt('--tier')
if not tiers:
    lo, hi = 1, 11
elif '-' in tiers:
    lo, hi = map(int, tiers.split('-'))
else:
    lo = hi = int(tiers)
names = set(opt('--names', '').split('|')) - {''}
limit = int(opt('--limit', '100000'))
redo = '--redo' in sys.argv or 'research' in sources
done = {os.path.splitext(f)[0] for f in os.listdir(f'{TIMELINE}/research')} if os.path.isdir(f'{TIMELINE}/research') else set()

pick = []
for r in rows:
    if names and r['Company'] not in names:
        continue
    if statuses and r['Status'] not in statuses:
        continue
    if sources and source_kind(r['Source']) not in sources:
        continue
    if not lo <= r['Tier'] <= hi:
        continue
    if not redo and slug(r['Company']) in done:
        continue
    pick.append(r)
pick.sort(key=lambda r: r['Tier'])

src = {}
if os.path.exists(f'{TIMELINE}/sources.csv'):
    import csv
    src = {x['Company']: x for x in csv.DictReader(open(f'{TIMELINE}/sources.csv'))}
# doubtful saved boards from check_sources.py; the research agent confirms or replaces each one
flags = json.load(open(f'{DATA}/source_flags.json')) if os.path.exists(f'{DATA}/source_flags.json') else {}

CARRY_DAYS = 6
NO_PANE = re.compile(r'tab cap|no free tab|(browser pane|browser|pane) (was |is |were )?(unavailable|not available)', re.I)
last_errors = (json.load(open(f'{DATA}/validation.json')).get('errors', {})
               if os.path.exists(f'{DATA}/validation.json') else {})


def unchanged(r, prints):
    """The day the board's current print first appeared, when this company can be carried forward; else None."""
    spec = src.get(r['Company'], {}).get('jobs.py spec')
    p = prints.get(spec) if spec else None
    f = f"{TIMELINE}/research/{slug(r['Company'])}.json"
    if not p or not p.get('print') or r['Company'] in flags or r['Company'] in last_errors or not os.path.exists(f):
        return None
    try:
        d = json.load(open(f))
    except ValueError:
        return None
    checked = str(d.get('checked'))
    if not re.fullmatch(r'\d{4}-\d{2}-\d{2}', checked) or d.get('jobs_spec') != spec or d.get('status') in (None, 'unknown'):
        return None
    if checked < p['since'] or (TODAY - dt.date.fromisoformat(checked)).days > CARRY_DAYS or NO_PANE.search(str(d.get('evidence'))):
        return None
    return p['since']


if '--skip-unchanged' in sys.argv and not names:
    prints = json.load(open(f'{DATA}/board_prints.json')) if os.path.exists(f'{DATA}/board_prints.json') else {}
    carried = {r['Company']: s for r in pick if (s := unchanged(r, prints))}
    pick = [r for r in pick if r['Company'] not in carried]
    json.dump({'date': TODAY.isoformat(), 'companies': carried}, open(f'{DATA}/carried.json', 'w'), indent=1)
    print(f'{len(carried)} companies carried forward without an agent (board unchanged since their last check) '
          f'-> timeline/data/carried.json')
if '--skip-swept' in sys.argv and not names:
    cov = json.load(open(f'{DATA}/coverage.json')) if os.path.exists(f'{DATA}/coverage.json') else {}
    swept = {r['Company'] for r in pick if (c := cov.get(src.get(r['Company'], {}).get('jobs.py spec'), {})).get('date') == TODAY.isoformat()
             and (c.get('full') or c.get('note', '').startswith('searched only') or (c.get('read') or 0) >= 0.9 * (c.get('total') or 1e9))}
    pick = [r for r in pick if r['Company'] not in swept]
    print(f'{len(swept)} companies left out: sweep.py read their board today')
pick = pick[:limit]
# A rerun inside one run: validate.py's errors for the company, and the postings its file had before the run
# (the snapshot). Without them a rerun only sees the first pass's file, so it could never fix "a posting from the
# previous file left out", and 8 companies failed the check twice for that.
snap_time = os.path.getmtime(f'{DATA}/prev/status.csv') if os.path.exists(f'{DATA}/prev/status.csv') else None
val = json.load(open(f'{DATA}/validation.json')) if os.path.exists(f'{DATA}/validation.json') else {}
check_errors = val.get('errors', {}) if snap_time and val.get('run_start') == snap_time else {}


def snapshot_postings(sl):
    f, old = f'{TIMELINE}/research/{sl}.json', f'{DATA}/prev/research/{sl}.json'
    if not (snap_time and os.path.exists(f) and os.path.exists(old) and os.path.getmtime(f) >= snap_time):
        return None  # the file wasn't rewritten in this run, so it still is the previous file
    try:
        return [{'title': p.get('title'), 'url': p.get('url')} for p in json.load(open(old)).get('postings') or []
                if isinstance(p, dict)] or None
    except ValueError:
        return None


items = []
for r in pick:
    s = src.get(r['Company'], {})
    items.append({'name': r['Company'], 'tier': r['Tier'], 'slug': slug(r['Company']),
                  'jobs_spec': s.get('jobs.py spec') or None, 'jobs_page': s.get('Jobs page') or None,
                  'board_flag': flags.get(r['Company']),
                  'previous_result': None if '--blind' in sys.argv else
                  f"{r['Status']} ({r['Source'] or 'no source'}); {r['Notes'][:200]}",
                  'check_errors': check_errors.get(r['Company']),
                  'snapshot_postings': snapshot_postings(slug(r['Company'])),
                  'tracker_lead': r.get('Tracker lead') or None,
                  'tracker_last_cycle': r['Last year opened'] or None})
# Balance the batches so no agent is left running long after the rest (in one full search, two agents of 20 slow
# boards in a row ran 44-48 min while the median agent took 8). Each company's cost is its time from the last run
# (company_minutes.json, written by timing.py) or a guess. Heaviest first, each company goes to the cheapest batch
# that has room, so the slow ones spread one per batch, and light batches take more companies. Batches are written
# in a row, the costliest first, so the workflow starts them first. A rerun of a few companies keeps list order.
PER, MAX_PER = 20, 40
minutes = json.load(open(f'{DATA}/company_minutes.json')) if os.path.exists(f'{DATA}/company_minutes.json') else {}
boards = json.load(open(f'{DATA}/boards.json')) if os.path.exists(f'{DATA}/boards.json') else {}


def cost(x):
    if x['slug'] in minutes:
        return max(minutes[x['slug']]['minutes'], 0.3)
    jobs = max([b.get('n_jobs') or 0 for b in boards.get(x['name'], [])], default=0)
    # no API board means the browser; a big board takes paging; a flagged board needs a new one found
    return 0.3 + (0 if x['jobs_spec'] else 1.0) + min(jobs / 1000, 2) + (1 if x['board_flag'] else 0)


batch_sizes = None
if len(items) > PER:
    n = -(-len(items) // PER)
    bins = [[] for _ in range(n)]
    load = [0.0] * n
    for x in sorted(items, key=cost, reverse=True):
        i = min((i for i in range(n) if len(bins[i]) < MAX_PER), key=lambda i: load[i])
        bins[i].append(x)
        load[i] += cost(x)
    order = sorted(range(n), key=lambda i: -load[i])
    items = [x for i in order for x in bins[i]]
    batch_sizes = [len(bins[i]) for i in order]
    print(f'{n} batches, estimated minutes per batch {load[order[0]]:.0f} max, '
          f'{load[order[n // 2]]:.0f} median, {load[order[-1]]:.0f} min; sizes {min(batch_sizes)}-{max(batch_sizes)}; '
          f'{sum(1 for x in items if x["slug"] in minutes)} of {len(items)} costs measured')

json.dump(items, open(f'{DATA}/worklist.json', 'w'), indent=1)
# small enough to pass inline as the Workflow tool's args; agents read their companies from worklist.json
args = {'approval': 'FILL IN: his request, quoted', 'worklist': f'{DATA}/worklist.json', 'count': len(items)}
if batch_sizes:
    args['batch_sizes'] = batch_sizes
json.dump(args, open(f'{DATA}/workflow_args.json', 'w'), indent=1)
tiers_count = {}
for x in items:
    tiers_count[x['tier']] = tiers_count.get(x['tier'], 0) + 1
print(f'{len(items)} companies -> timeline/data/worklist.json; by tier {dict(sorted(tiers_count.items()))}; '
      f'{sum(1 for x in items if x["board_flag"])} with a board flag')
