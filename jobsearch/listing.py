"""Turn facts into decisions, record every decision that changes, and write the list."""
import collections
import datetime as dt
import json
import os
import re

from . import paths, places, sources, titles
from .applied import Applications, applied_to
from .collect import run_start
from .common import posted_or_found, short_day as day
from .db import later, now
from .decide import by_rules, decide
from .reading import facts_of, waiting

OUT = paths.LIST
STALE_DAYS = 3  # a job not seen for longer is marked with the day it last was
MAX_LOSS, MIN_LOSS = 0.2, 20  # publishing stops when more than this share, and this many, would vanish without closing


class Held(Exception):
    """The new list looks wrong; the old one stays."""


def redecide(store, prefs):
    """Decide every open job again. Free, so it runs whenever facts or preferences change."""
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


def entry_level(job):
    """These come first within a tier and date: job-rules.md, Order."""
    return bool(sources.postings.ENTRY.search(job['title']))


def listed(store, applied, everywhere=False):
    """The open jobs that fit and that he hasn't applied to, best tier first. `maybe`: applications that could be to the same job."""
    rows = store.all('''SELECT j.*, d.verdict, d.why, d.basis FROM jobs j JOIN decisions d ON d.job_key = j.key
                        WHERE j.closed IS NULL AND d.verdict IN ('yes', 'stretch') ''')
    out = []
    for r in rows:
        if not everywhere and not places.areas(store, r['loc']) and not places.unknown(store, r['loc']):
            continue
        how, maybe = applied_to(store, applied, r)
        if how:
            store.count(f'left out as applied, by {how}')
        else:
            out.append({**r, 'maybe': maybe})
    out.sort(key=lambda r: (r['company'], r['title']))
    out.sort(key=lambda r: (posted_or_found(r), entry_level(r)), reverse=True)
    return sorted(out, key=lambda r: r['tier'])


def status_line(store, prefs):
    n = store.one("""SELECT COUNT(*) total, SUM(last_full > ?) complete, SUM(last_outcome = 'blocked') blocked FROM boards WHERE active = 1""", later(-48))
    unread = len(waiting(store, prefs=prefs))
    failing = [r['company'] for r in store.all('SELECT company FROM boards WHERE active = 1 AND fails >= 2 ORDER BY company')]
    return (f'{n["complete"] or 0:,} of {n["total"]:,} boards read in full in the last 2 days, {n["blocked"] or 0} refuse scripts. {unread:,} recent jobs not read yet.'
            + (f' **Boards failing: {", ".join(failing)}.**' if failing else ''))


def cell(s):
    return re.sub(r'\s+', ' ', s or '').replace('|', '/').replace('[', '(').replace(']', ')') or '—'


def section(store, r, judged):
    """Which part of the list a job belongs in. A job whose place nobody could find is never mixed with the ones in his areas."""
    if places.unknown(store, r['loc']):
        return 'unknown'
    if r['verdict'] == 'stretch':
        return 'stretch'
    return 'good' if judged else 'earlier'


SECTIONS = (('good', 'Good fits', 'An agent read the posting and judged it realistic.'),
            ('stretch', 'Stretches', 'Worth a shot, but something does not match.'),
            ('unknown', 'Location unknown', 'Good fits and stretches whose posting never says where the job is.'),
            ('earlier', 'From the earlier search', 'Judged by the earlier, fixed rules and still open.'))


def head(why=False):
    """The table's columns; `row` fills them."""
    return ['| Posted | Discovered | Company | Role | Tier | Location | Deadline |' + ' Why |' * why, '|---|---|---|---|---|---|---|' + '---|' * why]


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
    lost = []
    for k in renamed(store, before) - listed_now:
        r = store.one('SELECT * FROM jobs WHERE key = ?', k)
        if not r or not r['closed'] and not applied_to(store, applied, r)[0]:
            lost.append(k)
    earlier = before_run(store)  # a run publishes more than once, and everything it added stays marked
    new = listed_now - earlier if earlier is not None else set()
    if len(lost) > MIN_LOSS and len(lost) > MAX_LOSS * len(before) and not force:
        store.event('list.held', 'list', lost=len(lost), of=len(before))
        raise Held(f'{len(lost)} of {len(before)} listed jobs would vanish though they are still open. The old list stays. '
                   'See `report` for what changed; `publish --force` publishes anyway.')
    parts, judged = {}, prefs['judging'] == 'fit'
    for r in rows:
        f = facts_of(store, r['key']) or {}
        parts.setdefault(section(store, r, judged and 'fit' in f), []).append((r, f))
    lines = [f'# Open and not applied to, {dt.date.today()}', '', status_line(store, prefs), '',
             f'{len(rows)} jobs in {", ".join(prefs["show_areas"])}, by tier and then newest posted.' + (f' {len(new)} added by the last run, marked **new**.' if earlier is not None else ''), '']
    for name, heading, what in SECTIONS:
        if name in parts:
            why = judged and name != 'earlier'
            lines += [f'## {heading} ({len(parts[name])})', '', what, '', *head(why), *(row(r, r['key'] in new, f, why) for r, f in parts[name]), '']
        store.stats[f'listed: {heading.lower()}'] = len(parts.get(name, []))
    with open(out + '.tmp', 'w') as f:
        f.write('\n'.join(lines).rstrip() + '\n')
    os.replace(out + '.tmp', out)
    store.do('INSERT INTO published (run_id, at, keys) VALUES (?, ?, ?)', store.run_id, now(), json.dumps(keys))
    store.event('list.published', 'list', jobs=len(keys), new=len(new), lost=len(lost))
    store.stats |= {'listed': len(keys), 'listed new': len(new), 'left the list while open': len(lost)}
    return len(rows)


def renamed(store, keys):
    """The keys these jobs have now."""
    now_called = {json.loads(r['data'])['was']: r['subject'] for r in store.all("SELECT subject, data FROM events WHERE kind IN ('job.rekeyed', 'job.merged')")}
    return {now_called.get(k, k) for k in keys}


def before_run(store):
    """What the list held before the latest run began, or None when there was no list."""
    r = store.one('SELECT keys FROM published WHERE at < ? ORDER BY id DESC LIMIT 1', run_start(store))
    return renamed(store, json.loads(r['keys'])) if r else None


def recent(store, prefs, days=7, max_tier=5, anywhere=False, posted=False, everything=False, stretches=False, tracker=None):
    """(what the table shows, its jobs as dicts, newest first): open jobs he hasn't applied to, read from the database as it is now."""
    since, before = (dt.date.today() - dt.timedelta(days=days - 1)).isoformat(), before_run(store)
    rows, left = [], collections.Counter()
    for r in listed(store, Applications(tracker), anywhere):
        new = before is not None and r['key'] not in before
        inside = r['posted'] >= since and not r['posted'].startswith('on or') if posted else posted_or_found(r) >= since or new
        if r['tier'] > max_tier or not (everything or inside):
            continue
        if r['verdict'] == 'stretch' and not stretches:
            left['stretches (--stretches adds them)'] += 1
        elif not anywhere and places.unknown(store, r['loc']):
            left['whose location nobody could find (--any-location adds them)'] += 1
        else:
            rows.append({**r, 'new': new, 'facts': facts_of(store, r['key']) or {}})
    if not everything:  # `listed` sorts by tier and then newest posted already
        rows.sort(key=lambda r: (r['posted'][-10:] if posted else r['first_seen'][:10], -r['tier'], entry_level(r)), reverse=True)
    what = (f'{len(rows)} {"good fits and stretches" if stretches else "good fits"}, tiers 1–{max_tier}, {"any location" if anywhere else ", ".join(prefs["show_areas"])}, not applied'
            + (', every one open now, by tier and then newest posted.' if everything else f': posted since {day(since)}, newest first.' if posted else
               f': posted (or, with no posted date, discovered) since {day(since)}, plus everything the last run added. Newest discovered first.')
            + ' **new** = added by the last run.' + ''.join(f' Left out: {n} {k}.' for k, n in left.items()))
    return what, rows


def table(what, rows):
    return '\n'.join([what, '', *head(), *(row(r, r['new'], r['facts']) for r in rows)])


def as_data(rows):
    """The same jobs for a script, such as apply-batch's queue."""
    return [{'company': r['company'], 'role': r['title'], 'url': r['url'], 'tier': r['tier'], 'location': r['loc'], 'deadline': r['facts'].get('deadline') or r['ends'],
             'maybe_applied': [f'{a["date"]} {a["role"]} ({a["status"]})' for a in r['maybe']]} for r in rows]
