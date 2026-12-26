#!/usr/bin/env python3
"""First-party job-board lookups for new-grad research. Standard library only.

  jobs.py board SPEC             list EVERY posting on the board (title | location | date | url), each with a hint tag
                                 from its title. Workday / Oracle / Eightfold boards over 3000 postings, and Amazon,
                                 can only be searched: the Coverage line says so.
  jobs.py screen SPEC | URL...   open postings and print their years / level / pay lines. SPEC screens the ones
                                 tagged new-grad title or unlabeled eng; pass URLs to screen any others you pick.
  jobs.py guess NAME [SLUG...]   try Greenhouse / Lever / Ashby / SmartRecruiters slugs for a company
  jobs.py workday TENANT [SITE...]   find a Workday board (tries wd1..wd503 and common site names)
  jobs.py detail URL             fetch one posting's text; print dates, every location, and citizenship / clearance /
                                 sponsorship / graduation lines
  jobs.py history REGEX          SimplifyJobs + vanshb03 tracker history for a company (last-year dates)

SPEC forms:
  gh:SLUG   lever:SLUG   levereu:SLUG   ashby:SLUG   sr:COMPANY_ID   wd:TENANT/wdN/SITE   oracle:HOST/SITE_NUMBER
  pinpoint:SUBDOMAIN   eightfold:HOST/DOMAIN (careers sites with /api/pcsx/search)   amazon:
"""
import datetime as dt, html, json, os, re, subprocess, sys, urllib.error, urllib.parse, urllib.request

NEWGRAD = re.compile(r'new grad|new college|college grad|university|graduate|early career|early in career|entry.level|'
                     r'campus|2027|junior|associate|engineer,? i\b|engineer,? 1\b|developer,? i\b|level 1\b|rotation|'
                     r'residen|apprentice|emerging talent|class of|\bamts\b|\bmts,? (?:i|1)\b|analyst program|development program', re.I)
ROLE = re.compile(r'software|engineer|developer|\ba?mts\b|\bsde\b|\bswe\b|machine learning|\bml\b|\bai\b|full.?stack|back.?end|'
                  r'platform|technolog|programmer|member of technical', re.I)
SKIP = re.compile(r'\bintern\b|internship|co-?op|senior|\bsr\b|\b[slp]mts\b|(?<!technical )staff|principal|\blead\b|manager|director', re.I)
# engineering roles a new grad could hold; titles at a higher level (III, 3) or hardware-side roles are left out
# MTS ladder: AMTS and MTS are entry / early level; SMTS, LMTS and PMTS are senior (SKIP)
ENGROLE = re.compile(r'engineer|developer|\bsde\b|\bswe\b|programmer|member of technical|\ba?mts\b|scientist', re.I)
HIGHER = re.compile(r'\b(iii|iv|v|3|4|5)\b(?![-–]\d)|\bl[4-9]\b|\b(?:architect|vp|vice president|head of|distinguished|fellow)\b|'
                    r'hardware|electrical|mechanical|asic|fpga|rtl|analog|firmware|physical design|field service', re.I)
YEARS = re.compile(r'[^.;]{0,90}\b\d{1,2}\s*(?:\+|(?:-|–|to)\s*\d{1,2}\+?)?\s*\+?\s*years?\b[^.;]{0,90}', re.I)
LEVEL = re.compile(r'[^.;]{0,90}(new grad|recent grad|recent college|early.career|entry.level|junior|university grad|'
                   r'graduat(?:e|ing) (?:in|by|between)|class of 202|level (?:i|1)\b|0-\d years)[^.;]{0,90}', re.I)
PAY = re.compile(r'\$\s?\d{2,3}(?:,\d{3}|k|\.\d+k?)?\s*(?:-|–|to)\s*\$?\s?\d{2,3}(?:,\d{3}|k|\.\d+k?)?', re.I)
ROLEQ = ('software', 'engineer', 'developer', 'machine learning', 'data engineer', 'technical staff', 'AMTS', 'MTS')
FLAGS = re.compile(r'[^.]{0,140}(u\.?s\.? citizen|citizenship|security clearance|clearance|green card|permanent resident|'
                   r'u\.?s\.? person|itar|export control|sponsor|work authori[sz]ation|graduat|years of experience|'
                  r'deadline|apply by|applications? (?:close|due)|closing date|accepting applications until)'
                   r'[^.]{0,140}', re.I)
LOCLINE = re.compile(r'[^.]{0,60}\b(locations?|based in|offices? in|work(ing)? classification)\b[^.]{0,140}', re.I)
WD_SITES = ['External', 'Careers', 'careers', 'External_Careers', 'ExternalCareers', 'External_Career_Site', 'Jobs',
            'jobs', 'Search', 'University', 'Campus', 'EarlyCareers', 'Early_Careers', 'en-US']
WD_PODS = ['wd1', 'wd3', 'wd5', 'wd12', 'wd103', 'wd108', 'wd501', 'wd503', 'wd504']


def get(url, data=None, timeout=25):
    req = urllib.request.Request(url, data=json.dumps(data).encode() if data is not None else None,
                                 headers={'User-Agent': 'Mozilla/5.0', 'Content-Type': 'application/json',
                                          'Accept': 'application/json'})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return json.loads(r.read())
    except urllib.error.HTTPError as e:
        return {} if e.code in (404, 410) else None  # {} = the board answered "no such posting"
    except Exception:
        return None  # network error, timeout, rate limit, blocked


def text(h):
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', html.unescape(h or ''))))


def ms(t):
    return dt.date.fromtimestamp(t / 1000).isoformat() if t else ''


# ---- boards: each returns list of (title, location, date, url) or None ----
def b_gh(slug):
    d = get(f'https://boards-api.greenhouse.io/v1/boards/{slug}/jobs')
    if not d or 'jobs' not in d:
        return None
    return [(j['title'], (j.get('location') or {}).get('name', ''),
             'first ' + (j.get('first_published') or '')[:10] if j.get('first_published') else 'upd ' + j.get('updated_at', '')[:10],
             j['absolute_url']) for j in d['jobs']]


def b_lever(slug, host='api.lever.co'):
    d = get(f'https://{host}/v0/postings/{slug}?mode=json')
    if not isinstance(d, list) or not d:
        return None
    return [(j['text'], (j.get('categories') or {}).get('location', ''), ms(j.get('createdAt')), j['hostedUrl']) for j in d]


def b_ashby(slug):
    d = get(f'https://api.ashbyhq.com/posting-api/job-board/{slug}')
    if not d or not d.get('jobs'):
        return None
    return [(j['title'], j.get('location', ''), (j.get('publishedAt') or '')[:10], j.get('jobUrl')) for j in d['jobs']]


# Boards that only answer searches (Workday, Oracle, Eightfold) are paged in full when they hold at most FULL_MAX
# postings. Bigger ones, and Amazon, are searched with new-grad and role keywords instead; COVERAGE says which.
FULL_MAX = 3000
COVERAGE = {}  # spec kind -> 'full' or a note on what was searched
NEWGRAD_Q = ('new grad', 'university', 'early career', 'college graduate', 'entry level', 'graduate', '2027',
             'associate', 'junior', 'software engineer I')


def b_sr(cid, q=''):
    out, off = [], 0
    while True:
        d = get(f'https://api.smartrecruiters.com/v1/companies/{cid}/postings?limit=100&offset={off}&q={urllib.parse.quote(q)}')
        if not d or not d.get('content'):
            break
        for j in d['content']:
            loc = j.get('location') or {}
            out.append((j['name'], f"{loc.get('city', '')}, {loc.get('region', '')}, {loc.get('country', '')}",
                        (j.get('releasedDate') or '')[:10], f"https://jobs.smartrecruiters.com/{cid}/{j['id']}"))
        off += 100
        if off >= d.get('totalFound', 0) or off >= 10000:
            break
    return out or None


def searched(fetch, queries, kind, total):
    """Run each keyword search through `fetch(q)` (a list of postings or None); de-duplicate by URL."""
    out, seen, ok = [], set(), False
    for q in queries:
        r = fetch(q)
        if r is None:
            continue
        ok = True
        for j in r:
            if j[3] not in seen:
                seen.add(j[3])
                out.append(j)
    COVERAGE[kind] = (f'SEARCHED, NOT THE FULL BOARD: {total if total else "too many"} postings, so only these '
                      f'searches were run: {", ".join(queries)}. Search the careers page for anything else.')
    return out if ok else None


def b_wd(spec):
    tenant, pod, site = spec.split('/')
    base = f'https://{tenant}.{pod}.myworkdayjobs.com'

    def page(q, cap):
        out, total = [], None
        for off in range(0, cap, 20):
            d = get(f'{base}/wday/cxs/{tenant}/{site}/jobs', {'appliedFacets': {}, 'limit': 20, 'offset': off, 'searchText': q})
            if d is None:
                return (None, None) if off == 0 else (out, total)
            if total is None:
                total = d.get('total') or 0  # Workday only reports the total on the first page
            for j in d.get('jobPostings', []):
                p = j.get('externalPath', '')
                out.append((j.get('title', ''), j.get('locationsText', ''), j.get('postedOn', ''), f'{base}/{site}{p}'))
            if off + 20 >= total or not d.get('jobPostings'):
                break
        return out, total

    first, total = page('', 20)
    if first is None:
        return None
    if total <= FULL_MAX:
        COVERAGE['wd'] = 'full'
        return page('', FULL_MAX)[0]
    return searched(lambda q: page(q, 2000)[0], NEWGRAD_Q + ROLEQ, 'wd', total)


def b_oracle(spec):
    host, site = spec.rsplit('/', 1)

    def page(q, cap):
        out, total = [], None
        for off in range(0, cap, 50):
            u = (f'https://{host}/hcmRestApi/resources/latest/recruitingCEJobRequisitions?onlyData=true'
                 f'&expand=requisitionList.secondaryLocations&finder=findReqs;siteNumber={site},limit=50,offset={off},'
                 f'keyword={urllib.parse.quote(q)},sortBy=POSTING_DATES_DESC')
            d = get(u)
            if not d or not d.get('items'):
                return (None, None) if off == 0 else (out, total)
            item = d['items'][0]
            if total is None:
                total = item.get('TotalJobsCount') or 0
            reqs = item.get('requisitionList', [])
            out += [(r['Title'], r.get('PrimaryLocation', ''), r.get('PostedDate', ''),
                     f'https://{host}/hcmUI/CandidateExperience/en/sites/{site}/job/{r["Id"]}') for r in reqs]
            if len(reqs) < 50:
                break
        return out, total

    first, total = page('', 50)
    if first is None:
        return None
    if total <= FULL_MAX:
        COVERAGE['oracle'] = 'full'
        return page('', FULL_MAX)[0]
    return searched(lambda q: page(q, 2000)[0], NEWGRAD_Q + ROLEQ, 'oracle', total)


def b_amazon(_=''):
    """Amazon has tens of thousands of postings: always searched."""
    def fetch(q):
        out = []
        for off in range(0, 1000, 100):
            d = get(f'https://www.amazon.jobs/en/search.json?base_query={urllib.parse.quote(q)}&country=USA'
                    f'&result_limit=100&offset={off}')
            jobs = (d or {}).get('jobs', [])
            out += [(j['title'], j.get('normalized_location', ''), j.get('posted_date', ''),
                     'https://www.amazon.jobs' + j['job_path']) for j in jobs]
            if len(jobs) < 100:
                break
        return out
    return searched(fetch, ('new grad', 'university graduate', 'early career', '2027', 'software development engineer I')
                    + ROLEQ, 'amazon', None)


def b_pinpoint(sub):
    d = get(f'https://{sub}.pinpointhq.com/postings.json')
    if not d or not d.get('data'):
        return None
    return [(j['title'], (j.get('location') or {}).get('name', ''), '', f"https://{sub}.pinpointhq.com{j.get('path', '')}")
            for j in d['data']]


def b_eightfold(spec):
    host, domain = spec.split('/')

    def page(q, cap):
        out, start = [], 0
        while start < cap:
            d = get(f'https://{host}/api/pcsx/search?domain={domain}&query={urllib.parse.quote(q)}'
                    f'&location=United%20States&start={start}')
            if not d or not isinstance(d.get('data'), dict):
                return None if start == 0 else out
            positions = d['data'].get('positions', [])
            for p in positions:
                ts = p.get('postedTs') or p.get('creationTs')
                out.append((p['name'], ';'.join(p.get('standardizedLocations') or p.get('locations') or []),
                            dt.date.fromtimestamp(ts).isoformat() if ts else '', f"https://{host}{p.get('positionUrl', '')}"))
            if not positions:
                break
            start += len(positions)
        return out

    full = page('', FULL_MAX + 1)
    if full is None:
        return None
    if len(full) <= FULL_MAX:
        COVERAGE['eightfold'] = 'full (US locations)'
        return full
    return searched(lambda q: page(q, 2000), NEWGRAD_Q + ROLEQ, 'eightfold', f'over {FULL_MAX}')


BOARDS = {'amazon': b_amazon, 'levereu': lambda s: b_lever(s, 'api.eu.lever.co'), 'pinpoint': b_pinpoint,
          'eightfold': b_eightfold, 'gh': b_gh, 'lever': b_lever, 'ashby': b_ashby, 'sr': b_sr, 'wd': b_wd, 'oracle': b_oracle}


def tag(title):
    """A hint for the reader, never a filter: every fetched posting is printed."""
    if NEWGRAD.search(title) and ROLE.search(title) and not SKIP.search(title):
        return 'new-grad title'
    if ENGROLE.search(title) and ROLE.search(title) and not SKIP.search(title) and not HIGHER.search(title):
        return 'unlabeled eng'
    if ENGROLE.search(title) and ROLE.search(title):
        return 'senior/intern?'
    return 'other'


def full_read(spec):
    """(jobs, coverage line) through boardread.py, the one reader every script and agent uses."""
    import boardread
    try:
        r = boardread.read(spec)
    except boardread.Failed as e:
        print(f'{spec}: {type(e).__name__}: {e}')
        return None, ''
    return [(j['title'], j['loc'], j['date'], j['url']) for j in r.jobs], ('full: ' if r.full else 'PARTIAL, NOT THE FULL BOARD: ') + r.note


ORDER = ('new-grad title', 'unlabeled eng', 'senior/intern?', 'other')


def board(spec, show_all=True):
    jobs, cov = full_read(spec)
    if jobs is None:
        print(f'{spec}: not found / no response')
        return None
    counts = {t: sum(1 for j in jobs if tag(j[0]) == t) for t in ORDER}
    print(f'{spec}: {len(jobs)} postings. Coverage: {cov}')
    print('Every posting is listed. Tags are hints from the title only; judge each yourself. '
          + ', '.join(f'{t}: {n}' for t, n in counts.items()))
    for j in sorted(jobs, key=lambda j: ORDER.index(tag(j[0]))):
        print(f'  [{tag(j[0])}] ' + ' | '.join(str(x) for x in j))
    return jobs


def screen(target):
    """Open postings and print what decides their level. target: a SPEC (screens its 'new-grad title' and
    'unlabeled eng' postings) or one or more posting URLs you picked from `board`."""
    import concurrent.futures as cf
    if target and target[0].startswith('http'):
        picks = [(u, '', '', u) for u in target]
    else:
        jobs, _ = full_read(target[0])
        if jobs is None:
            print(f'{target[0]}: not found / no response')
            return
        picks = [j for j in jobs if tag(j[0]) in ('new-grad title', 'unlabeled eng')]
        print(f'{target[0]}: screening {len(picks)} postings tagged new-grad title / unlabeled eng '
              f'(pass URLs to screen others)')
    with cf.ThreadPoolExecutor(8) as ex:
        for j, p in zip(picks, ex.map(lambda j: posting(j[3]), picks)):
            if p == 'closed':
                print(f'- {j[0]} | {j[1]} | {j[3]}')
                print('    (CLOSED: the board marks it as no longer taking applications)')
                continue
            if isinstance(p, dict):
                print(f"- {p['title']} | {'; '.join(p['locations'])[:120]} | {j[3]}")
            else:
                print(f'- {j[0]} | {j[1]} | {j[3]}')
                print('    (could not read the posting via API: open it in the browser pane)')
                continue
            lines = [m.group(0).strip() for rx in (LEVEL, YEARS) for m in rx.finditer(p['text'])]
            for x in list(dict.fromkeys(lines))[:5]:
                print('    >', x[:200])
            pay = list(dict.fromkeys(m.group(0) for m in PAY.finditer(p['text'])))[:2]
            if pay:
                print('    $', '; '.join(pay))
            if not lines:
                print('    (no years or level line found: read the posting)')


def guess(name, extra):
    base = re.sub(r'[^a-z0-9 ]', '', name.lower().replace('&', 'and')).split()
    slugs = list(dict.fromkeys(extra + [''.join(base), '-'.join(base), ''.join(base) + 'hq', ''.join(base) + 'inc',
                                        ''.join(base) + 'careers', ''.join(base) + 'ai']))
    for s in slugs:
        for kind in ('gh', 'ashby', 'lever', 'sr'):
            jobs = BOARDS[kind](s)
            if jobs:
                extra_info = ''
                if kind == 'gh':
                    extra_info = ' name=' + str((get(f'https://boards-api.greenhouse.io/v1/boards/{s}') or {}).get('name'))
                print(f'{kind}:{s}  {len(jobs)} postings{extra_info}  e.g. {jobs[0][0]} | {jobs[0][1]}')
    print('Check the board name / sample titles really belong to this company before using it.')


def workday(tenant, sites):
    for pod in WD_PODS:
        for s in list(dict.fromkeys(sites + WD_SITES + [tenant, tenant.capitalize(), tenant.upper(), tenant + '_careers',
                                                         tenant + 'careers', tenant.capitalize() + '_Careers'])):
            d = get(f'https://{tenant}.{pod}.myworkdayjobs.com/wday/cxs/{tenant}/{s}/jobs',
                    {'appliedFacets': {}, 'limit': 1, 'offset': 0, 'searchText': ''}, timeout=10)
            if d and 'total' in d:
                print(f'wd:{tenant}/{pod}/{s}  total={d["total"]}')
                return
    print('not found — get the exact URL from the careers page ("Search jobs" link) or a search result')


def wd_unposted(api):
    """True when Workday answers 403 "permission denied" (errorCode S22) for a posting. That is its answer for a req
    that exists but was taken down; an unknown req gets 404 and a live one 200. Without this, 56 of 172 postings
    dropped as gone read as LOOKUP FAILED and could not be confirmed."""
    try:
        urllib.request.urlopen(urllib.request.Request(api, headers={'User-Agent': 'Mozilla/5.0',
                                                                    'Accept': 'application/json'}), timeout=25)
    except urllib.error.HTTPError as e:
        return e.code == 403 and b'S22' in e.read(400)
    except Exception:
        pass
    return False


def posting(url):
    """One posting via its job-board API: dict(title, text, dates, locations); 'closed' if the board returned it
    marked as no longer taking applications (SmartRecruiters active=false, Workday canApply/posted false); 'missing'
    if the board answered without it; 'failed' if the lookup itself failed (says nothing about open/closed); 'noapi'
    if unsupported."""
    u = urllib.parse.urlparse(url)
    t, title, dates, locs, resp, closed = '', '', '', [], {}, False
    m = re.search(r'greenhouse\.io/(?:embed/job_app\?for=)?([\w-]+)/jobs/(\d+)', url) or \
        (re.search(r'gh_jid=(\d+)', url) and None)
    if m:
        j = resp = get(f'https://boards-api.greenhouse.io/v1/boards/{m.group(1)}/jobs/{m.group(2)}?content=true')
        j = j or {}
        title, t = j.get('title', ''), text(j.get('content'))
        dates = f"first_published={j.get('first_published')} updated={j.get('updated_at')}"
        locs = [(j.get('location') or {}).get('name', '')] + [o.get('name', '') for o in j.get('offices') or []]
    elif 'myworkdayjobs.com' in u.netloc:
        tenant = u.netloc.split('.')[0].replace('-', '_')  # osv-rubicon's API name is osv_rubicon
        parts = [p for p in u.path.split('/') if p]
        if re.match(r'[a-z]{2}-[A-Z]{2}$', parts[0]):
            parts = parts[1:]
        site, path = parts[0], '/'.join(parts[1:])
        api = f'https://{u.netloc}/wday/cxs/{tenant}/{site}/{path}'
        resp = get(api)
        if resp is None and wd_unposted(api):
            return 'closed'
        j = (resp or {}).get('jobPostingInfo', {})
        title, t = j.get('title', ''), text(j.get('jobDescription'))
        closed = j.get('canApply') is False or j.get('posted') is False
        dates = f"postedOn={j.get('postedOn')} startDate={j.get('startDate')} endDate={j.get('endDate')} timeType={j.get('timeType')}"
        locs = [j.get('location', '')] + list(j.get('additionalLocations') or [])
    elif 'lever.co' in u.netloc:
        slug, jid = [p for p in u.path.split('/') if p][:2]
        api = 'api.eu.lever.co' if '.eu.' in u.netloc else 'api.lever.co'
        j = resp = get(f'https://{api}/v0/postings/{slug}/{jid}')
        j = j or {}
        title = j.get('text', '')
        t = text(j.get('description', '') + ' '.join(x.get('content', '') for x in j.get('lists', [])) + j.get('additional', ''))
        dates = f"createdAt={ms(j.get('createdAt'))}"
        c = j.get('categories') or {}
        locs = list(c.get('allLocations') or []) or [c.get('location', '')]
    elif 'ashbyhq.com' in u.netloc:
        slug, jid = [p for p in u.path.split('/') if p][:2]
        resp = get(f'https://api.ashbyhq.com/posting-api/job-board/{slug}')
        for j in (resp or {}).get('jobs', []):
            if jid in (j.get('jobUrl') or '') or j.get('id') == jid:
                title, t, dates = j['title'], j.get('descriptionPlain', ''), f"publishedAt={j.get('publishedAt')}"
                locs = [j.get('location', '')] + [x.get('location', '') for x in j.get('secondaryLocations') or []]
                if j.get('workplaceType') == 'Remote':  # isRemote is also true for hybrid jobs
                    locs.append('Remote')
    elif 'smartrecruiters.com' in u.netloc:
        cid, jid = [p for p in u.path.split('/') if p][:2]
        jid = jid.split('-')[0]
        j = resp = get(f'https://api.smartrecruiters.com/v1/companies/{cid}/postings/{jid}')
        j = j or {}
        title = j.get('name', '')
        closed = j.get('active') is False
        t = text(' '.join(s.get('text', '') for s in ((j.get('jobAd') or {}).get('sections') or {}).values()))
        dates = f"releasedDate={j.get('releasedDate')}"
        lo = j.get('location') or {}
        locs = [lo.get('fullLocation') or ', '.join(x for x in (lo.get('city'), lo.get('region'), lo.get('country')) if x)]
        if lo.get('remote'):
            locs.append('Remote')
    elif '/hcmUI/CandidateExperience' in url:
        m = re.search(r'/sites/([^/]+)/job/(\d+)', url)
        if not m:  # a job-list link (.../sites/CX_1/jobs), not a posting
            return 'noapi'
        site, jid = m.groups()
        d = resp = get(f'https://{u.netloc}/hcmRestApi/resources/latest/recruitingCEJobRequisitionDetails?expand=all'
                       f'&onlyData=true&finder=ById;Id=%22{jid}%22,siteNumber={site}')
        j = ((d or {}).get('items') or [{}])[0]
        title = j.get('Title', '')
        t = text(''.join(j.get(k) or '' for k in ('ExternalDescriptionStr', 'ExternalQualificationsStr',
                                                  'ExternalResponsibilitiesStr')))
        dates = f"posted={j.get('ExternalPostedStartDate')} ends={j.get('ExternalPostedEndDate')}"
        locs = [j.get('PrimaryLocation', '')] + [x.get('Name', '') for x in j.get('secondaryLocations') or []]
    else:
        return 'noapi'
    if not title:
        return 'failed' if resp is None else 'missing'
    if closed:
        return 'closed'
    return {'title': title, 'text': t, 'dates': dates, 'locations': list(dict.fromkeys(x.strip() for x in locs if x and x.strip()))}


def detail(url):
    p = posting(url)
    if p == 'noapi':
        print('No API for this host. Open it in the browser pane (it renders JavaScript) or WebFetch it.')
        return
    if p == 'failed':
        print('LOOKUP FAILED (network error, timeout, rate limit or blocked). This says nothing about whether the '
              'posting is open: retry, or open it in the browser pane.')
        return
    if p == 'closed':
        print('CLOSED: the job board returned this posting marked as no longer taking applications '
              '(SmartRecruiters active=false, Workday canApply=false, or Workday "permission denied" for a req it took '
              'down). That is gone, per Closed means.')
        return
    if p == 'missing':
        print('NOT ON THE BOARD: the job board answered but did not return this posting. It may be closed or just '
              'unlisted. Open the posting page in the browser pane before calling it closed.')
        return
    print(p['title'], '|', p['dates'])
    print('  locations:', '; '.join(p['locations']) or '(none in API — read them from the page)')
    for s in list(dict.fromkeys(m.group(0).strip() for m in LOCLINE.finditer(p['text'])))[:3]:
        print('  @', s[:220])
    for s in list(dict.fromkeys(m.group(0).strip() for m in FLAGS.finditer(p['text'])))[:8]:
        print('  >', s[:300])


CACHE = os.path.join(os.environ.get('TMPDIR', '/tmp'), 'newgrad-trackers')


def history(rx):
    """Company postings from tracker history, with first-seen dates. Clones the trackers once into $TMPDIR."""
    os.makedirs(CACHE, exist_ok=True)
    repos = {'SimplifyJobs/New-Grad-Positions': '.github/scripts/listings.json',
             'vanshb03/New-Grad-2027': '.github/scripts/listings.json'}
    files = []
    for r, path in repos.items():
        d = os.path.join(CACHE, r.split('/')[1])
        if not os.path.isdir(d):
            subprocess.run(['git', 'clone', '-q', '--filter=blob:none', f'https://github.com/{r}.git', d], check=True)
        files.append(os.path.join(d, path))
        if r.startswith('SimplifyJobs'):  # the file is reset each cycle; keep monthly snapshots of past cycles
            for day in ('2025-05-25', '2025-09-15', '2025-12-15', '2026-01-26'):
                snap = os.path.join(CACHE, f'simplify_{day}.json')
                if not os.path.exists(snap):
                    h = subprocess.run(['git', '-C', d, 'log', '--format=%h', f'--until={day}', '-1', '--', path],
                                       capture_output=True, text=True).stdout.strip()
                    if h:
                        with open(snap, 'w') as f:
                            subprocess.run(['git', '-C', d, 'show', f'{h}:{path}'], stdout=f, check=True)
                files.append(snap)
    arch = os.path.join(CACHE, 'New-Grad-2027', 'archived', '2025', 'listings.json')
    if os.path.exists(arch):
        files.append(arch)
    seen, rows = set(), []
    for fn in files:
        if not os.path.exists(fn):
            continue
        for x in json.load(open(fn)):
            if re.search(rx, x.get('company_name', ''), re.I) and x.get('category') not in ('Hardware', 'Product'):
                if x['id'] in seen:
                    continue
                seen.add(x['id'])
                rows.append((dt.date.fromtimestamp(x['date_posted']).isoformat(), 'active' if x.get('active') else 'closed',
                             (x.get('sponsorship') or '')[:14], x['title'][:70], ';'.join(x.get('locations') or [])[:40],
                             x.get('url', '')[:110]))
    for r in sorted(rows):
        print(' | '.join(r))
    print(f'{len(rows)} postings. Last cycle = first new-grad SWE posting between 2025-07 and 2026-01.')


if __name__ == '__main__':
    a = sys.argv[1:]
    if not a:
        print(__doc__)
    elif a[0] == 'board':
        board(a[1])
    elif a[0] == 'screen':
        screen(a[1:])
    elif a[0] == 'guess':
        guess(a[1], a[2:])
    elif a[0] == 'workday':
        workday(a[1], a[2:])
    elif a[0] == 'detail':
        detail(a[1])
    elif a[0] == 'history':
        history(a[1])
    else:
        print(__doc__)
