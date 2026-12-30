#!/usr/bin/env python3
"""Read a whole job board and say honestly how much of it was read. Standard library only.

read(spec) -> Read(jobs, total, full, note)
  jobs   list of dicts: title, loc, date, url, and text when the board's list already includes the description
  total  how many postings the board says it has (None when it doesn't say)
  full   True only when every posting the board reported (in the US and Canada, where the board can filter) was read
  note   what was or wasn't read, for people
Raises Blocked when the site refuses automated reading (401/403) and Failed when it didn't answer. Neither says
anything about whether a job is open, and a refusal is never worked around.

Earlier versions returned whatever pages arrived before an error and still called the board "full"; Qualcomm was once
judged from 350 of its 856 US postings that way.

Specs: gh lever levereu ashby sr wd oracle pinpoint eightfold amazon (see jobs.py), and
  wk:SLUG (Workable)   rip:SLUG (Rippling)   gem:SLUG   bamboo:SUBDOMAIN   breezy:SUBDOMAIN   recruitee:HOST
  atj:SUBDOMAIN (applytojob / JazzHR)   jv:SLUG (Jobvite)   tb:HOST (TalentBrew /search-jobs)
  sf:HOST (SuccessFactors /search/)   avt:HOST/PORTAL (Avature)   hd:HOST/PATH (job cards with ?page=N, e.g. ServiceNow)
  ph:HOST/PATH (Phenom /search-results)   comeet:SLUG/ID   apple:   google:   ibm:   tiktok:
"""
import collections, concurrent.futures as cf, gzip, datetime as dt, html, json, random, re, threading, time, urllib.error, urllib.parse, urllib.request

Read = collections.namedtuple('Read', 'jobs total full note')
UA = 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36'
PAGES = 160  # most list pages read from one board
DEEP = False  # True (the new job search sets it): no page limit, and big boards are read in full instead of searched by role
GIVE_UP = 15  # with DEEP, pages in a row that may fail before the rest of a board is left


class Failed(Exception):
    pass


class Blocked(Failed):
    pass


# At most this many requests at once to one host, so a sweep of 1,700 boards never leans on a shared API.
# Running two board checks side by side once got 400 Greenhouse boards rate-limited.
LIMIT = {'boards-api.greenhouse.io': 3, 'api.ashbyhq.com': 3, 'api.lever.co': 3, 'api.smartrecruiters.com': 3,
         'apply.workable.com': 1, 'api.rippling.com': 2, 'api.gem.com': 2, 'apply.careers.microsoft.com': 1, 'myworkdayjobs.com': 12, 'jobs.apple.com': 4}
_sems, _lock = {}, threading.Lock()


def _sem(host):
    if host.endswith('myworkdayjobs.com'):  # every customer sits behind one rate limit: 32 at once got 429s on 2026-12-22
        host = 'myworkdayjobs.com'
    with _lock:
        return _sems.setdefault(host, threading.BoundedSemaphore(
            LIMIT.get(host, 4 if host.endswith('oraclecloud.com') else 2)))


PACE = {'eightfold': 2.0}  # seconds between requests to one job system, whichever company they are for
_next = {}


def pace(system):
    """Wait for this system's next turn. Eightfold refuses every company for a while after a burst (2026-12-23)."""
    with _lock:
        turn = max(time.monotonic(), _next.get(system, 0))
        _next[system] = turn + PACE[system]
    time.sleep(max(0, turn - time.monotonic()))


def fetch(url, data=None, headers=None, tries=4, timeout=30):
    """Body text. None for 404/410. Waits out rate limits and server errors; raises Blocked / Failed otherwise."""
    h = {'User-Agent': UA, 'Accept': 'application/json, text/html, */*', 'Accept-Encoding': 'gzip', **(headers or {})}
    body = None
    if data is not None:
        body, h['Content-Type'] = json.dumps(data).encode(), 'application/json'
    host, err = urllib.parse.urlparse(url).netloc, ''
    for i in range(tries):
        pause = (2, 8, 20, 0)[min(i, 3)]
        try:
            with _sem(host):
                with urllib.request.urlopen(urllib.request.Request(url, data=body, headers=h), timeout=timeout) as r:
                    raw = r.read()
                    return (gzip.decompress(raw) if raw[:2] == b'\x1f\x8b' else raw).decode('utf-8', 'replace')
        except urllib.error.HTTPError as e:
            if e.code in (404, 410):
                return None
            if e.code in (401, 403):
                raise Blocked(f'HTTP {e.code}')
            if e.code != 429 and e.code < 500:
                raise Failed(f'HTTP {e.code}')
            err, ra = f'HTTP {e.code}', e.headers.get('Retry-After') or ''
            pause = min(int(ra), 45) if ra.isdigit() else pause
        except Exception as e:
            err = f'{type(e).__name__}: {str(e)[:80]}'
        if i + 1 < tries:
            time.sleep(pause + random.random())
    raise Failed(err)


def jget(url, data=None, **k):
    t = fetch(url, data, **k)
    if t is None:
        return None
    try:
        return json.loads(t)
    except ValueError:
        raise Failed('answer was not JSON')


def text(h):
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', html.unescape(h or '')))).strip()


def day(t):
    """ISO date from epoch seconds / milliseconds or an ISO string, else ''."""
    if isinstance(t, (int, float)) and t:
        return dt.datetime.fromtimestamp(t / 1000 if t > 1e11 else t).date().isoformat()
    m = re.match(r'\d{4}-\d{2}-\d{2}', str(t or ''))
    if m:
        return m.group(0)
    for f in ('%b %d, %Y', '%B %d, %Y', '%m/%d/%Y', '%d %b %Y'):
        try:
            return dt.datetime.strptime(str(t).strip(), f).date().isoformat()
        except ValueError:
            pass
    return ''


def ago(s, today=None):
    """Workday's "Posted 3 Days Ago" as a date; '30+' is only a bound."""
    today = today or dt.date.today()
    s = str(s or '')
    if 'Today' in s:
        return today.isoformat()
    if 'Yesterday' in s:
        return (today - dt.timedelta(1)).isoformat()
    m = re.search(r'(\d+)(\+?) Days? Ago', s)
    return ('on or before ' if m[2] else '') + (today - dt.timedelta(int(m[1]))).isoformat() if m else ''


def J(title, loc, date, url, txt=None):
    j = {'title': html.unescape(re.sub(r'\s+', ' ', title or '')).strip(), 'loc': html.unescape(re.sub(r'\s+', ' ', loc or '')).strip(' ,;'),
         'date': date or '', 'url': url or ''}
    if txt:
        j['text'] = txt
    return j


def uniq(jobs):
    out = {}
    for j in jobs:
        k = j['url']
        if k in out:
            if j['loc'] and j['loc'] not in out[k]['loc']:
                out[k]['loc'] += '; ' + j['loc']
        else:
            out[k] = j
    return list(out.values())


def done(jobs, total, what='', slack=0):
    """A Read whose `full` is earned: the number of different postings read has to reach the number the board reported."""
    jobs = uniq(jobs)
    full = total is None or len(jobs) >= total - slack
    return Read(jobs, total, full, (f'read all {len(jobs)}' if full else f'read {len(jobs)} of {total}') + (f' ({what})' if what else ''))


def paged(page, size, cap=PAGES, first=None):
    """page(offset, n) -> (jobs, total). Reads every page; once the first page gives the total, the rest are read a
    few at a time. A page that fails after its retries is left out, and done() then reports the board as partial.
    Boards that shuffle between pages repeat some postings and skip others, so a short read gets one more pass.
    first: what page(0, 0) returned, when the caller already asked."""
    if DEEP:
        cap = 10 ** 6
    lost = 0
    out, total = first or page(0, 0)
    got = {j['url'] for j in out}
    step, why = size or len(out), []
    if not out or (total is not None and len(got) >= total):
        return out, total, ''
    if total is None or not step:  # no total to plan with: read on until a page brings nothing new
        for n in range(1, cap):
            try:
                jobs, _ = page(n * step, n)
            except Failed as e:
                return out, len(got) + 1, f'page {n + 1} failed: {e}'
            new = [j for j in jobs if j['url'] not in got]
            if not new:
                return out, None, ''
            out += jobs
            got |= {j['url'] for j in new}
        return out, len(got) + 1, f'stopped after {cap} pages'
    need = range(1, min(cap, -(-total // step)))
    if -(-total // step) > cap:
        why.append(f'stopped after {cap} pages')
    had = 0
    for attempt in range(8):
        with cf.ThreadPoolExecutor(4) as ex:
            def one(n):
                nonlocal lost
                if DEEP and lost >= GIVE_UP:
                    return Failed(f'left after {GIVE_UP} failed pages in a row')
                try:
                    got = page(n * step, n)[0]
                    lost = 0
                    return got
                except Failed as e:
                    lost += 1
                    return e
            for n, r in zip(need, ex.map(one, need)):
                if isinstance(r, Failed):
                    why.append(f'page {n + 1} failed: {r}')
                else:
                    out += r
        have = len({j['url'] for j in out})
        bad = [int(m[1]) for m in (re.match(r'page (\d+) failed: HTTP (?:429|5)', w) for w in why) if m]
        if bad and len(bad) <= 12 and not attempt:  # refused for speed: ask for those pages again, slowly
            time.sleep(20)
            for p in bad:
                try:
                    out += page((p - 1) * step, p - 1)[0]
                    why = [w for w in why if not w.startswith(f'page {p} failed')]
                    time.sleep(3)
                except Failed:
                    break
            have = len({j['url'] for j in out})
        if have >= total - (total // 100 if attempt < 1 else 0) or len(why) > 5 or total > 2500 or attempt and have == had:
            break
        had = have
        why = [w for w in why if w.startswith('stopped')]
    return out, total, '; '.join(why[:3])


def whole(page, size, cap=PAGES, first=None):
    """Every page of a board that reports a total. Up to 1% may be missing: postings shift between pages while a live board is read."""
    out, t, why = paged(page, size, cap, first)
    return done(out, t, why, slack=(t or 0) // 100)


# ---- one request for the whole board, descriptions included ----
def r_gh(s):
    d = jget(f'https://boards-api.greenhouse.io/v1/boards/{s}/jobs?content=true')
    if d is None:
        raise Failed('no such board')
    return done([J(j['title'], '; '.join(dict.fromkeys(x for x in [(j.get('location') or {}).get('name', '')] if x)),
                   day(j.get('first_published')), j['absolute_url'], text(j.get('content'))) for j in d.get('jobs', [])], None)


def r_lever(s, host='api.lever.co'):
    d = jget(f'https://{host}/v0/postings/{s}?mode=json')
    if not isinstance(d, list):
        raise Failed('no such board')
    return done([J(j['text'], '; '.join((j.get('categories') or {}).get('allLocations') or [(j.get('categories') or {}).get('location') or '']),
                   day(j.get('createdAt')), j['hostedUrl'],
                   text(j.get('description', '') + ' '.join(x.get('text', '') + ': ' + x.get('content', '') for x in j.get('lists', [])) +
                        j.get('additional', ''))) for j in d], None)


def r_ashby(s):
    d = jget(f'https://api.ashbyhq.com/posting-api/job-board/{s}')
    if d is None:  # some companies turn the API off and keep the public page (Whatnot)
        m = re.search(r'window\.__appData\s*=\s*(\{.*?\});', fetch(f'https://jobs.ashbyhq.com/{s}') or '', re.S)
        board = m and json.loads(m[1]).get('jobBoard')
        if not board:
            raise Failed('no such board')
        return done([J(j['title'], '; '.join([j.get('locationName') or ''] + [x.get('locationName') or '' for x in j.get('secondaryLocations') or []]
                                             + (['Remote'] if j.get('workplaceType') == 'Remote' else [])), '', f"https://jobs.ashbyhq.com/{s}/{j['id']}")
                     for j in board['jobPostings']], None)
    return done([J(j['title'], '; '.join(dict.fromkeys([j.get('location') or ''] + [x.get('location') or '' for x in j.get('secondaryLocations') or []]
                                                       + (['Remote'] if j.get('workplaceType') == 'Remote' else []))),
                   day(j.get('publishedAt')), j.get('jobUrl'), re.sub(r'\s+', ' ', j.get('descriptionPlain') or '')) for j in d.get('jobs', [])], None)


def r_gem(s):
    d = jget(f'https://api.gem.com/job_board/v0/{s}/job_posts/')
    if not isinstance(d, list):
        raise Failed('no such board')
    return done([J(j.get('title'), (j.get('location') or {}).get('name', ''), day(j.get('first_published_at') or j.get('created_at')),
                   j.get('absolute_url'), text(j.get('content'))) for j in d], None)


def r_breezy(s):
    d = jget(f'https://{s}.breezy.hr/json')
    if not isinstance(d, list):
        raise Failed('no such board')
    return done([J(j.get('name'), (j.get('location') or {}).get('name', ''), day(j.get('published_date')), j.get('url')) for j in d], None)


def r_recruitee(h):
    d = jget(f'https://{h}/api/offers/')
    if d is None:
        raise Failed('no such board')
    return done([J(j.get('title'), j.get('location'), day(j.get('published_at')), j.get('careers_url'),
                   text((j.get('description') or '') + (j.get('requirements') or ''))) for j in d.get('offers', [])], None)


def r_pinpoint(s):
    d = jget(f'https://{s}.pinpointhq.com/postings.json')
    if d is None:
        raise Failed('no such board')
    return done([J(j['title'], (j.get('location') or {}).get('name', ''), '', f"https://{s}.pinpointhq.com{j.get('path', '')}",
                   text(' '.join(str(j.get(k) or '') for k in ('description', 'key_responsibilities', 'skills_knowledge_expertise'))))
                 for j in d.get('data', [])], None)


def r_bamboo(s):
    d = jget(f'https://{s}.bamboohr.com/careers/list')
    if d is None:
        raise Failed('no such board')
    return done([J(j.get('jobOpeningName'), ', '.join(x for x in ((j.get('location') or {}).get('city'), (j.get('location') or {}).get('state')) if x)
                   + ('; Remote' if j.get('isRemote') else ''), '', f"https://{s}.bamboohr.com/careers/{j['id']}") for j in d.get('result', [])], None)


def r_rip(s):
    d = jget(f'https://api.rippling.com/platform/api/ats/v1/board/{s}/jobs')
    if not isinstance(d, list):
        raise Failed('no such board')
    return done([J(j.get('name'), (j.get('workLocation') or {}).get('label', ''), '', j.get('url')) for j in d], None)


# ---- paged ----
def r_sr(s):
    def page(off, n):
        d = jget(f'https://api.smartrecruiters.com/v1/companies/{s}/postings?limit=100&offset={off}') or {}
        return [J(j['name'], ', '.join(x for x in ((j.get('location') or {}).get(k) for k in ('city', 'region', 'country')) if x)
                  + ('; Remote' if (j.get('location') or {}).get('remote') else ''),
                  day(j.get('releasedDate')), f"https://jobs.smartrecruiters.com/{s}/{j['id']}") for j in d.get('content', [])], d.get('totalFound', 0)
    out, total, why = paged(page, 100)
    return done(out, total, why)


def r_comeet(s):
    t = fetch(f'https://www.comeet.com/jobs/{s}')
    m = re.search(r'COMPANY_POSITIONS_DATA = (?=\[)', t or '')
    if not m:
        raise Failed('no job data in the page')
    return done([J(j.get('name'), ', '.join(x for x in ((j.get('location') or {}).get(k) for k in ('city', 'state', 'country')) if x), day(j.get('time_updated')),
                   j.get('url_comeet_hosted_page') or j.get('url_active_page'),
                   text(' '.join(f"{x.get('name')}: {x.get('value')}" for x in ((j.get('custom_fields') or {}).get('details') or []) if isinstance(x, dict))))
                 for j in balanced(t, m.end())], None)


def r_wk(s):
    """The feed Workable offers for a company's own site: every job and its description in one request. The paged API
    behind the careers page takes ten jobs at a time and locked us out for 18 hours on 2026-12-23."""
    d = jget(f'https://apply.workable.com/api/v1/widget/accounts/{s}?details=true')
    if d is None:
        raise Failed('no such board')
    return done([J(j['title'], '; '.join(', '.join(x for x in (l.get('city'), l.get('region') or l.get('state'), l.get('country')) if x) for l in j.get('locations') or [j])
                   + ('; Remote' if j.get('telecommuting') else ''), day(j.get('published_on')), f"https://apply.workable.com/{s}/j/{j['shortcode']}/",
                   text(j.get('description'))) for j in d['jobs']], None)


US_CA = re.compile(r'(united states( of america)?|usa?|u\.s\.a?\.?|canada)$', re.I)  # country names in a Workday location filter
WORDS = ('new grad', 'university', 'early career', 'college graduate', 'entry level', 'graduate', '2027', 'associate', 'junior',
         'software engineer', 'software developer', 'engineer', 'developer', 'machine learning', 'AI', 'data engineer',
         'full stack', 'backend', 'platform', 'technical staff', 'programmer')


def split_wd(base, tenant, site, reader, facets):
    """A Workday board with over 2,000 postings, read in groups (by state, job family, ...) that are each small enough."""
    leaves = []

    def groups(fs, name=None):
        """{parameter: {value id: count}} for every filter the board offers, nested ones included."""
        out = {}
        for f in fs or []:
            param = f.get('facetParameter') or name
            for v in f.get('values') or []:
                if v.get('values') or v.get('facetParameter'):
                    for p, c in groups([v], param).items():
                        out.setdefault(p, {}).update(c)
                elif v.get('id') and param != 'distance':
                    out.setdefault(param, {})[v['id']] = v.get('count') or 0
        return out

    def read(facets, depth):
        d = jget(f'{base}/wday/cxs/{tenant}/{site}/jobs', {'appliedFacets': facets, 'limit': 20, 'offset': 0, 'searchText': ''}) or {}
        total = d.get('total') or 0
        if total != 2000:
            out, t, why = paged(reader('', facets), 20)
            leaves.append((len(uniq(out)) >= (t or 0) - (t or 0) // 100, t or 0, why))
            return out
        found = {p: c for p, c in groups(d.get('facets')).items() if p not in facets and len(c) > 1}
        size = max([sum(c.values()) for p, c in found.items() if p in ('timeType', 'workerSubType')] + [total])
        found = {p: c for p, c in found.items() if sum(c.values()) >= size * 0.99 and max(c.values()) < size}
        if not found or depth > 5:
            leaves.append((False, size, f'{size} postings that no filter splits'))
            return paged(reader('', facets), 20)[0]
        # the filter that leaves the fewest postings in groups still too big, then the one with the fewest groups
        param, counts = min(found.items(), key=lambda x: (sum(n for n in x[1].values() if n >= 1900), len(x[1])))
        bins = []  # small values are asked for together: one request can name many
        for v, n in sorted(counts.items(), key=lambda x: -x[1]):
            b = next((b for b in bins if b[0] + n < 1900 and len(b[1]) < 150), None)
            if b is None:
                bins.append(b := [0, []])
            b[0] += n
            b[1].append(v)
        return [j for _, ids in bins for j in read({**facets, param: ids}, depth + 1)]
    out = uniq(read(facets, 0))
    bad = [f'{why or "short"} ({t})' for ok, t, why in leaves if not ok]
    return Read(out, None, not bad, f'read {len(out)} in {len(leaves)} groups' + (f'; {len(bad)} incomplete: ' + '; '.join(bad[:3]) if bad else ''))


def r_wd(s):
    tenant, pod, site = s.split('/')
    base = f'https://{tenant.replace("_", "-")}.{pod}.myworkdayjobs.com'  # osv_rubicon lives at osv-rubicon

    def reader(q='', facets=None):
        def page(off, n):
            d = jget(f'{base}/wday/cxs/{tenant}/{site}/jobs', {'appliedFacets': facets or {}, 'limit': 20, 'offset': off, 'searchText': q})
            if d is None:
                raise Failed('no such board')
            return [J(j.get('title'), j.get('locationsText'), ago(j.get('postedOn')), f"{base}/{site}{j.get('externalPath', '')}")
                    for j in d.get('jobPostings', []) if j.get('title')], d.get('total') or 0
        return page

    # Workday stops answering past 2,000 results, so a bigger board is narrowed to the US and Canada, then searched.
    first = reader()(0, 0)
    total = first[1]
    if total < 2000 or DEEP and total != 2000:  # exactly 2,000 is the cut-off; some sites count and answer past it
        return whole(reader(), 20, first=first)  # with slack: postings shift between pages while a live board is read
    d = jget(f'{base}/wday/cxs/{tenant}/{site}/jobs', {'appliedFacets': {}, 'limit': 1, 'offset': 0, 'searchText': ''})
    fac = None

    def walk(fs):
        nonlocal fac
        for f in fs or []:
            vals = f.get('values') or []
            ids = [v.get('id') for v in vals if v.get('id') and US_CA.match(str(v.get('descriptor')).strip())]
            if ids and not fac:
                fac = {f['facetParameter']: ids}
            walk([v for v in vals if v.get('values')])
    walk(d.get('facets'))
    if fac:
        _, t = reader('', fac)(0, 0)
        if t < 2000:
            out, t, why = paged(reader('', fac), 20)
            return done(out, t, 'US and Canada' + (f'; {why}' if why else ''), slack=t // 100)
    if DEEP:
        return split_wd(base, tenant, site, reader, fac or {})
    out = []
    for q in WORDS:
        # results come best match first, so the tail of a retail giant's "engineer" search isn't worth 100 pages
        out += paged(reader(q, fac), 20, 50 if q.startswith(('software', '2027', 'new grad')) else 15)[0]
    out = uniq(out)
    return Read(out, total, False, f'searched only: {len(out)} found with {len(WORDS)} searches; the board has {total}')


def r_oracle(s):
    host, site = s.rsplit('/', 1)

    def page(off, n, q='', pick='', way='DESC'):
        d = jget(f'https://{host}/hcmRestApi/resources/latest/recruitingCEJobRequisitions?onlyData=true&expand=requisitionList.secondaryLocations'
                 f'&finder=findReqs;siteNumber={site},limit=50,offset={off},keyword={urllib.parse.quote(q)},sortBy=POSTING_DATES_{way}{pick}')
        if not d or not d.get('items'):
            raise Failed('no such board')
        it = d['items'][0]
        return [J(r['Title'], '; '.join([r.get('PrimaryLocation') or ''] + [x.get('Name') or '' for x in r.get('secondaryLocations') or []]),
                  day(r.get('PostedDate')), f'https://{host}/hcmUI/CandidateExperience/en/sites/{site}/job/{r["Id"]}')
                for r in it.get('requisitionList', [])], it.get('TotalJobsCount') or 0
    first = page(0, 0)
    total = first[1]
    if DEEP and total > 10000:  # it answers up to 10,000 per question: newest first, oldest first, and by its ten biggest categories
        d = jget(f'https://{host}/hcmRestApi/resources/latest/recruitingCEJobRequisitions?onlyData=true&expand=categoriesFacet,titlesFacet'
                 f'&finder=findReqs;siteNumber={site},facetsList=CATEGORIES%3BTITLES,limit=1,offset=0')['items'][0]
        picks = [('', total)] + [(f',selected{k}Facet={v["Id"]}', v['TotalCount']) for k in ('Categories', 'Titles') for v in d.get(f'{k.lower()}Facet') or []]
        out, short = [], 0
        for pick, n in sorted(picks, key=lambda x: x[1]):
            for way in ('DESC', 'ASC') if n > 10000 else ('DESC',):
                def one(off, i):
                    jobs, t = page(off, i, '', pick, way)
                    return jobs, min(t, 10000)
                got, _, why = paged(one, 50)
                out, short = uniq(out + got), short + bool(why)
            if len(out) >= total:
                break
        return done(out, total, f'{short} questions incomplete' if short else '', slack=total // 100)
    if DEEP or total <= PAGES * 50:
        return whole(page, 50, first=first)
    out = []
    for q in WORDS:
        out += paged(lambda o, n: page(o, n, q), 50, 20 if q.startswith(('software', '2027', 'new grad')) else 6)[0]
    out = uniq(out)
    return Read(out, total, False, f'searched only: {len(out)} found with {len(WORDS)} searches; the board has {total}')


def r_eightfold(s):
    host, domain = s.split('/')

    def v1(loc):
        def page(off, n):
            pace('eightfold')
            d = jget(f'https://{host}/api/pcsx/search?domain={domain}&query=&location={urllib.parse.quote(loc)}&start={off}&sort_by=timestamp')
            d = (d or {}).get('data')
            if not isinstance(d, dict):
                raise Failed('no job data in the answer')
            return [J(p['name'], '; '.join(p.get('locations') or p.get('standardizedLocations') or []), day(p.get('postedTs') or p.get('creationTs')),
                      f"https://{host}{p.get('positionUrl', '')}") for p in d.get('positions', [])], d.get('count')
        return page

    def v2(off, n):  # sites on Eightfold's older version (Netflix)
        pace('eightfold')
        d = jget(f'https://{host}/api/apply/v2/jobs?domain={domain}&start={off}&num=10&sort_by=new') or {}
        return [J(p['name'], '; '.join(p.get('locations') or [p.get('location') or '']), day(p.get('t_create')),
                  p.get('canonicalPositionUrl') or f"https://{host}/careers/job/{p['id']}") for p in d.get('positions', [])], d.get('count')
    try:
        first = v1('United States')(0, 0)
    except Failed:
        return whole(v2, None, 400)
    a, ta, wa = paged(v1('United States'), None, 400, first)
    b, tb, wb = paged(v1('Canada'), None, 100)
    # a job open in both countries is in both counts, so each country is checked by itself
    r = [done(x, t, w, slack=(t or 0) // 100) for x, t, w in ((a, ta, wa), (b, tb, wb))]
    return Read(uniq(a + b), None, all(x.full for x in r), f'United States: {r[0].note}; Canada: {r[1].note}')


def r_amazon(_=''):
    """Tens of thousands of postings and at most 10,000 per search: read the software and ML job categories in full."""
    out, total, why = [], 0, []
    for country in ('USA', 'CAN'):
        for cat in ('software-development', 'machine-learning-science', 'solutions-architect', 'systems-quality-security-engineering',
                    'operations-it-support-engineering', 'data-science', 'research-science'):
            def page(off, n):
                d = jget(f'https://www.amazon.jobs/en/search.json?category%5B%5D={cat}&normalized_country_code%5B%5D={country}'
                         f'&result_limit=100&offset={off}&sort=recent') or {}
                return [J(j['title'], j.get('normalized_location'), day(j.get('posted_date')), 'https://www.amazon.jobs' + j['job_path'],
                          text(' '.join(j.get(k) or '' for k in ('basic_qualifications', 'preferred_qualifications', 'description'))))
                        for j in d.get('jobs', [])], d.get('hits') or 0
            o, t, w = paged(page, 100, 100)
            out, total = out + o, total + (t or 0)
            why += [w] if w else []
    return done(out, total, 'software, ML, data and systems categories, US and Canada' + ''.join('; ' + w for w in why), slack=total // 100)


def links(t, pat):
    """(path, title) of each job link matching pat, first text wins."""
    out = {}
    for m in re.finditer(r'<a\b[^>]*href="(' + pat + r')"[^>]*>(.*?)</a>', t, re.S):
        title = text(m.group(2))
        if title and m.group(1) not in out:
            out[m.group(1)] = (title, m.end())
    return out


def near(t, pos, pat, span=900):
    m = re.search(pat, t[pos:pos + span], re.S)
    return text(m.group(1)) if m else ''


def r_atj(s):
    t = fetch(f'https://{s}.applytojob.com/apply')
    if t is None:
        raise Failed('no such board')
    return done([J(a, near(t, p, r'fa-map-marker[^>]*></i>(.*?)</li>'), '', u if u.startswith('http') else f'https://{s}.applytojob.com{u}')
                 for u, (a, p) in links(t, r'(?:https://[\w-]+\.applytojob\.com)?/apply/\w{6,}/[^"]+').items()], None)


def r_jv(s):
    def page(off, n):
        t = fetch(f'https://jobs.jobvite.com/{s}/search?p={n}')
        if t is None:
            raise Failed('no such board')
        m = re.search(r'\d+-\d+ of (\d+)', text(near(t, 0, r'jv-pagination-text">(.*?)</div>', len(t))))
        out = [J(a, near(t, p, r'jv-job-list-location">(.*?)</td>'), '', 'https://jobs.jobvite.com' + u)
               for u, (a, p) in links(t, r'/[\w-]+/job/\w+[^"]*').items()]
        return out, int(m[1]) if m else len(out)
    out, t, why = paged(page, 50)
    return done(out, t, why)


def r_tb(h):
    def page(off, n, pick=''):
        d = jget(f'https://{h}/search-jobs/results?CurrentPage={n + 1}&RecordsPerPage=100&SearchResultsModuleName=Search+Results&SearchType=5'
                 '&SortCriteria=0&SortDirection=1' + pick, headers={'X-Requested-With': 'XMLHttpRequest'})
        t = (d or {}).get('results') or ''
        m = re.search(r'data-total-job-results="(\d+)"', t) or re.search(r'data-total-results="(\d+)"', t)
        if not m:
            raise Failed('no results in the answer')
        return [J(re.split(r'\s{2,}', a)[0], near(t, p - 400, r'class="[^"]*location[^"]*"[^>]*>(.*?)</', 1300), '', f'https://{h}{u}')
                for u, (a, p) in links(t, r'/(?:[\w-]+/)?job/[^"]+').items()], int(m[1])
    first = page(0, 0) if DEEP else None
    if first and (total := first[1]) > 10000:  # it stops at 10,000: read it state by state, or by whichever filter covers it all
        d = jget(f'https://{h}/search-jobs/results?CurrentPage=1&RecordsPerPage=10&SearchFiltersModuleName=Search+Filters&SearchType=5', headers={'X-Requested-With': 'XMLHttpRequest'})
        kinds = collections.defaultdict(dict)
        for kind, i, n in re.findall(r'data-facet-type="(\d+)" data-id="([^"]+)" data-count="(\d+)"', (d or {}).get('filters') or ''):
            kinds[kind][i] = int(n)
        fit = [(len(v), k) for k, v in kinds.items() if sum(v.values()) >= total * 0.99 and max(v.values()) <= 10000]
        if fit:
            k, out, why = min(fit)[1], [], ''
            for i, n in kinds[k].items():
                pick = f'&FacetFilters%5B0%5D.ID={urllib.parse.quote(i)}&FacetFilters%5B0%5D.FacetType={k}&FacetFilters%5B0%5D.Count={n}&FacetFilters%5B0%5D.IsApplied=true'
                got, _, w = paged(lambda off, p: page(off, p, pick), 100)
                out, why = out + got, why or w
            return done(out, total, why, slack=total // 100)
    return whole(page, 100, 100, first)


def r_sf(h):
    def page(off, n, q=''):
        t = fetch(f'https://{h}/search/?q={urllib.parse.quote_plus(q)}&sortColumn=referencedate&sortDirection=desc&startrow={off}')
        if t is None:
            raise Failed('no such board')
        m = re.search(r'class="paginationLabel"[^>]*>(.*?)</span>', t, re.S)
        m = re.search(r'of\s+([\d,]+)', text(m[1])) if m else None
        out = [J(a, near(t, p, r'class="jobLocation"[^>]*>(.*?)</span>', 2500), day(near(t, p, r'class="jobDate[^"]*"[^>]*>(.*?)</span>', 2500)), f'https://{h}{u}')
               for u, (a, p) in links(t, r'/(?:[\w-]+/)?job/[^"]+').items()]
        if not m and not out and 'data-row' not in t and 'jobTitle' not in t and not n:
            raise Failed('the page has no job list')
        return out, int(m[1].replace(',', '')) if m else (len(out) if not n and len(out) < 10 else None)
    first, total = page(0, 0)
    if (total or 0) > 3000 and not DEEP:  # EY lists 10,000: search it by the words our jobs use
        out = list(first)
        words = ('software', 'developer', 'machine learning', 'data engineer', 'AI engineer', 'full stack', 'cloud engineer', '2027', 'new grad', 'entry level')
        for w in words:
            o, _, _ = paged(lambda off, n: page(off, n, w), None, 24)
            out += o
        out = uniq(out)
        return Read(out, total, False, f'searched only: {len(out)} found with {len(words)} searches; the board has {total}')
    return whole(page, None, first=(first, total))


def r_avt(s):
    h, _, portal = s.partition('/')
    base, seen, out = f'https://{h}/{portal or "careers"}', set(), []
    for n in range(10 ** 6 if DEEP else PAGES):
        try:
            t = fetch(f'{base}/SearchJobs/?jobRecordsPerPage=50&jobOffset={len(out)}')
        except Failed as e:
            if not n:
                raise
            return Read(out, None, False, f'read {len(out)}, then page {n + 1} failed: {e}')
        if t is None:
            raise Failed('no such board')
        new = [(u, a, p) for u, (a, p) in links(t, r'(?:https://[\w.-]+)?/[^"]*JobDetail/[^"]+').items() if u not in seen]
        if not new:
            break
        seen |= {u for u, _, _ in new}
        out += [J(a, near(t, p, r'(?:list-item-location|class="[^"]*location[^"]*")[^>]*>(.*?)</', 1200), '', u if u.startswith('http') else f'https://{h}{u}') for u, a, p in new]
    else:
        return Read(out, None, False, f'read {len(out)}, stopped after {PAGES} pages')
    if not out:
        raise Failed('the page has no job list')
    return done(out, None)


def r_hd(s):
    def page(off, n):
        t = fetch(f'https://{s.rstrip("/")}/?page={n + 1}')
        if t is None:
            raise Failed('no such board')
        m = re.search(r'data-results="(\d+)"', t)
        host = s.split('/')[0]
        out = [J(a, near(t, p, r'(?:job-meta|location|list-inline)[^>]*>(.*?)</(?:ul|li|div)>', 2600), '', f'https://{host}{u}')
               for u, (a, p) in links(t, r'/[^"]*jobs/\w+/[\w%.-]+/').items()]
        if not out and not n:
            raise Failed('the page has no job list')
        return out, int(m[1]) if m else None
    return whole(page, None, 200)


def balanced(t, i):
    """The JSON value starting at t[i]."""
    return json.JSONDecoder().raw_decode(t[i:])[0]


def r_ph(s):
    host = s.split('/')[0]

    def page(off, n, q=''):
        t = fetch(f'https://{s.rstrip("/")}?from={off}&s=1' + ('&sortBy=Most%20recent' if DEEP else '') + (f'&keywords={urllib.parse.quote(q)}' if q else ''))
        i = (t or '').find('"eagerLoadRefineSearch":')
        if i < 0:
            raise Failed('no job data in the page')
        d = balanced(t, i + len('"eagerLoadRefineSearch":'))
        base = f'https://{s.rsplit("/", 1)[0]}/job/'
        return [J(j.get('title'), '; '.join(j.get('multi_location') or [j.get('cityStateCountry') or j.get('location') or '']), day(j.get('postedDate')),
                  base + str(j.get('jobSeqNo') or j.get('jobId'))) for j in (d.get('data') or {}).get('jobs', [])], d.get('totalHits') or 0
    first = page(0, 0)
    total = first[1]
    if DEEP or total <= 1500:
        return whole(page, None, first=first)
    out = []
    for q in ('software engineer', 'developer', 'new grad', 'entry level', 'associate engineer', 'machine learning', 'data engineer', 'AI engineer', '2027'):
        out += paged(lambda o, n: page(o, n, q), None, 30)[0]
    out = uniq(out)
    return Read(out, total, False, f'searched only: {len(out)} found; the board has {total}')


def r_apple(_=''):
    def reader(loc):
        def page(off, n):
            t = fetch(f'https://jobs.apple.com/en-us/search?location={loc}&sort=newest&page={n + 1}') or ''
            m = re.search(r'__staticRouterHydrationData = JSON\.parse\(("(?:[^"\\]|\\.)*")\)', t)
            if not m:
                raise Failed('no job data in the page')
            d = json.loads(json.loads(m[1]))['loaderData']
            d = next((v for v in d.values() if isinstance(v, dict) and 'searchResults' in v), None)
            if d is None:
                raise Failed('no search results in the page')
            # one entry per job and city: the entry's id goes in the link so that pages are counted the way Apple counts
            return [J(j['postingTitle'], '; '.join(', '.join(x for x in (l.get('city') or l.get('name'), l.get('stateProvince'), l.get('countryName')) if x)
                                                   for l in j.get('locations') or []), day(j.get('postDateInGMT') or j.get('postingDate')),
                      f"https://jobs.apple.com/en-us/details/{j['positionId']}/{j.get('transformedPostingTitle', '')}#{j['id']}") for j in d['searchResults']], d.get('totalRecords') or 0
        return page
    # Every team is read: a team code Apple doesn't know is ignored without a word, so a team filter can't be trusted.
    out, parts = [], []
    for loc in ('united-states-USA', 'canada-CANC'):
        o, t, w = paged(reader(loc), None, 400)
        parts.append(done(o, t, w, slack=(t or 0) // 100))
        out += [{**j, 'url': j['url'].partition('#')[0]} for j in o]
    out = uniq(out)
    return Read(out, None, all(p.full for p in parts), f'{len(out)} jobs; entries per city: ' + '; '.join(p.note for p in parts))


def r_google(_=''):
    def reader(loc, lvl):
        def page(off, n):
            t = fetch(f'https://www.google.com/about/careers/applications/jobs/results/?location={urllib.parse.quote(loc)}&target_level={lvl}&sort_by=date&page={n + 1}') or ''
            m = re.search(r"key: 'ds:1', hash: '\d+', data:", t)
            if not m:
                raise Failed('no job data in the page')
            d = balanced(t, m.end())
            out = []
            for j in d[0] or []:
                body = text(' '.join(x[1] for x in j[3:] if isinstance(x, list) and len(x) > 1 and isinstance(x[1], str)))
                locs = next((x for x in j if isinstance(x, list) and x and isinstance(x[0], list) and isinstance(x[0][0], str)), [])
                slug = re.sub(r'[^a-z0-9]+', '-', j[1].lower()).strip('-')
                out.append(J(j[1], '; '.join(l[0] for l in locs), '', f'https://www.google.com/about/careers/applications/jobs/results/{j[0]}-{slug}', body))
            return out, d[2] if len(d) > 2 and isinstance(d[2], int) else None
        return page
    out, total, why = [], 0, []
    for loc in ('United States', 'Canada'):
        for lvl in ('EARLY', 'INTERN_AND_APPRENTICE'):
            o, t, w = paged(reader(loc, lvl), None, 80)
            out, total = out + o, total + (t or 0)
            why += [w] if w else []
    return done(out, total, 'Early and apprentice levels, US and Canada' + ''.join('; ' + w for w in why), slack=total // 100)


def r_ibm(_=''):
    def reader(country):
        def page(off, n):
            d = jget('https://www-api.ibm.com/search/api/v2', {
                'appId': 'careers', 'scopes': ['careers2'], 'query': {'bool': {'must': []}},
                'post_filter': {'term': {'field_keyword_05': country}}, 'size': 100, 'from': off, 'sort': [{'dcdate': 'desc'}], 'lang': 'zz',
                'localeSelector': {}, 'sm': {'query': '', 'lang': 'zz'},
                '_source': ['title', 'url', 'dcdate', 'description', 'field_keyword_18', 'field_keyword_19']})
            h = (d or {}).get('hits') or {}
            return [J(x['_source']['title'], (x['_source'].get('field_keyword_19') or '') + f', {country}', day(x['_source'].get('dcdate')), x['_source']['url'])
                    | {'label': x['_source'].get('field_keyword_18') or '', 'about': text(x['_source'].get('description'))} for x in h.get('hits', [])], (h.get('total') or {}).get('value', 0)
        return page
    a, ta, wa = paged(reader('United States'), 100, 50)
    b, tb, wb = paged(reader('Canada'), 100, 20)
    return done(a + b, (ta or 0) + (tb or 0), 'US and Canada' + ''.join(f'; {w}' for w in (wa, wb) if w), slack=10)


def r_tiktok(_=''):
    def page(off, n):
        d = jget('https://api.lifeattiktok.com/api/v1/public/supplier/search/job/posts',
                 {'recruitment_id_list': [], 'job_category_id_list': [], 'subject_id_list': [], 'location_code_list': [], 'keyword': '', 'limit': 100, 'offset': off},
                 headers={'website-path': 'tiktok'})
        d = (d or {}).get('data') or {}

        def place(c):
            out = []
            while c:
                out.append(c.get('en_name') or '')
                c = c.get('parent')
            return ', '.join(x for x in out if x)
        return [J(j['title'], place(j.get('city_info')), '', f"https://lifeattiktok.com/search/{j['id']}",
                  text((j.get('description') or '') + ' ' + (j.get('requirement') or ''))) for j in d.get('job_post_list') or []], d.get('count') or 0
    return whole(page, 100)


READERS = {'gh': r_gh, 'lever': r_lever, 'levereu': lambda s: r_lever(s, 'api.eu.lever.co'), 'ashby': r_ashby, 'gem': r_gem, 'breezy': r_breezy,
           'recruitee': r_recruitee, 'pinpoint': r_pinpoint, 'bamboo': r_bamboo, 'rip': r_rip, 'sr': r_sr, 'wk': r_wk, 'comeet': r_comeet, 'wd': r_wd,
           'oracle': r_oracle, 'eightfold': r_eightfold, 'amazon': r_amazon, 'atj': r_atj, 'jv': r_jv, 'tb': r_tb, 'sf': r_sf, 'avt': r_avt,
           'hd': r_hd, 'ph': r_ph, 'apple': r_apple, 'google': r_google, 'ibm': r_ibm, 'tiktok': r_tiktok}


def read(spec):
    kind, _, rest = spec.partition(':')
    try:
        return READERS[kind](rest)
    except Failed:
        raise
    except Exception as e:  # a changed page format is a failed read, never an empty board
        raise Failed(f'{type(e).__name__}: {str(e)[:100]}')


def page_posting(url):
    """One posting from its public page's schema.org JobPosting data: dict(title, text, date, ends, locations);
    'missing' for 404/410; None when the page has no such data."""
    t = fetch(url, tries=3)
    if t is None:
        return 'missing'
    for m in re.finditer(r'<script[^>]*application/ld\+json[^>]*>(.*?)</script>', t, re.S):
        try:
            d = json.loads(m[1].strip(), strict=False)
        except ValueError:
            continue
        for x in (d if isinstance(d, list) else d.get('@graph', [d]) if isinstance(d, dict) else []):
            if isinstance(x, dict) and x.get('@type') == 'JobPosting' and x.get('title'):
                ls = x.get('jobLocation') or []
                locs = []
                for l in ls if isinstance(ls, list) else [ls]:
                    a = l.get('address') if isinstance(l, dict) else None
                    if isinstance(a, dict):
                        c = a.get('addressCountry')
                        locs.append(', '.join(str(v) for v in (a.get('addressLocality'), a.get('addressRegion'), c.get('name') if isinstance(c, dict) else c) if v))
                if x.get('jobLocationType') == 'TELECOMMUTE':
                    locs.append('Remote')
                return {'title': text(x['title']), 'text': text(' '.join(str(x.get(k) or '') for k in ('description', 'qualifications', 'experienceRequirements', 'responsibilities'))),
                        'date': day(x.get('datePosted')), 'ends': day(x.get('validThrough')), 'locations': list(dict.fromkeys(locs))}
    m = re.search(r'__staticRouterHydrationData = JSON\.parse\(("(?:[^"\\]|\\.)*")\)', t)
    if m:  # Apple
        for v in json.loads(json.loads(m[1]))['loaderData'].values():
            j = v.get('jobsData') if isinstance(v, dict) else None
            if j:
                lv = ' to '.join(x for x in (j.get('lowJobTitle'), j.get('highJobTitle')) if x)
                return {'title': j['postingTitle'], 'date': day(j.get('postDateInGMT')), 'ends': '',
                        'text': text(f"{j.get('jobSummary')} {j.get('description')} Responsibilities: {j.get('responsibilities')} Minimum qualifications: {j.get('minimumQualifications')} "
                                     f"Preferred qualifications: {j.get('preferredQualifications')} Internal level: {lv}."),
                        'locations': [', '.join(x for x in (l.get('city') or l.get('name'), l.get('stateProvince'), l.get('countryName')) if x) for l in j.get('locations') or []]}
        return None
    body = re.sub(r'(?s)<(script|style|nav|header|footer|noscript)\b.*?</\1>', ' ', t)
    if re.search(r'(?:job|position)[^.]{0,60} (?:is )?no longer available', text(body)[:1500], re.I):
        return 'missing'
    ti = re.search(r'<h1[^>]*>(.*?)</h1>', body, re.S) or re.search(r'<h2[^>]*jv-header[^>]*>(.*?)</h2>', body, re.S)
    body = text(body)
    if ti and len(body) > 1200 and re.search(r'qualif|requirement|experience', body, re.I) and re.search(r'\bapply\b', body, re.I) \
            and not re.search(r'no longer (?:available|accepting|active)|position has been filled|job not found', body, re.I):
        return {'title': text(ti[1]), 'text': body, 'date': '', 'ends': '', 'locations': []}
    return None


if __name__ == '__main__':
    import sys
    for sp in sys.argv[1:]:
        t0 = time.time()
        try:
            r = read(sp)
            print(f'{sp}: {r.note}; full={r.full}; {time.time() - t0:.0f}s; e.g. {[(j["title"][:45], j["loc"][:40], j["date"], j["url"][:90], len(j.get("text", ""))) for j in r.jobs[:2]]}')
        except Failed as e:
            print(f'{sp}: {type(e).__name__}: {e}; {time.time() - t0:.0f}s')
