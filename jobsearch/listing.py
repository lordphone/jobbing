"""Turn facts into decisions, record every decision that changes, and write the list."""
import csv
import datetime as dt
import json
import os
import re

from . import paths, places, sources, titles
from .db import later, now

import common

OUT = paths.LIST
STALE_DAYS = 3  # a job not seen for longer is marked with the day it last was
MAX_LOSS, MIN_LOSS = 0.2, 20  # publishing stops when more than this share, and this many, would vanish without closing


class Held(Exception):
    """The new list looks wrong; the old one stays."""


class Applications:
    """The tracker's postings. A job counts as applied to by its link, by a posting id in the link or notes, or by company
    and title, as in the old search: the same title at the same company is usually the same job under a new link."""

    def __init__(self, path=None):
        self.index = common.build_index(common.load_companies())
        self.keys, self.ids, self.titles = {}, {}, {}
        with open(path or paths.TRACKER) as f:
            for line in f:
                cells = [c.strip() for c in line.split('|')[1:-1]]
                if len(cells) < 5 or not re.match(r'\d{4}-\d{2}-\d{2}$', cells[0]):
                    continue
                who, status = self.company(cells[1]), cells[4]
                for url in re.findall(r'https?://[^\s)>\]]+', cells[3]):
                    self.keys[sources.key(url)] = status
                for i in common.url_id(cells[3]) | set(ID.findall(cells[-1])):
                    self.ids[who, i.lower()] = status
                    if len(i) >= LONG:
                        self.ids[None, i.lower()] = status
                self.titles[who, plain(cells[2])] = status

    def company(self, name):
        for n in [name, re.sub(r'\s*\(.*?\)', '', name), *re.findall(r'\((.*?)\)', name)]:
            found = common.match(self.index, re.sub(r'^formerly\s+', '', n))
            if found is not None:
                return found
        return plain(name)

    def status(self, job):
        """(status, how it matched), or None."""
        who = self.company(job['company'])
        if job['key'] in self.keys:
            return self.keys[job['key']], 'link'
        for i in common.url_id(job['url']) | {job['key'].rpartition(':')[2]}:
            found = self.ids.get((who, i.lower())) or self.ids.get((None, i.lower()))
            if found:
                return found, 'posting id'
        if (who, plain(job['title'])) in self.titles:
            return self.titles[who, plain(job['title'])], 'company and title'
        return None


LONG = 8  # an id this long names one posting whatever the company is called (Audible's jobs are on Amazon's site)
ID = re.compile(r'[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}|(?<![\w-])(?:[A-Z]{1,3}-?)?\d{5,}(?:-\d+)?')


def plain(title):
    return re.sub(r'[^a-z0-9]+', ' ', title.lower()).strip()


def redecide(store, prefs):
    """Decide every open job again. Free, so it runs whenever facts or preferences change."""
    from .decide import by_rules, decide
    facts = {r['job_key']: json.loads(r['data']) for r in store.all(
        "SELECT f.job_key, f.data FROM facts f JOIN jobs j ON j.key = f.job_key AND j.sig = f.sig WHERE f.role = 'main' ORDER BY f.id")}
    before = {r['job_key']: r for r in store.all('SELECT * FROM decisions')}
    with store.tx():
        for j in store.all('SELECT * FROM jobs WHERE closed IS NULL'):
            f = facts.get(j['key'])
            verdict, why, basis = decide(j, f, prefs, places.in_range(store, j['loc']))
            rules = by_rules(f, prefs)[:2] if f else (None, None)
            store.count(f'open jobs: {verdict}')
            old = before.get(j['key'])
            if old and (old['verdict'], old['why'], old['basis'], old['rules_verdict'], old['rules_why']) == (verdict, why, basis, *rules):
                continue
            if old and old['verdict'] != verdict:
                store.count(f'decisions changed: {old["verdict"]} to {verdict}')
            if not old or old['verdict'] != verdict:
                store.event('job.decided', j['key'], was=old['verdict'] if old else None, verdict=verdict, why=why, basis=basis)
            store.do('INSERT OR REPLACE INTO decisions (job_key, verdict, why, basis, at, rules_verdict, rules_why) VALUES (?, ?, ?, ?, ?, ?, ?)',
                     j['key'], verdict, why, basis, now(), *rules)


def listed(store, prefs, applied, any_area=False):
    rows = store.all('''SELECT j.*, d.verdict, d.why, d.basis FROM jobs j JOIN decisions d ON d.job_key = j.key
                        WHERE j.closed IS NULL AND d.verdict IN ('yes', 'stretch') ''')
    out = []
    for r in rows:
        if not any_area and not places.areas(store, r['loc']) and not places.unknown(store, r['loc']):
            continue
        done = applied.status(r)
        if done:
            store.count(f'left out as applied, by {done[1]}')
        else:
            out.append(r)
    out.sort(key=lambda r: (r['company'], r['title']))
    out.sort(key=lambda r: ((r['posted'] or r['first_seen'][:10])[-10:], bool(sources.old.ENTRY.search(r['title']))), reverse=True)
    return sorted(out, key=lambda r: r['tier'])


def status_line(store, prefs):
    from .reading import waiting
    n = store.one("""SELECT COUNT(*) total, SUM(last_full > ?) complete, SUM(last_outcome = 'blocked') blocked FROM boards WHERE active = 1""", later(-48))
    unread = len(waiting(store, prefs=prefs))
    failing = [r['company'] for r in store.all('SELECT company FROM boards WHERE active = 1 AND tier = 1 AND fails >= 2 ORDER BY company')]
    return (f'{n["complete"] or 0:,} of {n["total"]:,} boards read in full in the last 2 days, {n["blocked"] or 0} refuse scripts. {unread:,} recent jobs not read yet.'
            + (f' **Tier 1 boards failing: {", ".join(failing)}.**' if failing else ''))


def cell(s):
    return re.sub(r'\s+', ' ', s or '').replace('|', '/').replace('[', '(').replace(']', ')') or '—'


def day(v):
    if not v:
        return '—'
    d = dt.date.fromisoformat(v[-10:])
    return ('≤ ' if v.startswith('on or') else '') + f'{d:%b} {d.day}'


def section(store, r, f):
    """Which part of the list a job belongs in. A job whose place nobody could find is never mixed with the ones in his areas."""
    if places.unknown(store, r['loc']):
        return 'unknown'
    if r['verdict'] == 'stretch':
        return 'stretch'
    return 'good' if 'fit' in f else 'earlier'


SECTIONS = (('good', 'Good fits', 'An agent read the posting and judged it realistic.'),
            ('stretch', 'Stretches', 'Worth a shot, but something does not match.'),
            ('unknown', 'Location unknown', 'Good fits and stretches whose posting never says where the job is.'),
            ('earlier', 'From the earlier search', 'Judged by the earlier, fixed rules and still open.'))


def row(store, r, new, f, why=False):
    notes = ['internship'] * bool(f.get('internship'))
    if f.get('sponsorship', 'no' if r['no_sponsor'] else '') == 'no':
        notes.append('no sponsorship')
    if r['last_seen'] < later(-24 * STALE_DAYS):
        notes.append(f'last seen {day(r["last_seen"][:10])}')
    return (f'| {day(r["posted"])} | {day(r["first_seen"][:10])}{" **new**" if new else ""} | {cell(r["company"])} | '
            f'[{cell(r["title"])}]({r["url"]}){" (" + ", ".join(notes) + ")" if notes else ""} | {r["tier"]} | {cell(r["loc"])} | '
            f'{day(f.get("deadline") or r["ends"])} |' + (f' {cell(f.get("fit_why") or r["why"])} |' if why else ''))


def publish(store, prefs, out=OUT, tracker=None, force=False):
    """Write the list, unless too many jobs would vanish from it for no recorded reason."""
    titles.refilter(store)
    redecide(store, prefs)
    applied = Applications(tracker)
    rows = listed(store, prefs, applied)
    keys = [r['key'] for r in rows]
    last = store.one('SELECT keys FROM published ORDER BY id DESC LIMIT 1')
    before = json.loads(last['keys']) if last else []
    listed_now = set(keys)
    renamed = {json.loads(r['data'])['was']: r['subject'] for r in store.all("SELECT subject, data FROM events WHERE kind IN ('job.rekeyed', 'job.merged')")}
    lost = []
    for k in {renamed.get(k, k) for k in before} - listed_now:
        r = store.one('SELECT * FROM jobs WHERE key = ?', k)
        if not r or not r['closed'] and not applied.status(r):
            lost.append(k)
    new = set(keys) - set(before) if last else set()
    if len(lost) > MIN_LOSS and len(lost) > MAX_LOSS * len(before) and not force:
        store.event('list.held', 'list', lost=len(lost), of=len(before))
        raise Held(f'{len(lost)} of {len(before)} listed jobs would vanish though they are still open. The old list stays. '
                   'See `report` for what changed; `publish --force` publishes anyway.')
    from .reading import facts_of
    parts, judged = {}, prefs['judging'] == 'fit'
    for r in rows:
        f = facts_of(store, r['key']) or {}
        f = f if judged else {k: v for k, v in f.items() if k != 'fit'}
        name = section(store, r, f)
        parts.setdefault(name, []).append(row(store, r, r['key'] in new, f, judged and name != 'earlier'))
    lines = [f'# Open and not applied to, {dt.date.today()}', '', status_line(store, prefs), '',
             f'{len(rows)} jobs in {", ".join(prefs["show_areas"])}, by tier and then newest posted.' + (f' {len(new)} new since the last list.' if last else ''), '']
    for name, head, what in SECTIONS:
        if name in parts:
            why = judged and name != 'earlier'
            lines += [f'## {head} ({len(parts[name])})', '', what, '', '| Posted | Discovered | Company | Role | Tier | Location | Deadline |' + ' Why |' * why,
                      '|---|---|---|---|---|---|---|' + '---|' * why, *parts[name], '']
        store.stats[f'listed: {head.lower()}'] = len(parts.get(name, []))
    with open(out + '.tmp', 'w') as f:
        f.write('\n'.join(lines).rstrip() + '\n')
    os.replace(out + '.tmp', out)
    store.do('INSERT INTO published (run_id, at, keys) VALUES (?, ?, ?)', store.run_id, now(), json.dumps(keys))
    store.event('list.published', 'list', jobs=len(keys), new=len(new), lost=len(lost))
    store.stats |= {'listed': len(keys), 'listed new': len(new), 'left the list while open': len(lost)}
    return len(rows)


def public_lists():
    """Open jobs on the community new-grad lists: (company, title, url). An outside check on what we miss."""
    try:
        with open(os.path.join(paths.TIMELINE, 'data', 'trackers.json')) as f:
            return [(c['name'], p['title'], p['url']) for c in json.load(f) for p in c.get('open') or [] if p.get('url')]
    except OSError:
        return []


def old_list():
    """{job key: row} of the old search's open postings, for comparing the two."""
    with open(os.path.join(paths.TIMELINE, 'postings.csv')) as f:
        return {sources.key(r['Link']): r for r in csv.DictReader(f)}
