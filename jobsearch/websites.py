"""Companies whose jobs are on their own careers page and in no shared job system. One small parser per site."""
import html
import json
import re

from . import boardread as B

J, text, Failed = B.J, B.text, B.Failed


def page(url):
    t = B.fetch(url)
    if t is None:
        raise Failed('no such board')
    return t


def anchors(t, pattern):
    """{address: text} of the links that match."""
    out = {}
    for h, x in re.findall(r'<a\b[^>]*?href="(' + pattern + r')"[^>]*>(.*?)</a>', t, re.S):
        h = html.unescape(h)
        out[h] = out.get(h) or text(x)
    return out


def visible(t):
    return text(re.sub(r'(?s)<(script|style|nav|header|footer|noscript|svg)\b.*?</\1>', ' ', t))


def posting(url):
    """The words on one job's page, or 'missing'."""
    if '//magic.dev/' in url:  # its job links all show the same list of jobs
        return ''
    p = B.page_posting(url)
    if p == 'missing' or p:
        return p if p == 'missing' else p['text']
    t = B.fetch(url)
    return 'missing' if t is None else visible(t)


def twosigma():
    out, base = {}, 'https://careers.twosigma.com/careers/OpenRoles'
    for n in range(60):
        t = page(f'{base}/?jobRecordsPerPage=10&jobOffset={n * 10}')
        new = {u: x for u, x in anchors(t, r'https://careers\.twosigma\.com/careers/JobDetail/[^"]+').items() if u not in out}
        if not new:
            return list(out.values())
        for u, x in new.items():
            place = re.split(r' (?:Engineering|Quantitative|Strategy|Data Science|Business|Investment|Corporate|Legal|Operations|<div)\b', text((re.search(r'(?s)' + re.escape(html.escape(u)) + r'.*?</a>(.{0,1500})', t) or ['', ''])[1]))[0]
            slug = u.split('/')[-2].replace('-', ' ')
            out[u] = J(x, place.split(' View role')[0][:80] if 'United States' in place[:80] else slug[:slug.find(x.split()[0])] if x.split()[0] in slug else slug, '', u)
    raise Failed('more pages than expected')


def deshaw():
    d = json.loads(re.search(r'<script id="__NEXT_DATA__"[^>]*>(.*?)</script>', page('https://www.deshaw.com/careers'), re.S)[1])['props']['pageProps']
    if d.get('jobsFetchingError'):
        raise Failed('the site could not load its own jobs')
    return [J(j['displayName'], '; '.join(o['name'] for o in j.get('office') or []), '',
              f"https://www.deshaw.com/careers/{j['data']['jobUrl'].lower()}", text(' '.join(strings(j['data'].get('jobDescription')))))
            for j in d['regularJobs'] + d['internships']]


def strings(x):
    if isinstance(x, str):
        yield x
    elif isinstance(x, (dict, list)):
        for v in x.values() if isinstance(x, dict) else x:
            yield from strings(v)


def rentec():
    t = page('https://www.rentec.com/Careers.action?jobs=true')
    out = []
    for u, x in anchors(t, r'/Careers\.action\?[^"]*selectedPosition=\w+').items():
        body = visible(page('https://www.rentec.com' + u))
        place = re.search(re.escape(x) + r' ([A-Z][\w ]{2,30}, NY)\b', body)
        out.append(J(x, place[1] if place else '', '', 'https://www.rentec.com' + u, body[place.start():] if place else None))
    return out


def valve():
    t = page('https://www.valvesoftware.com/en/jobs')
    return [J(x, 'Bellevue, WA, United States', '', u) for u, x in anchors(t, r'https://www\.valvesoftware\.com/en/jobs\?job_id=\d+').items()]


def magic():
    out = []
    for u, x in anchors(page('https://magic.dev/careers'), r'/careers/[0-9a-f-]{36}').items():
        m = re.match(r'(.*?)\s*((?:San Francisco|Remote|Seattle|New York)(?: / [\w ]+)*)$', x)
        if m and m[1]:
            out.append(J(m[1], m[2].replace(' / ', '; '), '', 'https://magic.dev' + u))
    return out


def shopify():
    t, out = page('https://www.shopify.com/careers'), []
    for slug, i in dict.fromkeys(re.findall(r'href="/careers/([\w-]+)_([0-9a-f-]{36})"', t)):
        part = {k: re.search(rf'id="[\w-]*{i}-{k}"[^>]*>(.*?)</', t, re.S) for k in ('title', 'location')}
        out.append(J(text(part['title'][1]) if part['title'] else slug.replace('-', ' ').title(),
                     text(part['location'][1]) if part['location'] else '', '', f'https://www.shopify.com/careers/{slug}_{i}'))
    return out


def atlassian():
    t = page('https://www.atlassian.com/company/careers/all-jobs')
    i = t.index('"type":"careersGallery"')
    jobs = json.JSONDecoder().raw_decode(t[t.index('"value":', i) + len('"value":'):])[0]
    return [J(j['title'], '; '.join(j.get('locations') or []), '', f"https://www.atlassian.com/company/careers/details/{j['id']}") for j in (x['fields'] for x in jobs)]


SITES = {'twosigma': ('Two Sigma', twosigma), 'deshaw': ('D.E. Shaw', deshaw), 'rentec': ('Renaissance Technologies', rentec), 'valve': ('Valve', valve),
         'magic': ('Magic (magic.dev)', magic), 'shopify': ('Shopify', shopify), 'atlassian': ('Atlassian', atlassian)}


def read(name):
    """(jobs, note). A page that lists nothing is a failure: its layout has probably changed."""
    try:
        jobs = B.uniq(SITES[name][1]())
    except Failed:
        raise
    except Exception as e:
        raise Failed(f'the page changed: {type(e).__name__}: {str(e)[:100]}')
    if not jobs or not all(j['title'] for j in jobs):
        raise Failed('the page changed: no jobs found' if not jobs else 'the page changed: a job without a title')
    return jobs, f'read all {len(jobs)}'
