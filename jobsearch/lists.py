"""Public job lists that cover many companies: Built In, Handshake, Jobright (behind newgrad-jobs.com) and the GitHub new-grad lists.

Each shows only part of what is open, so a read is never "full" and a job missing from one is never closed for that: its own page says so.
A company's own board always wins: collect.from_list leaves out what that board already covers."""
import datetime as dt
import html
import json
import re
import urllib.error
import urllib.request

from . import boardread, common, paths
from .boardread import Blocked, Failed, J, ago, day, text

SITES = {'builtin': ('Built In', 'https://builtin.com/jobs/dev-engineering/entry-level'),
         'handshake': ('Handshake', 'https://joinhandshake.com/find-jobs/'),
         'school': ('Handshake, signed in', 'https://app.joinhandshake.com/job-search'),
         'jobright': ('newgrad-jobs.com', 'https://www.newgrad-jobs.com/'),
         'github': ('GitHub new-grad lists', 'https://github.com/SimplifyJobs/New-Grad-Positions')}
LEAD = 'https://jobright.ai/'  # its robots.txt keeps Claude off its job pages, so these are only leads: an agent finds the employer's posting
WEEK = 7  # days: only jobs posted this recently are taken from a list. His rule, for all of them
boardread.PACE.update(builtin=2.0, handshake=0.6, jobright=3.0, shortlink=0.5)


def since():
    return (dt.date.today() - dt.timedelta(WEEK)).isoformat()


def recent(j):
    """Posted in the last week. "On or before" a day in the week is a repost: its first day isn't shown, and it counts by the repost."""
    return j['date'][-10:] >= since()  # a job without a date doesn't pass


def is_list(spec):
    return (spec or '').partition(':')[0] in SITES


def name(spec):
    return SITES[spec.partition(':')[0]][0]


def get(system, url):
    boardread.pace(system)
    return boardread.fetch(url)


def job_data(page):
    """The schema.org JobPosting on a page, or None."""
    for m in re.finditer(r'<script[^>]*application/ld(?:\+|&#x2B;)json[^>]*>(.*?)</script>', page or '', re.S):
        try:
            d = json.loads(m[1], strict=False)
        except ValueError:
            continue
        for x in d if isinstance(d, list) else d.get('@graph', [d]):
            if isinstance(x, dict) and x.get('@type') == 'JobPosting' and x.get('title'):
                return x


def places_of(d):
    out, ls = [], d.get('jobLocation') or []
    for l in ls if isinstance(ls, list) else [ls]:
        a = (l.get('address') if isinstance(l, dict) else None) or {}
        c = a.get('addressCountry')
        out.append(', '.join(str(v) for v in (a.get('addressLocality'), a.get('addressRegion'), c.get('name') if isinstance(c, dict) else c) if v))
    if d.get('jobLocationType') == 'TELECOMMUTE':
        out.append('Remote')
    return '; '.join(dict.fromkeys(x for x in out if x))


def posting(url):
    """(text, extra) of a Built In or Handshake posting; ('closed', {}) when it is gone, or past its last day on Handshake."""
    page = get('builtin' if 'builtin.com' in url else 'handshake', url)
    if page is None:
        return 'closed', {}
    d = job_data(page)
    if not d:
        return None, {}
    ends = '' if 'builtin.com' in url else day(d.get('validThrough'))  # Built In puts 30 days after posting on every job
    if ends and ends < dt.date.today().isoformat():
        return 'closed', {}
    return text(d.get('description')), {'loc': places_of(d), 'ends': ends, 'posted': day(d.get('datePosted'))}


# ---- Built In ----
def when(s, today=None):
    """"6 Days Ago" as a date. A repost, or an age in months, is only a bound."""
    today, s = today or dt.date.today(), re.sub(r'\b(?:An?|One)\b', '1', s or '')
    if re.search(r'(?:Minute|Hour)s? Ago|Just', s):
        d = today.isoformat()
    elif m := re.search(r'(\d+) Months? Ago', s):
        return 'on or before ' + (today - dt.timedelta(30 * int(m[1]))).isoformat()
    else:
        d = ago(s, today)
    return 'on or before ' + d if d and 'Reposted' in s and not d.startswith('on or') else d


def cards(page):
    out = []
    for c in re.split(r'(?=<div id="job-card-\d)', page)[1:]:
        def part(p):
            return (re.search(p, c, re.S) or ('', ''))[1]
        link, title = part(r'<a href="(/job/[^"]+)"[^>]*data-id="job-card-title"'), part(r'data-id="job-card-title"[^>]*>(.*?)</a>')
        if not link or not title:
            continue
        spot = part(r'fa-location-dot.*?</div>\s*<div>(.*?)</div>')
        many = re.search(r'title="([^"]*)"', spot)  # several places are in the hint shown on hover
        loc = '; '.join(x for x in (text(p) for p in re.split(r'<br\s*/?>|</div>|</li>', html.unescape(many[1]))) if x) if many else ''
        if 'Remote' in part(r'fa-house-building.*?<span[^>]*>(.*?)</span>'):
            loc = '; '.join(x for x in (loc or text(spot), 'Remote') if x)
        out.append({**J(text(title), loc or text(spot), when(part(r'fa-clock[^>]*></i>([^<]+)')), 'https://builtin.com' + link),
                    'company': text(part(r'data-id="company-title"[^>]*>(.*?)</a>'))})
    return out


def builtin(known):
    out = {}
    for field in ('dev-engineering', 'data-analytics'):
        for n in range(1, 200):
            try:
                got = cards(get('builtin', f'https://builtin.com/jobs/{field}/entry-level?page={n}') or '')
            except Failed as e:
                if not out:
                    raise
                return list(out.values()), f'read {len(out)}{stopped(e)}'
            if n == 1 and not got:
                raise Failed('the page changed: no jobs found')
            fresh = [j for j in got if j['url'] not in out]
            out.update((j['url'], j) for j in fresh)
            if not fresh:
                break
    return list(out.values()), f'read {len(out)} entry-level jobs'


def stopped(e):
    return f'; {"blocked" if isinstance(e, Blocked) or "429" in str(e) else "stopped"}: {e}'


# ---- Handshake ----
HANDSHAKE = 'handshake:'
SCHOOL = 'school:'  # what Handshake shows him signed in: an agent reads that list in the browser
SIGNED_IN = 'https://app.joinhandshake.com/jobs/'  # a posting's link for someone signed in. No script may open it: signed out, it looks closed
PUBLIC = 'https://app.joinhandshake.com/public/jobs/'  # and for everyone, when it isn't only for his school
GIVE_UP = 15  # pages in a row that don't load


def number(url):
    return int((re.search(r'/jobs/(\d+)', url or '') or (0, 0))[1])


def on_page(n):
    return job_data(get('handshake', f'https://app.joinhandshake.com/public/jobs/{n}'))


def week_start(numbers):
    """Where the last week begins in the sorted numbers. They rise with the date, so about 18 pages settle it among 250,000."""
    low, high, bad = 0, len(numbers), 0

    def look(n):
        nonlocal bad
        try:
            return on_page(n)
        except Failed as e:
            bad += 1
            if isinstance(e, Blocked) or '429' in str(e) or bad == 5:
                raise
    while low < high:
        mid = at = (low + high) // 2
        while at < high and not (d := look(numbers[at])):  # this one just closed, or doesn't load: ask its neighbour
            at += 1
        if at == high or day(d.get('datePosted')) >= since():
            high = mid
        else:
            low = at + 1
    return low


def signed_in(j):
    """A job an agent saw while signed in: {id, company, title, loc, posted}."""
    return {**J(j['title'], j.get('loc') or '', j.get('posted') or '', f"{SIGNED_IN}{int(j['id'])}"), 'company': j['company']}


def handshake(known, size=200):
    """Its public file names every public posting by number only, so each new one of the last week is opened once, oldest first.
    Yields (jobs, note) every `size` pages: what is saved so far is safe, and a run that stops goes on from there."""
    index = get('handshake', 'https://joinhandshake.com/api/handshake-public-jobs.xml')
    open_now = set()
    for u in re.findall(r'<loc>([^<]+)', index or ''):
        open_now |= {int(n) for n in re.findall(r'/public/jobs/(\d+)', get('handshake', u) or '')}
    if not open_now:
        raise Failed('the public file lists no jobs')
    seen = {number(j['url']): j for j, _ in known.values()}
    todo = sorted(n for n in open_now if n > max(seen, default=0))
    todo = todo[week_start(todo):]
    out, opened, bad, note = [j for n, j in seen.items() if n in open_now], 0, 0, ''
    said = lambda: f'opened {opened:,} of {len(todo):,} new postings, {len(open_now):,} open in all{note}'
    for n in todo:
        try:
            d = on_page(n)
        except Failed as e:
            bad += 1
            if isinstance(e, Blocked) or '429' in str(e) or bad == GIVE_UP:
                note = stopped(e)
                break
            continue  # one page that doesn't load
        opened, bad = opened + 1, 0
        if d:
            out.append({**J(d['title'], places_of(d), day(d.get('datePosted')), f'{PUBLIC}{n}', text(d.get('description'))),
                        'company': text((d.get('hiringOrganization') or {}).get('name'))})
        if opened % size == 0:
            yield out, said()
            out = []
    if note and not opened:
        raise (Blocked if 'blocked' in note else Failed)(note[2:])
    yield out, said()


# ---- Jobright, the list inside newgrad-jobs.com ----
FIELDS = ('us/swe', 'us/ml_ai', 'us/data_engineer', 'us/cyber_security', 'us/engineering_development', 'ca/swe', 'ca/engineering_development')


def jobright(known):
    """The newest 50 of each field, which is all its page shows without calling an address its robots.txt closes."""
    out = {}
    for f in FIELDS:
        m = re.search(r'<script id="__NEXT_DATA__"[^>]*>(.*?)</script>', get('jobright', f'{LEAD}minisites-jobs/newgrad/{f}') or '', re.S)
        if not m:
            raise Failed('the page changed: no jobs found')
        for x in json.loads(m[1])['props']['pageProps'].get('initialJobs') or []:
            loc = '; '.join(p for p in (x.get('location'), 'Remote' if x.get('workModel') == 'Remote' else '') if p)
            url = x['applyUrl'].partition('?')[0]
            out[url] = {**J(x['title'], loc, day(x.get('postedDate')), url), 'company': x['company']}
    if not out:
        raise Failed('the page changed: no jobs found')
    return list(out.values()), f'read the newest {len(out)}'


# ---- GitHub ----
RAW = 'https://raw.githubusercontent.com/'
NOT_OURS = ('Hardware', 'Product', 'Product Management')


def final_link(url):
    """Where a short link leads, or '' when it can't be told."""
    boardread.pace('shortlink')

    class Stop(urllib.request.HTTPRedirectHandler):
        def redirect_request(self, *a):
            return None
    try:
        urllib.request.build_opener(Stop).open(urllib.request.Request(url, headers={'User-Agent': boardread.UA}), timeout=20)
    except urllib.error.HTTPError as e:
        return e.headers.get('Location') or ''
    except OSError:
        pass
    return ''


def clean_link(url):
    """The posting's own link: no marks that say who sent the visitor, and not its application form."""
    url = re.sub(r'(//(?:jobs\.(?:eu\.)?lever\.co|jobs\.ashbyhq\.com|apply\.workable\.com|[\w.-]+\.myworkdayjobs\.com)/[^?#]+?)/(?:apply|application)/?(?=$|[?#])', r'\1', url)
    base, mark, rest = url.partition('?')
    rest = '&'.join(p for p in rest.split('&') if not re.match(r'(?:utm_\w+|ref|source|src)=', p))
    return base + mark + rest if rest else base


def github(known, resolve=final_link):
    out, names = {}, set()

    def add(company, title, locs, date, url):
        out.setdefault(url, {**J(title, '; '.join(locs), date, url), 'company': company})
        names.add((common.norm(company), common.norm_title(title)))
    rows = json.loads(get('shortlink', RAW + 'SimplifyJobs/New-Grad-Positions/dev/.github/scripts/listings.json') or '[]')
    if not rows:
        raise Failed('the Simplify list is gone or moved')
    for x in rows:
        if x.get('active') and x.get('is_visible', True) and x.get('category') not in NOT_OURS and x.get('url'):
            add(x['company_name'], x['title'], x.get('locations') or [], day(x.get('date_posted')), clean_link(x['url']))
    row = re.compile(r'^\| (.*?) \| (.*?) \| (.*?) \| (?:.*? \| )?(.*?) \| (\d+)d \|$', re.M)
    for m in row.finditer(get('shortlink', RAW + 'speedyapply/2027-SWE-College-Jobs/main/NEW_GRAD_USA.md') or ''):
        link = re.search(r'href="(.*?)"', m[4])
        if link:
            add(text(m[1]), text(m[2]), [text(m[3])], (dt.date.today() - dt.timedelta(int(m[5]))).isoformat(), clean_link(html.unescape(link[1])))
    # this list hides its links behind a shortener, so only recent jobs the other two don't have are looked up, each once
    links, new, unknown = paths.load('short_links.json', {}), {}, 0
    for x in json.loads(get('shortlink', RAW + 'vanshb03/New-Grad-2027/dev/.github/scripts/listings.json') or '[]'):
        who = common.norm(x['company_name']), common.norm_title(x['title'])
        if not x.get('active') or not x.get('is_visible', True) or who in names or day(x.get('date_posted')) < since():
            continue
        url = links.get(x['url']) or resolve(x['url'])
        if url.startswith('http'):
            new[x['url']] = url
            add(x['company_name'], x['title'], x.get('locations') or [], day(x.get('date_posted')), clean_link(url))
        else:
            unknown += 1
    paths.save('short_links.json', {**links, **new})
    paths.save('public_lists.json', [(j['company'], j['title'], j['url']) for j in out.values() if common.is_role(j['title'])])  # `health` checks our boards against them
    return list(out.values()), f'read {len(out)}' + (f'; {unknown} short links led nowhere' if unknown else '')


def public_jobs():
    """Open jobs on the GitHub new-grad lists as `github` last read them: (company, title, url). An outside check on what we miss."""
    return paths.load('public_lists.json', [])


def last_week(jobs, note, known):
    """The jobs his one-week rule keeps, and the note with what it left out."""
    jobs = [j for j in jobs if j.get('company') and j['title']]
    saved = {j['url'] for j, _ in known.values()}  # these were recent when they were found
    keep = [j for j in jobs if j['url'] in saved or recent(j)]
    undated = sum(not j['date'] for j in jobs if j['url'] not in saved)
    return keep, f'{note}; {len(jobs) - len(keep)} left out as older than {WEEK} days' + (f', {undated} of them without a date' if undated else '')


def parts(spec, known):
    """(jobs, note), once for most lists and again and again for Handshake. Each job also names its company."""
    try:
        if spec == HANDSHAKE:
            for jobs, note in handshake(known):
                yield last_week(jobs, note, known)
        else:
            yield last_week(*{'builtin': builtin, 'jobright': jobright, 'github': github}[spec.partition(':')[0]](known), known)
    except Failed:
        raise
    except (ValueError, KeyError, TypeError, AttributeError) as e:
        raise Failed(f'the page changed: {type(e).__name__}: {str(e)[:100]}')


def read(spec, known):
    """(outcome, jobs, note) of a list that is read in one go."""
    return ('partial', *next(parts(spec, known)))
