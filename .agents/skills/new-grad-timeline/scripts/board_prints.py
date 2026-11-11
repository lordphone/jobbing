#!/usr/bin/env python3
"""Fingerprint every saved job board that can be read in full, so a run can tell which boards changed.

Run after check_sources.py and before worklist.py. For each API spec in timeline/sources.csv it fetches the whole
board and hashes its postings (link, title, location). Writes timeline/data/board_prints.json:
{spec: {"print": hash or null, "n": postings, "since": first day this print was seen}}. `since` only moves when the
print changes, so "research checked on or after since" means the agent read the board as it is now.

`worklist.py --skip-unchanged` uses it to carry a company forward without an agent (see there for the conditions).
In the 2026-11-09 full search 1,831 of 1,970 companies came back with the same status and postings as three days
before, 1,446 of them on an API board, at about 18.8M agent tokens for the run.

No print (null, always researched): a board that didn't answer, a Workday board over WD_MAX postings or whose pages
didn't add up to its total, and the kinds only searched or not fetched here (Oracle, Eightfold, Amazon, browser).
  board_prints.py
"""
import csv, hashlib, json, os, concurrent.futures as cf
from common import *
import jobs

WD_MAX = 600  # 30 pages; bigger Workday boards go to an agent every run


def wd(spec):
    tenant, pod, site = spec.split('/')
    base = f'https://{tenant}.{pod}.myworkdayjobs.com'
    out, total = [], None
    for off in range(0, WD_MAX, 20):
        d = jobs.get(f'{base}/wday/cxs/{tenant}/{site}/jobs', {'appliedFacets': {}, 'limit': 20, 'offset': off, 'searchText': ''})
        if d is None:
            return None
        if total is None:
            total = d.get('total') or 0
            if total > WD_MAX:
                return None
        page = d.get('jobPostings') or []
        out += [(j.get('title', ''), j.get('locationsText', ''), '', f"{base}/{site}{j.get('externalPath', '')}") for j in page]
        if off + 20 >= total or not page:
            break
    return out if len({j[3] for j in out}) == total else None  # pages shifted or cut short: no print


FETCH = {'gh': jobs.b_gh, 'lever': jobs.b_lever, 'levereu': lambda s: jobs.b_lever(s, 'api.eu.lever.co'),
         'ashby': jobs.b_ashby, 'sr': jobs.b_sr, 'pinpoint': jobs.b_pinpoint, 'wd': wd}


def fingerprint(spec):
    kind, _, rest = spec.partition(':')
    try:
        rows = FETCH[kind](rest)
    except Exception:
        rows = None
    if not rows:  # None or an empty board: a 0-job answer is too often an error to trust as "unchanged"
        return spec, None, 0
    body = '\n'.join(sorted(f'{j[3]}|{j[0]}|{j[1]}' for j in rows))
    return spec, hashlib.sha1(body.encode()).hexdigest()[:16], len(rows)


if __name__ == '__main__':
    specs = sorted({r['jobs.py spec'] for r in csv.DictReader(open(f'{TIMELINE}/sources.csv'))
                    if r['jobs.py spec'].split(':')[0] in FETCH})
    path = f'{DATA}/board_prints.json'
    old = json.load(open(path)) if os.path.exists(path) else {}
    out = {}
    with cf.ThreadPoolExecutor(12) as ex:
        for spec, h, n in ex.map(fingerprint, specs):
            same = h and old.get(spec, {}).get('print') == h
            out[spec] = {'print': h, 'n': n, 'since': old[spec]['since'] if same else TODAY.isoformat()}
    json.dump(out, open(path, 'w'), indent=1)
    have = [v for v in out.values() if v['print']]
    print(f'{len(specs)} board specs: {len(have)} fingerprinted, {len(specs) - len(have)} without a print '
          f'(no answer, or a Workday board over {WD_MAX} postings); '
          f'{sum(1 for v in have if v["since"] < TODAY.isoformat())} unchanged since an earlier run '
          f'-> timeline/data/board_prints.json')
