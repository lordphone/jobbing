#!/usr/bin/env python3
"""Find a boardread.py reader for companies whose job board has none yet, and save the ones that work.

For every company in timeline/sources.csv with no spec, it guesses reader specs from the careers page's address and
HTML, tries each, and keeps the first that returns postings. Results go to timeline/data/reader_specs.json
({company: {spec, note, found}}); merge.py uses them when the research file names no spec. Sites that refuse
automated reading are left for the agents. A company whose guess failed is retried on the next run.
  find_reader.py [--only "A|B"]
"""
import csv, json, os, re, sys, concurrent.futures as cf
from urllib.parse import urlparse
from common import *
import boardread as B

PATH = f'{DATA}/reader_specs.json'


def guesses(page):
    u = urlparse(page)
    h, parts = u.netloc.lower(), [p for p in u.path.split('/') if p]
    sub, first = h.split('.')[0], (parts or [''])[0]
    out = []
    for rx, make in ((r'ats\.rippling\.com', lambda: f'rip:{next((p for p in parts if not re.fullmatch(r"[a-z]{2}-[A-Z]{2}", p)), "")}'),
                     (r'apply\.workable\.com', lambda: f'wk:{first}'), (r'jobs\.gem\.com', lambda: f'gem:{first}'),
                     (r'jobs\.jobvite\.com', lambda: f'jv:{parts[1] if first == "careers" and len(parts) > 1 else first}'),
                     (r'\.applytojob\.com', lambda: f'atj:{sub}'), (r'\.bamboohr\.com', lambda: f'bamboo:{sub}'),
                     (r'\.breezy\.hr', lambda: f'breezy:{sub}'), (r'\.recruitee\.com', lambda: f'recruitee:{h}'),
                     (r'www\.comeet\.com', lambda: 'comeet:' + '/'.join(parts[1:3])), (r'jobs\.ashbyhq\.com', lambda: f'ashby:{first}'),
                     (r'jobs\.apple\.com', lambda: 'apple:'), (r'google\.com$', lambda: 'google:' if 'careers' in page else ''),
                     (r'careers\.ibm\.com', lambda: 'ibm:'), (r'lifeattiktok\.com', lambda: 'tiktok:')):
        if re.search(rx, h):
            return [x for x in [make()] if x and (not x.endswith(':') or x in ('apple:', 'google:', 'ibm:', 'tiktok:'))]
    if re.search(r'indeed\.com|linkedin\.com|amd\.com', h) or 'ibm.com' in h:
        return []
    try:
        t = B.fetch(page, tries=2, timeout=15) or ''
    except B.Blocked:
        return ['blocked']
    except B.Failed:
        t = ''
    for rx, f in ((r'([\w-]+)\.(wd\d+)\.myworkdayjobs\.com/(?:[a-z]{2}-[A-Z]{2}/)?([\w-]+)(?=["\'?]|/?["\'])', 'wd:{}/{}/{}'),
                  (r'(?:boards|job-boards)\.greenhouse\.io/(?:embed/job_board(?:/js)?\?for=)?([\w-]+)', 'gh:{}'),
                  (r'jobs\.ashbyhq\.com/([\w.%-]+)', 'ashby:{}'), (r'jobs\.lever\.co/([\w.-]+)', 'lever:{}'),
                  (r'jobs\.gem\.com/([\w-]+)', 'gem:{}'), (r'apply\.workable\.com/([\w-]+)', 'wk:{}'),
                  (r'ats\.rippling\.com/(?:[a-z]{2}-[A-Z]{2}/)?([\w-]+)/jobs', 'rip:{}'), (r'([\w-]+)\.bamboohr\.com', 'bamboo:{}'),
                  (r'([\w-]+)\.applytojob\.com', 'atj:{}'), (r'([\w.-]+\.oraclecloud\.com)/hcmUI/CandidateExperience/\w+/sites/(\w+)', 'oracle:{}/{}')):
        m = re.search(rx, t)
        if m and m.group(1) not in ('www', 'embed', 'api', 'j', 'resources', 'app'):
            out.append(f.format(*m.groups()))
    if 'eagerLoadRefineSearch' in t or re.search(r'phenompeople|phenom\.com', t):
        loc = re.match(r'/(\w{2,6}/\w{2})(?=/|$)', u.path)
        out.append(f'ph:{h}/{loc[1] if loc else "us/en"}/search-results')
    if 'eightfold' in t or '/careers' == u.path and 'domain=' in page:
        out.append(f'eightfold:{h}/' + (re.search(r'domain=([\w.]+)', page + t) or [0, '.'.join(h.split('.')[-2:])])[1])
    if re.search(r'search-jobs|tbcdn|radancy', page + t):
        out.append(f'tb:{h}')
    if re.search(r'js-view-job|card-job', t):
        out.append(f'hd:{h}{u.path.rstrip("/")}')
    if re.search(r'jobs2web|rmkcdn|j2w|successfactors|jobTitle-link', t):
        out.append(f'sf:{h}')
    if 'avature' in t or 'JobDetail' in t or 'avature.net' in h:
        loc = '/'.join(p for p in parts if p not in ('SearchJobs', 'JobDetail', 'Home'))[:40]
        out += [f'avt:{h}/{loc or "careers"}'] + ([f'avt:{h}/careers'] if loc not in ('careers', '') else [])
    return list(dict.fromkeys(out))


def find(row):
    tried = []
    try:
        for sp in guesses(row['Jobs page']):
            if sp in ('apple:', 'google:', 'ibm:', 'tiktok:'):
                return row['Company'], sp, 'the company\'s own site'
            if sp == 'blocked':
                return row['Company'], None, 'site refuses automated reading'
            try:
                r = B.read(sp)
            except B.Failed as e:
                tried.append(f'{sp}: {e}')
                continue
            if r.jobs:
                return row['Company'], sp, r.note
            tried.append(f'{sp}: 0 jobs')
    except Exception as e:
        tried.append(f'{type(e).__name__}: {e}')
    return row['Company'], None, '; '.join(tried)[:200] or 'no known job system'


if __name__ == '__main__':
    have = json.load(open(PATH)) if os.path.exists(PATH) else {}
    only = set(sys.argv[sys.argv.index('--only') + 1].split('|')) if '--only' in sys.argv else None
    rows = [r for r in csv.DictReader(open(f'{TIMELINE}/sources.csv')) if r['Jobs page'] and
            (r['Company'] in only if only else not r['jobs.py spec'])]
    with cf.ThreadPoolExecutor(48) as ex:
        for fut in cf.as_completed([ex.submit(find, r) for r in rows]):
            c, sp, note = fut.result()
            if sp:
                have[c] = {'spec': sp, 'note': note, 'found': TODAY.isoformat()}
                json.dump(dict(sorted(have.items())), open(PATH, 'w'), indent=1, ensure_ascii=False)
            print(f'{"+" if sp else "-"} {c}: {sp or ""} {note}', flush=True)
    json.dump(dict(sorted(have.items())), open(PATH, 'w'), indent=1, ensure_ascii=False)
    print(f'{len(rows)} companies without a spec; {len(have)} now have a reader -> timeline/data/reader_specs.json')
