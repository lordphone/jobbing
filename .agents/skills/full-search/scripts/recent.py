#!/usr/bin/env python3
"""Print the recent-postings table for the end-of-run reply: open postings he hasn't applied to, posted (or, with no
posted date, discovered) in the last few days, newest discovered first. Postings this run found (not in the
snapshot at timeline/data/prev/postings.csv) are marked new and are always listed, whatever their posted date: a
posting first seen today but posted in September is still news to him. Reads timeline/postings.csv, so run it after
merge.py. Only postings in the areas inventory/job-rules.md shows are kept (--any-location keeps all). Each role links to its posting. A posting listed under several
companies (a parent and its subsidiary sharing one board) is one row naming them all.

--all lists every open posting he hasn't applied to, sorted by tier and then newest posted; --out FILE writes the
table there instead of printing it (the full list is timeline/APPLY.md). --posted keeps only postings whose own posted
date is in the last --days days.

  recent.py [--days 7] [--max-tier 5] [--any-location] [--posted] [--all] [--out timeline/APPLY.md]
"""
import csv, os, re, sys, datetime as dt

REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', '..'))
sys.path.insert(0, os.path.join(REPO, '.agents', 'skills', 'new-grad-timeline', 'scripts'))
from common import areas_of, norm_url, RULES

arg = lambda name, default: int(sys.argv[sys.argv.index(name) + 1]) if name in sys.argv else default
DAYS, MAX_TIER = arg('--days', 7), arg('--max-tier', 5)
since = (dt.date.today() - dt.timedelta(days=DAYS - 1)).isoformat()  # --days 7 on Oct 20: Oct 14 to Oct 20

wanted = lambda loc: '--any-location' in sys.argv or bool(areas_of(loc))

PREV = f'{REPO}/timeline/data/prev/postings.csv'
seen = {norm_url(r['Link']) for r in csv.DictReader(open(PREV))} if os.path.exists(PREV) else None
is_new = lambda r: seen is not None and norm_url(r['Link']) not in seen
when = lambda r: (r['Posted'] or r['Discovered'])[-10:]
ALL = '--all' in sys.argv
POSTED = '--posted' in sys.argv
pick = lambda r: ALL or (r['Posted'][-10:] >= since and not r['Posted'].startswith('on or') if POSTED else when(r) >= since or is_new(r))
rows = [r for r in csv.DictReader(open(f'{REPO}/timeline/postings.csv'))
        if not r['Applied'] and int(r['Tier']) <= MAX_TIER and pick(r) and wanted(r['Location'])]
# one row per posting: the same link under a parent and its subsidiary (Synopsys / Ansys, Booking Holdings / Priceline)
merged = {}
for r in rows:
    k = norm_url(r['Link'])
    if k in merged:
        m = merged[k]
        if r['Company'] not in m['Company'].split(' / '):
            m['Company'] += ' / ' + r['Company']
        m['Tier'] = min(m['Tier'], r['Tier'], key=int)
    else:
        merged[k] = dict(r)
rows = list(merged.values())
titled = lambda r: r['Level'] == 'new-grad title'  # entry-level titles come first within a tier and date (job-rules.md, Order)
rows.sort(key=lambda r: (r['Discovered'][-10:], -int(r['Tier']), titled(r)), reverse=True)  # newest discovered first, then by tier
if ALL:
    rows.sort(key=lambda r: (titled(r), (r['Posted'] or '')[-10:]), reverse=True)
    rows.sort(key=lambda r: int(r['Tier']))
elif POSTED:
    rows.sort(key=lambda r: (r['Posted'][-10:], -int(r['Tier']), titled(r)), reverse=True)
if '--out' in sys.argv:
    sys.stdout = open(os.path.join(REPO, sys.argv[sys.argv.index('--out') + 1]), 'w')
    print(f'# Open and not applied to, {dt.date.today()}\n')


def day(v):
    if not v:
        return '—'
    d = dt.date.fromisoformat(v[-10:])
    return ('≤ ' if v.startswith('on or') else '') + f'{d:%b} {d.day}'


cell = lambda s: (s or '').replace('|', '/')
where = 'any location' if '--any-location' in sys.argv else ', '.join(RULES['show_areas'])
print(f'{len(rows)} postings, tiers 1–{MAX_TIER}, {where}, not applied' + (
    ', every one open now, by tier and then newest posted.' if ALL else f': posted since {day(since)}, newest first.' if POSTED else
    f': posted (or, with no posted date, discovered) since {day(since)}, plus everything this run found. Sorted by discovered date.')
    + ' **new** = found by this run.\n')
print('| Posted | Discovered | Company | Role | Tier | Location | Deadline |')
print('|---|---|---|---|---|---|---|')
for r in rows:
    print(f"| {day(r['Posted'])} | {day(r['Discovered'])}{' **new**' if is_new(r) else ''} | {cell(r['Company'])} | [{cell(r['Role']).replace('[', '(').replace(']', ')')}]({r['Link']}) | {r['Tier']} | "
          f"{cell(r['Location']) or '—'} | {cell(r['Deadline']) or '—'} |")
