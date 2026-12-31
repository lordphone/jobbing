"""Turn facts into decisions, record every decision that changes, and write the list."""
import collections
import datetime as dt
import json
import os
import re

from . import common, paths, places, sources, titles
from .common import norm_title as plain, short_day as day
from .db import later, now

OUT = paths.LIST
STALE_DAYS = 3  # a job not seen for longer is marked with the day it last was
MAX_LOSS, MIN_LOSS = 0.2, 20  # publishing stops when more than this share, and this many, would vanish without closing


class Held(Exception):
    """The new list looks wrong; the old one stays."""


class Applications:
    """The tracker's postings. Only the exact same link proves that he applied to a job. A shared posting id, or the same title at the
    same company, only suggests it, so an agent compares those (his rule, December 29): see `to_check`."""

    def __init__(self, path=None):
        self.index = common.build_index(common.load_companies())
        self.keys, self.ids, self.titles = {}, collections.defaultdict(list), collections.defaultdict(list)
        with open(path or paths.TRACKER) as f:
            for line in f:
                cells = [c.strip() for c in line.split('|')[1:-1]]
                if len(cells) < 5 or not re.match(r'\d{4}-\d{2}-\d{2}$', cells[0]):
                    continue
                who = self.company(cells[1])
                r = {'id': cells[6] if len(cells) > 6 and cells[6] else f'{cells[0]} {cells[1]} {cells[2]}', 'date': cells[0], 'company': cells[1],
                     'role': cells[2], 'link': cells[3], 'status': cells[4], 'notes': cells[-1] if len(cells) > 6 else ''}
                for url in re.findall(r'https?://[^\s)>\]]+', r['link']):
                    self.keys[sources.key(url)] = r['status']
                for i in {i.lower() for i in common.url_id(r['link']) | set(ID.findall(cells[-1]))}:
                    self.ids[who, i].append(r)
                    if len(i) >= LONG:
                        self.ids[None, i].append(r)
                self.titles[who, plain(r['role'])].append(r)

    def company(self, name):
        for n in [name, re.sub(r'\s*\(.*?\)', '', name), *re.findall(r'\((.*?)\)', name)]:
            found = common.match(self.index, re.sub(r'^formerly\s+', '', n))
            if found is not None:
                return found
        return plain(name)

    def alike(self, job):
        """The applications that could be to this job under another link."""
        who = self.company(job['company'])
        rows = [r for i in {i.lower() for i in common.url_id(job['url']) | {job['key'].rpartition(':')[2]}} for r in self.ids.get((who, i), []) + self.ids.get((None, i), [])]
        return list({r['id']: r for r in rows + self.titles.get((who, plain(job['title'])), [])}.values())


def applied_to(store, applied, job):
    """(True, how) when he applied to it: the same link, or an agent compared the two. (False, the applications that may be the same
    job and that no agent could tell apart yet) otherwise."""
    if job['key'] in applied.keys:
        return True, 'link'
    rows = applied.alike(job)
    said = {r['application']: r['same'] for r in store.all('SELECT application, same FROM compared WHERE job_key = ?', job['key'])} if rows else {}
    if any(said.get(r['id']) == 1 for r in rows):
        return True, 'an agent'
    return False, [r for r in rows if said.get(r['id']) != 0]


def to_check(store, tracker=None, size=60):
    """Write the listed jobs that may be ones he applied to under another link, for agents to compare. Each pair is compared once."""
    applied, pairs = Applications(tracker), []
    for j in listed(store, applied):
        done = {r['application'] for r in store.all('SELECT application FROM compared WHERE job_key = ?', j['key'])}
        pairs += [{'id': f'{j["key"]} = {r["id"]}', 'job': {k: j[k] for k in ('company', 'title', 'loc', 'url', 'posted', 'first_seen')},
                   'application': {**r, 'folder': f'applications/{r["id"]}'}, 'job_key': j['key']} for r in j['maybe'] if r['id'] not in done]
    pairs.sort(key=lambda p: (p['job']['company'], p['id']))
    folder, made = os.path.join(paths.VAR, 'applied'), []
    os.makedirs(folder, exist_ok=True)
    for old in os.listdir(folder):
        os.remove(os.path.join(folder, old))
    for i in range(0, len(pairs), size):
        made.append(os.path.join(folder, f'{i // size + 1}.json'))
        with open(made[-1], 'w') as f:
            json.dump([{**p, 'save_to': made[-1][:-5] + '-compared.json'} for p in pairs[i:i + size]], f, indent=1, ensure_ascii=False)
    store.count('jobs to compare with his applications', len(pairs))
    return made


def compared(store, path):
    """Save what an agent answered: {id: {"same": true, false or null, "why": "..."}}. null means it couldn't tell; the job stays listed."""
    with open(path) as f:
        answers = json.load(f)
    with open(re.sub(r'-compared\.json$', '.json', path)) as f:
        asked = {p['id']: p for p in json.load(f)}
    for i, a in answers.items():
        same = a.get('same') if isinstance(a, dict) else 'missing'
        if i not in asked or same not in (True, False, None) or not str(a.get('why') or '').strip():
            store.count('comparisons refused')
            continue
        key, application, why = asked[i]['job_key'], asked[i]['application']['id'], str(a['why'])[:300]
        store.do('INSERT OR REPLACE INTO compared (job_key, application, same, why, at) VALUES (?, ?, ?, ?, ?)', key, application, same, why, now())
        store.event('job.compared', key, application=application, same=same, why=why)
        store.count({True: 'already applied to', False: 'not the same job', None: 'an agent could not tell'}[same])
    store.count('comparisons not returned', len(set(asked) - set(answers)))


LONG = 8  # an id this long names one posting whatever the company is called (Audible's jobs are on Amazon's site)
ID = re.compile(r'[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}|(?<![\w-])(?:[A-Z]{1,3}-?)?\d{5,}(?:-\d+)?')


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


def listed(store, applied, everywhere=False):
    """The open jobs that fit and that he hasn't applied to, best tier first. `maybe`: applications that could be to the same job."""
    rows = store.all('''SELECT j.*, d.verdict, d.why, d.basis FROM jobs j JOIN decisions d ON d.job_key = j.key
                        WHERE j.closed IS NULL AND d.verdict IN ('yes', 'stretch') ''')
    out = []
    for r in rows:
        if not everywhere and not places.areas(store, r['loc']) and not places.unknown(store, r['loc']):
            continue
        done, how = applied_to(store, applied, r)
        if done:
            store.count(f'left out as applied, by {how}')
        else:
            out.append({**r, 'maybe': how})
    out.sort(key=lambda r: (r['company'], r['title']))
    out.sort(key=lambda r: ((r['posted'] or r['first_seen'][:10])[-10:], bool(sources.postings.ENTRY.search(r['title']))), reverse=True)
    return sorted(out, key=lambda r: r['tier'])


def status_line(store, prefs):
    from .reading import waiting
    n = store.one("""SELECT COUNT(*) total, SUM(last_full > ?) complete, SUM(last_outcome = 'blocked') blocked FROM boards WHERE active = 1""", later(-48))
    unread = len(waiting(store, prefs=prefs))
    failing = [r['company'] for r in store.all('SELECT company FROM boards WHERE active = 1 AND fails >= 2 ORDER BY company')]
    return (f'{n["complete"] or 0:,} of {n["total"]:,} boards read in full in the last 2 days, {n["blocked"] or 0} refuse scripts. {unread:,} recent jobs not read yet.'
            + (f' **Boards failing: {", ".join(failing)}.**' if failing else ''))


def cell(s):
    return re.sub(r'\s+', ' ', s or '').replace('|', '/').replace('[', '(').replace(']', ')') or '—'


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


def row(r, new, f, why=False):
    notes = ['internship'] * bool(f.get('internship'))
    if f.get('sponsorship', 'no' if r['no_sponsor'] else '') == 'no':
        notes.append('no sponsorship')
    if sources.lists.is_list(r['spec']):
        notes.append(f'via {sources.lists.name(r["spec"])}')
    if r['last_seen'] < later(-24 * STALE_DAYS):
        notes.append(f'last seen {day(r["last_seen"][:10])}')
    notes += [f'maybe the same as your {a["status"]} of {day(a["date"])}, {cell(a["role"])}' for a in r['maybe']]
    return (f'| {day(r["posted"])} | {day(r["first_seen"][:10])}{" **new**" if new else ""} | {cell(r["company"])} | '
            f'[{cell(r["title"])}]({r["url"]}){" (" + ", ".join(notes) + ")" if notes else ""} | {r["tier"]} | {cell(r["loc"])} | '
            f'{day(f.get("deadline") or r["ends"])} |' + (f' {cell(f.get("fit_why") or r["why"])} |' if why else ''))


def publish(store, prefs, out=OUT, tracker=None, force=False):
    """Write the list, unless too many jobs would vanish from it for no recorded reason."""
    titles.refilter(store)
    redecide(store, prefs)
    applied = Applications(tracker)
    rows = listed(store, applied)
    keys = [r['key'] for r in rows]
    last = store.one('SELECT keys FROM published ORDER BY id DESC LIMIT 1')
    before = json.loads(last['keys']) if last else []
    listed_now = set(keys)
    renamed = {json.loads(r['data'])['was']: r['subject'] for r in store.all("SELECT subject, data FROM events WHERE kind IN ('job.rekeyed', 'job.merged')")}
    lost = []
    for k in {renamed.get(k, k) for k in before} - listed_now:
        r = store.one('SELECT * FROM jobs WHERE key = ?', k)
        if not r or not r['closed'] and not applied_to(store, applied, r)[0]:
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
        parts.setdefault(name, []).append(row(r, r['key'] in new, f, judged and name != 'earlier'))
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


def before_run(store):
    """What the list held before the latest run began, or None when there was no list."""
    start = store.one("SELECT MAX(started) FROM runs WHERE command = 'collect'")[0] or now()
    r = store.one('SELECT keys FROM published WHERE at < ? ORDER BY id DESC LIMIT 1', start)
    return set(json.loads(r['keys'])) if r else None


HEAD = '| Posted | Discovered | Company | Role | Tier | Location | Deadline |\n|---|---|---|---|---|---|---|'


def recent(store, prefs, days=7, max_tier=5, anywhere=False, posted=False, everything=False, stretches=False, tracker=None):
    """(what the table shows, its jobs as dicts, newest first): open jobs he hasn't applied to, read from the database as it is now."""
    since, before = (dt.date.today() - dt.timedelta(days=days - 1)).isoformat(), before_run(store)
    rows, left = [], collections.Counter()
    from .reading import facts_of
    for r in listed(store, Applications(tracker), anywhere):
        new = before is not None and r['key'] not in before
        inside = r['posted'] >= since and not r['posted'].startswith('on or') if posted else (r['posted'] or r['first_seen'][:10])[-10:] >= since or new
        if r['tier'] > max_tier or not (everything or inside):
            continue
        if r['verdict'] == 'stretch' and not stretches:
            left['stretches (--stretches adds them)'] += 1
        elif not anywhere and places.unknown(store, r['loc']):
            left['whose location nobody could find (--any-location adds them)'] += 1
        else:
            rows.append({**r, 'new': new, 'facts': facts_of(store, r['key']) or {}})
    entry = lambda r: bool(sources.postings.ENTRY.search(r['title']))  # entry-level titles first within a tier and date: job-rules.md, Order
    if everything:
        rows.sort(key=lambda r: (entry(r), r['posted'][-10:]), reverse=True)
        rows.sort(key=lambda r: r['tier'])
    else:
        rows.sort(key=lambda r: (r['posted'][-10:] if posted else r['first_seen'][:10], -r['tier'], entry(r)), reverse=True)
    what = (f'{len(rows)} {"good fits and stretches" if stretches else "good fits"}, tiers 1–{max_tier}, {"any location" if anywhere else ", ".join(prefs["show_areas"])}, not applied'
            + (', every one open now, by tier and then newest posted.' if everything else f': posted since {day(since)}, newest first.' if posted else
               f': posted (or, with no posted date, discovered) since {day(since)}, plus everything the last run added. Newest discovered first.')
            + ' **new** = added by the last run.' + ''.join(f' Left out: {n} {k}.' for k, n in left.items()))
    return what, rows


def table(what, rows):
    return '\n'.join([what, '', HEAD, *(row(r, r['new'], r['facts']) for r in rows)])


def as_data(rows):
    """The same jobs for a script, such as apply-batch's queue."""
    return [{'company': r['company'], 'role': r['title'], 'url': r['url'], 'tier': r['tier'], 'location': r['loc'], 'deadline': r['facts'].get('deadline') or r['ends'],
             'maybe_applied': [f'{a["date"]} {a["role"]} ({a["status"]})' for a in r['maybe']]} for r in rows]


def public_lists():
    """Open jobs on the GitHub new-grad lists as `collect` last read them: (company, title, url). An outside check on what we miss."""
    try:
        with open(os.path.join(paths.VAR, 'public_lists.json')) as f:
            return [tuple(x) for x in json.load(f)]
    except FileNotFoundError:
        return []
