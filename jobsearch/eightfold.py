"""Read an Eightfold board from its sitemap: one file that names every open job. Its pages show 10 jobs each and all its customers
share one rate limit (pages every 2 seconds were never refused, one a second was), so pages are read only for jobs nobody has seen."""
import re
import urllib.parse

from . import boardread
from .boardread import Failed, J, day

NEARBY = re.compile(r'united-states|-usa?(?:-|$)|canada|remote')  # in a link's words: may be a job in the US or Canada
DRY = 3            # pages in a row without a new job before looking for the rest one by one
MOST_CHECKS = 150  # open jobs missing from the file that are looked up one by one; more than that means the file is wrong


def number(link):
    m = re.search(r'(\d{6,})(?!.*\d{6,})', link or '')
    return m[1] if m else ''


def sitemap(host, domain):
    """{job number: the words in its link}"""
    boardread.pace('eightfold')
    text = boardread.fetch(f'https://{host}/careers/sitemap.xml?domain={domain}') or ''
    return {n: urllib.parse.unquote(words) for n, words in re.findall(r'/careers/job/(\d+)([^?<]*)', text)}


def one(host, domain, n):
    """The job by its number, or None when it is gone."""
    boardread.pace('eightfold')
    try:
        p = (boardread.jget(f'https://{host}/api/pcsx/position_details?position_id={n}&domain={domain}&hl=en') or {}).get('data')
    except Failed as e:
        if isinstance(e, boardread.Blocked):
            raise
        p = boardread.jget(f'https://{host}/api/apply/v2/jobs/{n}?domain={domain}')
    if not p or not p.get('name'):
        return None
    return J(p['name'], '; '.join(p.get('locations') or [p.get('location') or '']), day(p.get('postedTs') or p.get('creationTs') or p.get('t_create')), f'https://{host}/careers/job/{n}')


def lists(host, domain):
    """The board's own lists, newest first: functions from an offset to (jobs, total)."""
    def new(place):
        def page(off):
            boardread.pace('eightfold')
            d = (boardread.jget(f'https://{host}/api/pcsx/search?domain={domain}&query=&location={urllib.parse.quote(place)}&start={off}&sort_by=timestamp') or {}).get('data')
            if not isinstance(d, dict):
                raise Failed('no job data in the answer')
            return [J(p['name'], '; '.join(p.get('locations') or p.get('standardizedLocations') or []), day(p.get('postedTs') or p.get('creationTs')),
                      f"https://{host}{p.get('positionUrl', '')}") for p in d.get('positions', [])], d.get('count') or 0
        return page

    def old(off):  # Netflix and others on the older version
        boardread.pace('eightfold')
        d = boardread.jget(f'https://{host}/api/apply/v2/jobs?domain={domain}&start={off}&num=10&sort_by=new') or {}
        return [J(p['name'], '; '.join(p.get('locations') or [p.get('location') or '']), day(p.get('t_create')),
                  p.get('canonicalPositionUrl') or f"https://{host}/careers/job/{p['id']}") for p in d.get('positions', [])], d.get('count') or 0
    try:
        first = new('United States')(0)
    except Failed:
        return [old]
    us = new('United States')
    return [lambda off: first if off == 0 else us(off), new('Canada')]


def read(spec, known):
    """(outcome, jobs, note). known: {number: (job as last saved, True when it is an open job we follow)}."""
    host, domain = spec.partition(':')[2].split('/')
    listed = sitemap(host, domain)
    if not listed or len(listed.keys() & known.keys()) < 0.5 * sum(follow for _, follow in known.values()):
        r = boardread.read(spec)  # no usable file: page by page, as before
        return ('full' if r.full else 'partial'), r.jobs, r.note
    out = {n: j for n, (j, _) in known.items() if n in listed}
    want = {n for n, words in listed.items() if n not in known and NEARBY.search(words.lower())}
    for page in lists(host, domain):
        off = dry = 0
        while True:
            jobs, total = page(off)
            got = {number(j['url']): j for j in jobs}
            dry = 0 if got.keys() - known.keys() - out.keys() else dry + 1
            out.update(got)
            want -= got.keys()
            off += 10
            # done, or the few that are left cost less one by one than the rest of the pages
            if not jobs or off >= total or dry >= DRY and len(want) <= (total - off) / 10:
                break
    left = 0
    for n in sorted(want):
        j = one(host, domain, n)
        if j:
            out[n] = j
    gone = [n for n, (_, follow) in known.items() if follow and n not in out]
    if len(gone) > MOST_CHECKS:
        left = len(gone)
    else:
        for n in gone:  # the file can lag, so the job itself says whether it is gone
            if one(host, domain, n):
                out[n] = known[n][0]
    note = f'{len(listed)} jobs in its sitemap, {len(out)} of them followed or in the US or Canada'
    return ('partial' if left else 'full'), list(out.values()), note + (f'; {left} open ones are missing from it' if left else '')
