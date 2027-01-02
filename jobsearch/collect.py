"""Read job boards and save what they show. A failed read never changes a job."""
import collections
import datetime as dt
import concurrent.futures as cf
import functools
import hashlib
import json
import os
import random
import re
import threading
import time

from . import common, paths, places, sources, titles
from .decide import LISTED
from .db import later, now, pack, unpack

SMALL = 0.3                     # a full read under this share of the last good one is suspicious
CONFIRM_HOURS = 6               # and is believed once a second read at least this much later agrees
MISSES_TO_CLOSE = 2             # full reads in a row without a job before it is closed
MISS_GAP_HOURS = 1              # reads closer together than this count as one
DROPPED_TEXT_DAYS = 9           # a dropped posting's text is kept when it was posted this recently
POSTING_FAILS = 15              # posting pages in a row a job system may fail before the run leaves it alone


def run_start(store):
    """When this run began reading boards. Anything read before that is read again: every run reads everything."""
    return store.one("SELECT MAX(started) FROM runs WHERE command = 'collect'")[0] or now()


class Breaker:
    """Stops asking a shared job system after it refuses several times in a row, for the rest of the run."""

    def __init__(self, limits=None, bad=('blocked', 'throttled'), default=0):
        self.limits, self.bad, self.default = sources.SHARED if limits is None else limits, bad, default
        self.streak = collections.Counter()
        self.open = set()
        self.lock = threading.Lock()

    def allows(self, kind):
        with self.lock:
            return kind not in self.open

    def record(self, kind, outcome):
        with self.lock:
            if outcome not in self.bad:
                self.streak[kind] = 0
                return
            self.streak[kind] += 1
            # a plain "no" (403) is usually one company's choice; "too fast" (429, 406) is about us and covers them all
            limit = self.limits.get(kind, self.default)
            if limit and self.streak[kind] >= (max(3, limit) if outcome == 'blocked' else limit):
                self.open.add(kind)


def fan_out(items, kind_of, work, breaker, deadline, workers=None):
    """Run work(item) on one small queue per job system, never above that system's own limit. Yields (item, result), or (item, None) when it wasn't tried."""
    pools, futures = {}, {}

    def one(item):
        kind = kind_of(item)
        if time.monotonic() > deadline or not breaker.allows(kind):
            return None
        result = work(item)
        if result is None:
            return None
        breaker.record(kind, result[0])
        return result
    try:
        for item in items:
            kind = kind_of(item)
            if kind not in pools:
                pools[kind] = cf.ThreadPoolExecutor(min(workers or 99, sources.WORKERS.get(kind, 4)))
            futures[pools[kind].submit(one, item)] = item
        for f in cf.as_completed(futures):
            yield futures.pop(f), f.result()  # popped, or every board's postings stay in memory until the run ends
    finally:
        for pool in pools.values():
            pool.shutdown(wait=False, cancel_futures=True)


class Samples:
    """A random sample of the titles this run dropped, so the share dropped by mistake can be estimated."""

    def __init__(self, size=15, rng=None):
        self.size, self.rng = size, rng or random.Random()
        self.kept, self.seen = collections.defaultdict(list), collections.Counter()

    def offer(self, stratum, row):
        self.seen[stratum] += 1
        kept = self.kept[stratum]
        if len(kept) < self.size:
            kept.append(row)
        elif (n := self.rng.randrange(self.seen[stratum])) < self.size:
            kept[n] = row

    def save(self, store):
        for rows in self.kept.values():
            for title, company, url, why in rows:
                store.do('INSERT INTO dropped_samples (run_id, title, company, url, why) VALUES (?, ?, ?, ?, ?)',
                         store.run_id, title, company, url, why)


# ---- descriptions ----
def signature(title, text):
    """A hash of every line a saved fact can rest on. New words elsewhere (an office move, a slogan) don't change it."""
    o = sources.postings
    keep = {re.sub(r'\W+', ' ', x).strip().lower() for x in o.sentences(text)
            if any(p.search(x) for p in (o.KEEP, o.ELIG, o.NOSPONSOR, o.DEADLINE, o.DUTIES, o.CODE))}
    return hashlib.sha256('\n'.join([title.lower(), *sorted(keep)]).encode()).hexdigest()[:20]


COUNTRY = re.compile(r'\W*(canada|united states( of america)?|u\.?s\.?a?\.?|north america)\W*', re.I)


def better_place(have, new):
    """The new place, unless it says less than the one we have ("Canada" for "Toronto, ON, Canada")."""
    if not have or not new:
        return new or have
    less = sources.postings.place(new) == 'maybe' or COUNTRY.fullmatch(new) or set(words(new)) < set(words(have))
    return have if less else new


RELATED = re.compile(r'\b(?:related|similar|recommended|other open) (?:jobs|positions|openings|roles)\b', re.I)
MANY = 30  # a page that names this many of the company's other jobs is its job list; postings name 21 at most beside their own
SHORTER = 0.5  # a new text under this share of the one we have is a summary, not an edit


def job_list(store, row, text):
    """Why a page is the company's whole job list and not this job's posting, or ''."""
    if sources.made_up(row['url']):
        return 'the job has no page of its own: its link opens the whole job list'
    text, own = ' '.join(text.lower().split()), ' '.join(row['title'].lower().split())
    if row['company'] not in store.titles:  # once per company: these tables are big
        others = store.all('SELECT title FROM jobs WHERE company = ? AND closed IS NULL UNION SELECT title FROM dropped WHERE company = ?', row['company'], row['company'])
        store.titles[row['company']] = {' '.join(r['title'].lower().split()) for r in others}
    n = sum(' ' in t and t not in own and t in text for t in store.titles[row['company']])
    return f'the page is a job list: it names {n} other jobs of the company' if n >= MANY else ''


def save_description(store, key, text, source):
    """Keep the newest text, unless it only looks new. source is 'list' (sent with the board) or 'page' (the job's own page): the two
    word one posting differently, so a change counts only against what the same source said before."""
    row = store.one('SELECT title, desc_hash, sig, desc_sigs FROM jobs WHERE key = ?', key)
    h, sig = hashlib.sha256(text.encode()).hexdigest(), signature(row['title'], text)
    cut = RELATED.search(text, len(text) // 2)  # the other jobs a page shows under this one come and go, so they don't count
    seen, own = json.loads(row['desc_sigs']), signature(row['title'], text[:cut.start()]) if cut else sig
    before = unpack(store.one('SELECT body FROM descriptions WHERE hash = ?', row['desc_hash'])['body']) if row['desc_hash'] else ''
    same = seen.get(source) in (None, own) and row['sig'] != sig  # nothing new from this source, and the text we have is the other one's
    summary = len(text) < SHORTER * len(before)
    store.do('UPDATE jobs SET desc_sigs = ?, desc_at = ?, desc_fails = 0, desc_next = NULL WHERE key = ?', json.dumps({**seen, source: own}), now(), key)
    if before and (summary or same and len(before) >= 700):
        if summary and not same:
            store.event('description.shorter', key, had=len(before), got=len(text), source=source)
            store.count('descriptions kept: the new one was only a summary')
        return
    if h != row['desc_hash']:
        store.do('INSERT OR IGNORE INTO descriptions (hash, body, added) VALUES (?, ?, ?)', h, pack(text), now())
        if row['sig'] and row['sig'] != sig:
            store.event('job.edited', key, field='description', before=row['desc_hash'], after=h, source=source)
            store.count('descriptions changed')
            if sources.postings.req_hash(row['title'], before) != sources.postings.req_hash(row['title'], text):
                forget_old_verdict(store, key)
    store.do('UPDATE jobs SET desc_hash = ?, sig = ? WHERE key = ?', h, sig, key)


def words(title):
    return re.findall(r'[a-z0-9+#]+', title.lower())


def forget_old_verdict(store, key):
    """The old search judged other requirements than the posting has now."""
    if store.one('SELECT old_verdict FROM jobs WHERE key = ?', key)['old_verdict']:
        store.do('UPDATE jobs SET old_verdict = NULL, old_why = NULL, old_by = NULL WHERE key = ?', key)
        store.event('old_verdict.dropped', key, why='the requirements changed')
        store.count('old verdicts dropped after an edit')


def close(store, key, why):
    store.do('UPDATE jobs SET closed = ?, closed_why = ? WHERE key = ?', now(), why, key)
    store.event('job.closed', key, why=why)
    store.count('jobs closed')


# ---- boards ----
def sync_boards(store, boards):
    with store.tx():
        store.do('UPDATE boards SET active = 0')
        for b in boards:
            store.do('INSERT INTO boards (spec, company, tier) VALUES (?, ?, ?) ON CONFLICT(spec) DO UPDATE SET '
                     'company = excluded.company, tier = excluded.tier, active = 1', b.spec, b.company, b.tier)


def keep_dropped(store, board, j, key, why, text):
    """Remember a posting the rules turned away. The text is kept only for recent or undated ones: there are half a million."""
    date, t = j['date'] or '', now()
    body = pack(text) if len(text or '') >= 80 and (not date or date[-10:] >= later(-24 * DROPPED_TEXT_DAYS)[:10]) else None
    store.do("""INSERT INTO dropped (key, company, tier, spec, title, loc, url, label, posted, why, first_seen, last_seen, body)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?) ON CONFLICT (key) DO UPDATE SET title = excluded.title, loc = excluded.loc,
                posted = CASE WHEN posted = '' THEN excluded.posted ELSE posted END, why = excluded.why, last_seen = excluded.last_seen,
                body = COALESCE(excluded.body, body)""", key, board.company, board.tier, board.spec, j['title'], j['loc'] or '', j['url'],
             j.get('label') or '', date, why, t, t, body)


def save_job(store, board, j, samples):
    key, t = sources.key(j['url']), now()
    text = j.get('text') or (j.get('about') if len(j.get('about') or '') > 1500 else '')
    row = store.one('SELECT * FROM jobs WHERE key = ?', key)
    if row is None:
        ok, why = titles.state(store, j['title'], j.get('label', ''))
        if ok == 0 or ok is None and titles.parked(j['title'], j.get('label', '')):
            store.count(f'dropped: {why}' if ok == 0 else 'waiting for an agent to sort the title')
            if ok == 0:
                samples.offer('no technical word' if 'no technical' in why else 'technical', (j['title'], board.company, j['url'], why))
            keep_dropped(store, board, j, key, why, text)
            return key
        if not places.in_range(store, j['loc']):
            why = 'place: an agent put it outside the US and Canada areas' if places.known(store, j['loc']) else 'place: looks abroad, an agent has to sort it'
            store.count(f'dropped: {why[7:]}')
            keep_dropped(store, board, j, key, why, text)
            return key
        store.do('INSERT INTO jobs (key, company, tier, spec, title, loc, url, label, posted, first_seen, last_seen, title_ok, list_loc) '
                 'VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)', key, board.company, board.tier, board.spec, j['title'], j['loc'],
                 j['url'], j.get('label', ''), j['date'], t, t, ok, j['loc'])
        store.event('job.found', key, company=board.company, title=j['title'], loc=j['loc'], url=j['url'])
        store.count('jobs found')
    else:
        if row['closed']:
            store.event('job.reopened', key, was=row['closed_why'])
            store.count('jobs reopened')
        ok = row['title_ok']
        if row['title'] != j['title']:
            ok, _ = titles.state(store, j['title'], j.get('label', ''))
            store.event('job.edited', key, field='title', before=row['title'], after=j['title'])
            if words(row['title']) != words(j['title']):
                forget_old_verdict(store, key)
        # a new place counts only when the list itself changed: otherwise the fuller one from the posting's page stays
        moved = j['loc'] and j['loc'] != row['list_loc'] and (row['list_loc'] or not row['loc'])
        loc = j['loc'] if moved and not (sources.postings.place(j['loc']) == 'maybe' and row['loc']) else row['loc']
        if loc != row['loc']:
            store.event('job.edited', key, field='loc', before=row['loc'], after=loc)
        store.do('UPDATE jobs SET spec = ?, company = ?, tier = ?, title = ?, title_ok = ?, loc = ?, list_loc = ?, url = ?, label = ?, posted = ?, '
                 'last_seen = ?, misses = 0, closed = NULL, closed_why = NULL WHERE key = ?', board.spec, board.company, board.tier,
                 j['title'], ok, loc, j['loc'] or row['list_loc'], j['url'], j.get('label') or row['label'],
                 row['posted'] or j['date'], t, key)
    if text and len(text) >= 80:
        save_description(store, key, text, 'list')
    return key


RECENT = """(substr(posted, -10) >= :since OR posted = '' AND first_seen >= :undated_since)"""  # in the window agents read


def window(prefs):
    return {'since': prefs['since'], 'undated_since': prefs['undated_since'] or prefs['since']}


def set_aside(store, prefs):
    """Every posting in the window that is still on its board and waits in `dropped`."""
    return store.db.execute(f"""SELECT * FROM dropped WHERE {RECENT} AND last_seen > :seen AND COALESCE(note, '') != 'closed'""",
                            {**window(prefs), 'seen': later(-24 * DROPPED_TEXT_DAYS)})


def dropped_lately(store, prefs):
    """Postings in the window, still on their board, that were set aside though the title is fine now, or may be."""
    if paths.settings()['judging'] == 'fit':
        said = {r['title']: r['ok'] for r in store.all('SELECT title, ok FROM titles')}
        return [r for r in set_aside(store, prefs) if said.get(titles.clean(r['title'])) or
                titles.clean(r['title']) not in said and not titles.parked(r['title'], r['label'])]
    return [r for r in set_aside(store, prefs).fetchall() if titles.state(store, r['title'], r['label'])[0] != 0]


def reconsider(store, prefs):
    """Take back dropped postings that today's title filter or an agent's answer about the place lets through."""
    samples = Samples()
    store.places = None  # agents may have sorted places while the boards were being read
    with store.tx():
        for r in dropped_lately(store, prefs):
            if not places.in_range(store, r['loc']):
                continue
            save_job(store, sources.Board(r['spec'], r['company'], r['tier']),
                     {'title': r['title'], 'loc': r['loc'], 'url': r['url'], 'label': r['label'], 'date': r['posted'], 'text': unpack(r['body']) if r['body'] else ''}, samples)
            store.do('UPDATE jobs SET first_seen = ?, last_seen = ? WHERE key = ?', r['first_seen'], r['last_seen'], r['key'])
            store.do('DELETE FROM dropped WHERE key = ?', r['key'])
            store.count('dropped postings taken back')


OWN_DAYS = 7  # a company's own board, read in full this recently, settles what it has open


def own_boards_jobs(store, companies):
    """What the companies' own boards have shown: {(company, title)}, open or not, and the companies whose board was read in full lately."""
    marks, names = ','.join('?' * len(companies)), list(companies)
    here = ' AND '.join(f"spec NOT LIKE '{k}:%'" for k in sources.lists.SITES)
    have = {(r['company'], common.norm_title(r['title'])) for t in ('jobs', 'dropped')
            for r in store.all(f'SELECT DISTINCT company, title FROM {t} WHERE company IN ({marks}) AND {here}', *names)}
    read = {r['company'] for r in store.all(f'SELECT company FROM boards WHERE company IN ({marks}) AND last_full > ? AND {here}', *names, later(-24 * OWN_DAYS))}
    return have, read


def from_list(store, board, jobs):
    """The jobs of a public list that no company's own board covers, as (board under the job's own company, job)."""
    index, by_id = common.build_index(common.load_companies()), {c['id']: c for c in common.load_companies()}
    named = []
    for j in jobs:
        c = by_id.get(common.match(index, j['company']))
        named.append((c['name'] if c else j['company'], c['tier'] if c else board.tier, j))
    have, read = own_boards_jobs(store, {c for c, _, _ in named})
    others = {(common.norm(r['company']), common.norm_title(r['title']), city(r['loc'])) for k in sources.lists.SITES if f'{k}:' != board.spec
              for r in store.all('SELECT company, title, loc FROM jobs WHERE closed IS NULL AND spec = ?', f'{k}:')}
    out = {}
    for company, tier, j in named:
        key, title = sources.key(j['url']), common.norm_title(j['title'])
        row = store.one('SELECT spec, closed FROM jobs WHERE key = ?', key) or store.one('SELECT spec, NULL closed FROM dropped WHERE key = ?', key)
        if row and not sources.lists.is_list(row['spec']) or (company, title) in have:
            why = "on the company's own board"
        elif row and row['closed']:  # lists lag behind: the posting's own page said it is closed
            why = 'closed'
        elif board.spec != 'github:' and company in read:  # no link to the employer's posting, and the employer doesn't list it
            why = "not on the company's own board"
        elif not row and (common.norm(company), title, city(j['loc'])) in others:
            why = 'on another list'
        else:
            out[key] = sources.Board(board.spec, company, tier), j
            continue
        store.count(f'{board.company}: left out, {why}')
    store.count(f'{board.company}: kept', len(out))
    return list(out.values())


def city(loc):
    return re.split(r'[;,]', loc or '')[0].strip().lower()


def close_doubles(store):
    """A company's own board may show a job only after a list did: keep the board's."""
    for k in sources.lists.SITES:
        rows = store.all('SELECT key, company, title FROM jobs WHERE closed IS NULL AND spec = ?', f'{k}:')
        have, _ = own_boards_jobs(store, {r['company'] for r in rows})
        with store.tx():
            for r in rows:
                if (r['company'], common.norm_title(r['title'])) in have:
                    close(store, r['key'], "the company's own board has it")


def judge_read(prev, outcome, n):
    """'suspicious' when a full read is far smaller than the last good one and no earlier read confirms it."""
    good = prev['good_count'] or 0
    if outcome != 'full' or not (good >= 10 and n < good * SMALL or good > 3 and n == 0):
        return outcome
    seen = prev['suspect_count']
    agrees = seen is not None and abs(seen - n) <= max(2, 0.2 * seen) and prev['suspect_at'] <= later(-CONFIRM_HOURS)
    return 'full' if agrees else 'suspicious'


def save_read(store, board, outcome, jobs, note, secs, samples):
    """One board, all or nothing. Returns the outcome after the sanity check."""
    with store.tx():
        prev = store.one('SELECT * FROM boards WHERE spec = ?', board.spec)
        outcome = judge_read(prev, outcome, len(jobs))
        t = now()
        rows = [(board, j) for j in jobs if j.get('url') and j.get('title')]
        if sources.lists.is_list(board.spec):
            rows = from_list(store, board, [j for _, j in rows])
        seen = {save_job(store, b, j, samples) for b, j in rows}
        if outcome == 'full':
            if not prev['miss_at'] or prev['miss_at'] <= later(-MISS_GAP_HOURS):
                store.do('UPDATE boards SET miss_at = ? WHERE spec = ?', t, board.spec)
                for r in store.all('SELECT key, misses FROM jobs WHERE spec = ? AND closed IS NULL', board.spec):
                    if r['key'] in seen:
                        continue
                    store.do('UPDATE jobs SET misses = misses + 1 WHERE key = ?', r['key'])
                    if r['misses'] + 1 >= MISSES_TO_CLOSE:
                        close(store, r['key'], f'not on the board in {MISSES_TO_CLOSE} full reads in a row')
            store.do('UPDATE boards SET last_full = ?, good_count = ?, suspect_count = NULL, suspect_at = NULL WHERE spec = ?',
                     t, len(jobs), board.spec)
        elif outcome == 'suspicious':
            if prev['suspect_count'] is None or abs(prev['suspect_count'] - len(jobs)) > max(2, 0.2 * prev['suspect_count']):
                store.do('UPDATE boards SET suspect_count = ?, suspect_at = ? WHERE spec = ?', len(jobs), t, board.spec)
            note = f'{len(jobs)} postings, {prev["good_count"]} last time: nothing closed until a later read agrees'
        if outcome in ('full', 'partial', 'suspicious'):
            store.do('UPDATE boards SET last_ok = ?, fails = 0 WHERE spec = ?', t, board.spec)
        else:
            store.do('UPDATE boards SET fails = fails + 1 WHERE spec = ?', board.spec)
        store.do('UPDATE boards SET last_try = ?, last_outcome = ?, last_note = ?, secs = ? WHERE spec = ?', t, outcome, note, secs, board.spec)
        store.event('board.read', board.spec, company=board.company, outcome=outcome, postings=len(jobs), note=note, secs=secs)
        return outcome


def saved_jobs(store, spec):
    """{job number: (the job as its list gave it, True when we follow it)} for every job of a board that is saved, wanted or not."""
    rows = store.all("SELECT company, title, COALESCE(list_loc, '') loc, url, posted, label, 1 follow FROM jobs WHERE spec = ? AND closed IS NULL", spec)
    rows += store.all('SELECT company, title, loc, url, posted, label, 0 follow FROM dropped WHERE spec = ?', spec)
    out = {}
    for r in rows:
        out.setdefault(sources.eightfold.number(r['url']), ({'company': r['company'], 'title': r['title'], 'loc': r['loc'], 'url': r['url'], 'date': r['posted'], 'label': r['label']}, bool(r['follow'])))
    return out


def collect(store, boards, read=sources.read_board, only=None, seconds=None, pause=45, log=print):
    """Read every board, then give the ones that failed for a passing reason a second, slower try."""
    sync_boards(store, boards)
    rows = {r['spec']: r for r in store.all('SELECT * FROM boards WHERE active = 1')}
    boards = [b for b in boards if sources.kind(b.spec) != 'browser' and b.spec not in (sources.lists.HANDSHAKE, sources.lists.SCHOOL)]  # those have their own commands
    todo = [b for b in boards if not only or only & {b.company, *b.names}]
    todo = sorted(todo,
                  # slow boards first, but quick ones first where one at a time is read, so a huge board can't use up the time
                  key=lambda b: (rows[b.spec]['secs'] or 5) * (1 if sources.WORKERS.get(sources.kind(b.spec)) == 1 else -1))
    breaker, samples, deadline = Breaker(), Samples(), time.monotonic() + (seconds or float('inf'))
    sources.KNOWN.update({b.spec: saved_jobs(store, b.spec) for b in todo if sources.kind(b.spec) == 'eightfold'})

    def timed(b):
        start = time.monotonic()
        return (*read(b.spec), round(time.monotonic() - start, 1))

    def one_pass(batch, name, workers=None):
        retry, untried = {}, 0
        for n, (b, got) in enumerate(fan_out(batch, lambda b: sources.kind(b.spec), timed, breaker, deadline, workers), 1):
            if got is None:
                untried += 1
                store.event('board.skipped', b.spec, why='job system is refusing' if not breaker.allows(sources.kind(b.spec)) else 'out of time')
                continue
            outcome, jobs, note, secs = got
            if name == 'first' and outcome in ('failed', 'throttled'):
                retry[b] = got
                store.event('board.retry', b.spec, outcome=outcome, note=note)
                continue
            outcome = save_read(store, b, outcome, jobs, note, secs, samples)
            store.count(f'boards {outcome}')
            retried.add(b)
            if name == 'second' and outcome in ('full', 'partial'):
                store.count('boards recovered on the second try')
            if n % 200 == 0:
                log(f'  {n} of {len(batch)} boards')
        if name == 'first':  # one skipped on the second pass keeps the result of its first
            store.count('boards not tried', untried)
        return retry
    retried = set()
    retry = one_pass(todo, 'first')
    if retry:
        log(f'  second, slower try for {len(retry)} boards')
        time.sleep(min(pause, max(0, deadline - time.monotonic())))
        one_pass(list(retry), 'second', workers=1)
        for b, (outcome, jobs, note, secs) in retry.items():
            if b not in retried:  # no second try happened: the first failure is what we know
                save_read(store, b, outcome, jobs, note, secs, samples)
                store.count(f'boards {outcome}')
    for kind in sorted(breaker.open):
        store.event('system.stopped', kind, why=f'refused {breaker.streak[kind]} times in a row')
        store.count('job systems stopped')
    close_doubles(store)
    samples.save(store)


def handshake(store, boards, parts=sources.lists.parts, log=functools.partial(print, flush=True)):
    """Read Handshake beside everything else, saving as it goes, so nothing waits for it and a run that stops loses minutes."""
    sync_boards(store, boards)
    board = next(b for b in boards if b.spec == sources.lists.HANDSHAKE)
    samples, start, outcome = Samples(), time.monotonic(), 'partial'
    took = lambda: round(time.monotonic() - start, 1)
    try:
        for jobs, note in parts(board.spec, saved_jobs(store, board.spec)):
            save_read(store, board, 'partial', jobs, note, took(), samples)
            log(f'  {note}')
    except sources.boardread.Failed as e:
        outcome = sources.classify(e)
        save_read(store, board, outcome, [], str(e)[:200], took(), samples)
    store.count(f'boards {outcome}')
    close_doubles(store)
    samples.save(store)


def school_stop():
    """Where an agent stops in the signed-in list: at the newest jobs of the last read that got to its end, at most a week ago. Ages don't show it: the page calls days of jobs "New"."""
    last = paths.load('school.json', {})
    return 'the jobs of the last read: ' + ' '.join(map(str, last['top'])) if last and last['day'] >= sources.lists.since() else 'a week'


CARD = re.compile(r'(?:.* · )?(?:Full-time|Part-time|Internship|On campus|Cooperative education|Experiential learning|Volunteer|Fellowship|Graduate school)(?: · .*)?', re.I)
LINKED = re.compile(r'button "(.*?)" \[ref_\d+\] href="/job-search/(\d+)')
AGE = re.compile(r'(\d+)(h|d|wk|mo|yr) ago')
DAYS = {'h': 0, 'd': 1, 'wk': 7, 'mo': 30, 'yr': 365}


def school_list(texts, today):
    """The jobs on the signed-in list pages an agent had on its screen, from its log: the cards' words, and each card's number from its link."""
    texts, out, lost = list(texts), {}, set()
    links = {(m[1], int(m[2])) for t in texts for m in LINKED.finditer(t)}
    for t in texts:
        for page in PAGE.finditer(t):
            lines = [x.strip() for x in page[3].split('\n') if x.strip()] if '/job-search' in page[2] else []
            cards = [i for i, x in enumerate(lines) if i > 1 and CARD.fullmatch(x)]
            for i, end in zip(cards, [c - 2 for c in cards[1:]] + [len(lines)]):
                company, title, rest = lines[i - 2], lines[i - 1], [x for x in lines[i + 1:end] if x not in ('∙', 'Promoted', 'CMU collection')]
                name = f'{company} {title} '
                ids = {n for label, n in links if (name + lines[i]).startswith(label) or (label + ' ').startswith(name + lines[i])}
                if not ids:
                    lost.add(name)
                age = next((m for x in rest if (m := AGE.fullmatch(x))), None)
                day = today - dt.timedelta(int(age[1]) * DAYS[age[2]] if age else 0)
                for n in ids:
                    out[n] = {'id': n, 'company': company, 'title': title, 'loc': rest[0] if rest and not AGE.fullmatch(rest[0]) and rest[0] not in ('New', 'Under 10 applicants') else '', 'posted': ('' if age else 'on or before ') + day.isoformat()}  # "New" covers days
    return list(out.values()), lost


def school_log(path):
    """What `school` saves, from the log of the agent that read the list."""
    with open(path) as f:
        jobs, lost = school_list((t for line in f for t in tool_texts(json.loads(line))), dt.date.today())
    return {'jobs': jobs, 'lost': len(lost)}


def school(store, boards, got):
    """Save what an agent saw on Handshake signed in as him: {jobs: [{id, company, title, loc, posted}], problem, why}."""
    sync_boards(store, boards)
    board = next(b for b in boards if b.spec == sources.lists.SCHOOL)
    have = lambda n: any(store.one(f'SELECT 1 FROM {t} WHERE key = ?', sources.key(f'{sources.lists.SIGNED_IN}{n}')) for t in ('jobs', 'dropped'))  # its public link has the same key
    new = [j for j in {int(j['id']): j for j in got['jobs']}.values() if not have(j['id'])]
    problem, why = got.get('problem'), str(got.get('why') or got.get('problem'))[:150]
    if problem and not got['jobs']:
        return not_read(store, boards, board.spec, 'blocked' if problem == 'blocked' else 'failed', why)
    jobs, note = sources.lists.last_week([sources.lists.signed_in(j) for j in new], f'read {len(got["jobs"])} signed in, {len(new)} new', {})
    store.count('jobs on a page without their link', got.get('lost', 0))
    samples = Samples()
    save_read(store, board, 'partial', jobs, note + (f'; {"blocked" if problem == "blocked" else "stopped"}: {why}' if problem else ''), 0, samples)
    samples.save(store)
    store.count('boards partial')
    close_doubles(store)
    if not problem:
        paths.save('school.json', {'day': now()[:10], 'top': [int(j['id']) for j in got['jobs'][:25]]})  # its first page


# ---- descriptions that the board's list doesn't include ----
def seen(store, boards, spec, jobs, full, stopped=''):
    """Save what an agent read in the browser: [{title, loc, url, text?, date?}]. The same checks and the same closing rules
    as any other board; `full` only when every page of the list was read."""
    sync_boards(store, boards)
    board = next((b for b in boards if b.spec == spec), None)
    if board is None:
        raise ValueError(f'{spec} is not a board')
    full = full and sources.kind(spec) == 'browser'  # a board scripts read closes jobs only on a script's full read
    for j in jobs:
        if not (j.get('title') or '').strip() or not re.match(r'https?://\S+$', j.get('url') or ''):
            raise ValueError(f'a job needs a title and a link: {j}')
    jobs = [{'title': j['title'].strip(), 'loc': j.get('loc') or '', 'url': j['url'], 'date': j.get('date') or '', 'text': j.get('text') or ''} for j in jobs]
    if len({sources.key(j['url']) for j in jobs}) < len(jobs):
        raise ValueError('two jobs have the same link')
    samples = Samples()
    outcome = save_read(store, board, 'full' if full else 'partial', jobs, f'read {len(jobs)} in the browser' + stopped, 0, samples)
    samples.save(store)
    store.count(f'boards {outcome}')


def not_read(store, boards, spec, outcome, why):
    """Record that the browser couldn't read a board either, so the run's report names it."""
    sync_boards(store, boards)
    board = next((b for b in boards if b.spec == spec), None)
    if board is None:
        raise ValueError(f'{spec} is not a board')
    save_read(store, board, outcome, [], f'in the browser: {why}'[:200], 0, Samples())
    store.count(f'boards {outcome} in the browser')


REFUSED = ('blocked', 'throttled', 'missing', 'failed')


def sites_folder():
    d = os.path.join(paths.VAR, 'browser', 'sites')
    os.makedirs(os.path.join(d, 'saved'), exist_ok=True)
    return d


def sites_to_open(store, boards, pages, failed=False, size=4):
    """Write lists of the job boards an agent has to read in the browser this run: those no script can read, or with `failed` those a script
    just couldn't. One list per agent, and one agent per site. Every list starts with one of the longest sites, so no agent gets two of them in a row."""
    if not failed:
        save_sites(store, boards)  # what an interrupted run left
    sync_boards(store, boards)
    rows = {r['spec']: r for r in store.all('SELECT * FROM boards WHERE active = 1')}
    start, due = run_start(store), []
    for b in boards:
        r, page, by_hand = rows[b.spec], sources.page_of(b, pages), sources.kind(b.spec) == 'browser'
        tried = (r['last_try'] or '') >= start
        if sources.lists.is_list(b.spec):  # an agent's answer has one company per site
            continue
        if page and by_hand != failed and (not tried if by_hand else tried and r['last_outcome'] in REFUSED and not (r['last_note'] or '').startswith('in the browser')):
            due.append((b, page))
    folder, name = sites_folder(), 'failed' if failed else 'list'
    for old in os.listdir(folder):
        if old.startswith(f'{name}-'):
            os.remove(os.path.join(folder, old))
    sites = collections.defaultdict(list)
    for x in due:
        sites[re.sub(r'^https?://(?:www\.)?([^/]+).*', r'\1', x[1])].append(x)
    long = lambda group: -sum(rows[b.spec]['good_count'] or 50 for b, _ in group)
    made, groups = [], sorted(sites.values(), key=long)
    n = -(-len(groups) // size)
    for i in range(n):
        part = [x for group in groups[i::n] for x in group]
        made.append(os.path.join(folder, f'{name}-{i + 1}.json'))
        with open(made[-1], 'w') as f:
            json.dump([{'spec': b.spec, 'company': b.company, 'page': page, 'save_to': os.path.join(folder, 'read-' + re.sub(r'\W+', '-', b.spec) + '.json')}
                       for b, page in part], f, indent=1, ensure_ascii=False)
    store.count('sites to open', len(due))
    return made


TABS = 8  # a session's browser holds 9 tabs, and one stays open to keep it alive


def by_session(lists, helpers):
    """The lists each session reads, this one's first. Every session has a browser of its own; a few lists aren't worth starting others for."""
    n = helpers + 1 if len(lists) > TABS else 1
    return [lists[i::n] for i in range(n)]


def with_links(jobs, page):
    """Give each job without a link of its own one that names it, on the page that shows it."""
    times, out, used = collections.Counter(j.get('url') for j in jobs), [], collections.Counter()
    for j in map(dict, jobs):
        if not j.get('url') or times[j['url']] > 1 and len({x['title'] for x in jobs if x.get('url') == j['url']}) > 1:
            name = sources.slug(f'{j["title"]} {j.get("loc") or ""}')
            used[name] += 1
            j['url'] = (f'{page.partition("#")[0]}#job-{name}' + (f'-{used[name]}' if used[name] > 1 else ''))
        out.append(j)
    links = collections.defaultdict(set)
    for j in out:
        links[sources.key(j['url'])].add(j['url'])
    for j in out:  # links that differ only after a "?" or "#" would count as one job
        if len(links[sources.key(j['url'])]) > 1:
            j['url'] += '#job-' + sources.slug(re.split(r'[?#]', j['url'], maxsplit=1)[-1])
    return list({sources.key(j['url']): j for j in out if (j.get('title') or '').strip()}.values())


def save_sites(store, boards, unfinished=False):
    """Save every site agents have finished since the last call, each once. unfinished: also what a stopped agent left."""
    by_spec, pages, folder, bad = {re.sub(r'\W+', '-', b.spec): b for b in boards}, sources.pages(), sites_folder(), []
    for name in sorted(os.listdir(folder)):
        path, board = os.path.join(folder, name), by_spec.get(name[5:-5]) if name.startswith('read-') else None
        if board is None:
            continue
        try:
            with open(path) as f:
                got = json.load(f)
            if not isinstance(got, dict) or not isinstance(got.get('jobs'), list):
                raise ValueError('not {done, jobs, ...}')
            if not got.get('done') and not unfinished:
                continue
            page = got.get('page') if re.match(r'https://\S+$', got.get('page') or '') else ''
            jobs = with_links(got['jobs'], page or sources.page_of(board, pages))
            if got.get('problem') and not jobs:
                not_read(store, boards, board.spec, 'blocked' if got['problem'] == 'blocked' else 'failed', str(got.get('why') or got['problem']))
            else:
                every = bool(got.get('done') and got.get('every_page') and not got.get('problem')) and got.get('total') in (None, len(jobs))
                stopped = f'; {"blocked" if got["problem"] == "blocked" else "stopped"}: {got.get("why")}'[:200] if got.get('problem') else ''
                seen(store, boards, board.spec, jobs, every, stopped)
            if page:  # the company list had the wrong page: use this one from now on
                paths.save('pages.json', {**sources.found_pages(), board.spec: page})
        except (ValueError, AttributeError, TypeError, KeyError) as e:
            bad.append(f'{path}: {e}')
            continue
        os.replace(path, os.path.join(folder, 'saved', name))
    store.count('sites with an unusable answer', len(bad))
    return bad


def texts(store, found):
    """Save descriptions an agent copied in the browser: {link: text}, or "CLOSED" when the page itself says so."""
    for url, text in found.items():
        row = store.one('SELECT * FROM jobs WHERE key = ?', sources.key(url))
        why = ('no such job' if row is None else '' if text == 'CLOSED' else 'too short' if not isinstance(text, str) or len(text) < 300 else
               job_list(store, row, text))
        if why:
            store.count('descriptions refused')
            store.event('description.refused', url, why=why)
            continue
        with store.tx():
            if text == 'CLOSED':
                close(store, row['key'], "the posting's own page says it is closed")
            else:
                save_description(store, row['key'], text, 'page')
            store.count('descriptions closed' if text == 'CLOSED' else 'descriptions ok')


def hand_out(name, items, size, answer=''):
    """Write items as numbered lists in var/<name>, in place of the last ones. answer: how the file each agent saves to ends."""
    folder, made = os.path.join(paths.VAR, name), []
    os.makedirs(folder, exist_ok=True)
    for old in os.listdir(folder):
        os.remove(os.path.join(folder, old))
    for i in range(0, len(items), size):
        made.append(os.path.join(folder, f'{i // size + 1}.json'))
        extra = {'save_to': made[-1][:-5] + answer} if answer else {}
        with open(made[-1], 'w') as f:
            json.dump([{**x, **extra} for x in items[i:i + size]], f, indent=1, ensure_ascii=False)
    return made


def to_open(store, size=40, limit=None):
    """Write lists of the pages an agent has to open: listed jobs whose page a script just couldn't check, then jobs without a
    description on sites that refuse scripts or that a script tried and couldn't read."""
    areas = functools.partial(places.areas, store)
    rows = store.all("""SELECT * FROM jobs WHERE closed IS NULL AND title_ok = 1 AND desc_hash IS NULL AND url NOT LIKE 'https://jobright.ai/%' AND (spec LIKE 'browser:%' OR spec = 'ibm:' OR url LIKE 'https://app.joinhandshake.com/jobs/%' OR desc_fails > 0
                        OR spec IN (SELECT subject FROM events WHERE kind = 'system.stopped' AND ts > ?))""", later(-24))
    check = [r for r in store.all("""SELECT j.* FROM jobs j JOIN decisions d ON d.job_key = j.key LEFT JOIN boards b ON b.spec = j.spec
        WHERE j.closed IS NULL AND d.verdict IN ('yes', 'stretch') AND j.desc_hash IS NOT NULL AND j.desc_at < ? AND j.spec NOT LIKE 'browser:%'
          AND (j.desc_fails > 0 OR j.url LIKE 'https://app.joinhandshake.com/jobs/%' OR b.last_outcome IN ('blocked', 'throttled', 'missing')
               OR j.spec IN (SELECT subject FROM events WHERE kind = 'system.stopped' AND ts > ?))""", run_start(store), later(-24))
             if areas(r['loc']) and r['spec'] not in sources.PAGES_NEED_BROWSER]
    rows.sort(key=common.posted_or_found, reverse=True)
    rows.sort(key=lambda r: not areas(r['loc']))
    rows = (check + rows)[:limit]
    store.count('pages to open', len(rows))
    return hand_out('browser/todo', [{'title': r['title'], 'url': r['url']} for r in rows], size)


def leads(store, size=15, limit=None):
    """Write lists of the jobs we know only from newgrad-jobs.com, whose pages we may not read: an agent finds the employer's own posting."""
    rows = [r for r in store.all("SELECT * FROM jobs WHERE closed IS NULL AND title_ok = 1 AND url LIKE 'https://jobright.ai/%' ORDER BY posted DESC") if places.worth_reading(store, r['loc'])][:limit]
    store.count('leads to find', len(rows))
    return hand_out('browser/leads', [{'id': r['key'], 'company': r['company'], 'title': r['title'], 'location': r['loc']} for r in rows], size, '-found.json')


def found(store, answers):
    """Swap each lead for the employer's posting an agent found: {id: link, or "" when the company doesn't list it}."""
    samples = Samples()
    for key, url in answers.items():
        r = store.one("SELECT * FROM jobs WHERE key = ? AND closed IS NULL AND url LIKE 'https://jobright.ai/%'", key)
        good = isinstance(url, str) and (url == '' or re.match(r'https://\S+$', url) and not re.search(r'jobright\.ai|linkedin\.com|indeed\.com|glassdoor\.', url))
        if r is None or not good:
            store.count('leads refused')
            store.event('lead.refused', key, why='no such lead' if r is None else f'not the employer\'s link: {str(url)[:200]}')
            continue
        with store.tx():
            if url and not store.one('SELECT 1 FROM jobs WHERE key = ?', sources.key(url)) and not store.one('SELECT 1 FROM dropped WHERE key = ?', sources.key(url)):
                save_job(store, sources.Board(r['spec'], r['company'], r['tier']), {'title': r['title'], 'loc': r['loc'], 'url': url, 'date': r['posted']}, samples)
            close(store, key, f'the employer\'s posting: {url}' if url else "not on the company's own site")
        store.count('leads found' if url else 'leads the company does not list')


NAVIGATED = re.compile(r'navigated to (\S+)')
STORED = re.compile(r'\A<persisted-output>\s*Output too large.*?saved to: (/\S+/tool-results/[\w.-]+)')
PAGE = re.compile(r'Title: (.*)\nURL: (\S+)\nSource element: .*\n---\n(.*?)(?=\n\nTab Context:|\Z)', re.S)


def tool_texts(o):
    """Every text a tool returned, in order, from one line of an agent's log."""
    if isinstance(o, list):
        for v in o:
            yield from tool_texts(v)
    elif isinstance(o, dict) and o.get('type') == 'tool_result':
        c = o.get('content')
        for t in [c] if isinstance(c, str) else [x['text'] for x in c or [] if isinstance(x, dict) and 'text' in x]:
            m = STORED.search(t)
            if m:  # a result too long for the log is kept whole in its own file
                with open(m[1]) as f:
                    kept = f.read()
                yield from tool_texts({'type': 'tool_result', 'content': json.loads(kept) if m[1].endswith('.json') else kept})
            else:
                yield t
    elif isinstance(o, dict):
        for v in o.values():
            yield from tool_texts(v)


def pages(store, logs):
    """Save the pages agents opened, copied from their logs, so no model retypes a posting. A page counts for the link that was
    opened, or the one it ended on, and only when it shows that job's title."""
    for log in logs:
        asked = None
        with open(log) as f:
            for line in f:
                try:
                    texts = list(tool_texts(json.loads(line).get('message') or {}))
                except ValueError:
                    continue
                for t in texts:
                    if m := NAVIGATED.search(t):
                        asked = m[1]
                    for m in PAGE.finditer(t):
                        keys = [sources.key(u) for u in (asked, m[2]) if u]
                        row = next((r for k in keys if (r := store.one('SELECT * FROM jobs WHERE key = ? AND closed IS NULL', k))), None)
                        if row is None:
                            store.count('pages of no known job')
                            continue
                        got = sources.judge_page(f'{m[1]}\n{m[3]}', row['title'])  # some sites show the title only in the page's heading
                        why = 'the page does not show this job' if not got else job_list(store, row, got) if got != 'closed' or sources.made_up(row['url']) else ''
                        with store.tx():
                            if why:
                                got = ''
                                store.event('description.refused', row['key'], why=why)
                            elif got == 'closed':
                                close(store, row['key'], "the posting's own page says it is closed")
                            else:
                                save_description(store, row['key'], got, 'page')
                            store.count('pages closed' if got == 'closed' else 'pages saved' if got else 'pages refused')


def read_pages(store, todo, read, deadline, what, pages, log):
    """Open each posting's own page. Yields (row, answer), or (row, None) when it wasn't tried. A company or a job system whose
    pages keep failing is left alone for the rest of the run."""
    systems = Breaker({**dict.fromkeys(sources.WORKERS, 2 * POSTING_FAILS), 'github': 0, 'jobright': 0}, bad=('failed',))  # more than one company can use up alone
    boards = Breaker({}, bad=('failed',), default=POSTING_FAILS)  # one company's pages can fail while its job system is fine

    def board(r):  # these lists' links lead to hundreds of sites
        return sources.postings.board_of(r['url']) or re.sub(r'^https?://([^/]+).*', r'\1', r['url']) if r['spec'] in ('github:', 'jobright:') else r['spec']

    def one(r):
        if r['spec'] in sources.PAGES_NEED_BROWSER or not boards.allows(board(r)):
            return None
        got = read(r['url'], r['spec'], r['title'])
        if r['spec']:
            boards.record(board(r), got[0])
        return got
    store.count(f'{what} wanted', len(todo))
    for n, (r, got) in enumerate(fan_out(todo, lambda r: sources.kind(r['spec']), one, systems, deadline, workers=4), 1):
        if n % 500 == 0:
            log(f'  {n} of {len(todo)} {what}')
        yield r, got
    for kind in sorted(systems.open | boards.open):
        store.event('system.stopped', kind, why=f'{POSTING_FAILS} {pages} in a row failed')
        store.count('boards stopped' if ':' in kind else 'job systems stopped')


def describe_dropped(store, since, read=sources.read_posting, seconds=10800, limit=None, log=print):
    """Fetch the text of postings the rules dropped, posted since a day and in his areas, to measure what the rules lose."""
    areas = functools.partial(places.areas, store)
    rows = [dict(r) for r in store.all("""SELECT key, url, spec, title, loc FROM dropped WHERE body IS NULL AND COALESCE(note, '') != 'closed'
            AND why NOT LIKE 'place:%' AND substr(posted, -10) >= ?""", since) if areas(r['loc'])]
    random.Random(1).shuffle(rows)  # no company gets a long run of requests in a row
    for r, got in read_pages(store, rows[:limit], read, time.monotonic() + seconds, 'dropped postings', 'dropped posting pages', log):
        outcome, text, extra = got or ('not tried', '', {})
        store.count(f'dropped postings {outcome}')
        if outcome == 'ok':
            store.do('UPDATE dropped SET body = ?, note = NULL WHERE key = ?', pack(text), r['key'])
        elif got:
            store.do('UPDATE dropped SET note = ? WHERE key = ?', 'closed' if outcome == 'closed' else (extra.get('error') or 'failed')[:200], r['key'])


def describe(store, read=sources.read_posting, seconds=None, limit=None, log=print):
    areas = functools.partial(places.areas, store)
    # a listed job's page is opened on every run, so a closed one leaves the list; the rest every 6 weeks, to notice edits
    rows = store.all('''SELECT j.*, d.verdict FROM jobs j LEFT JOIN decisions d ON d.job_key = j.key LEFT JOIN boards b ON b.spec = j.spec
        WHERE j.closed IS NULL AND j.title_ok = 1 AND (j.desc_at IS NULL OR j.desc_at < CASE WHEN d.verdict IN ('yes', 'stretch') THEN ? ELSE ? END)
          AND j.spec NOT LIKE 'browser:%' AND j.url NOT LIKE 'https://jobright.ai/%' AND (j.desc_hash IS NULL OR j.url NOT LIKE 'https://app.joinhandshake.com/jobs/%')
          AND COALESCE(b.last_outcome, '') NOT IN ('blocked', 'throttled', 'missing')''', run_start(store), later(-24 * 42))
    if store.busy('handshake'):  # two programs on its site would go twice as fast as we may; the next describe opens these
        rows = [r for r in rows if r['spec'] not in (sources.lists.HANDSHAKE, sources.lists.SCHOOL)]
    old = later(-24 * 42)
    rows = [r for r in rows if r['spec'] not in sources.PAGES_NEED_BROWSER and (places.worth_reading(store, r['loc']) or not r['desc_at'] or r['desc_at'] < old)]
    rows.sort(key=lambda r: (r['verdict'] not in LISTED or not areas(r['loc']), r['desc_at'] is not None, not areas(r['loc']), r['key']))
    rows = [dict(r) for r in rows[:limit]]
    school = {r['key'] for r in rows if r['url'].startswith(sources.lists.SIGNED_IN)}  # most have a public page too: try that one
    for r in rows:
        r['url'] = r['url'].replace(sources.lists.SIGNED_IN, sources.lists.PUBLIC)
    deadline = time.monotonic() + (seconds or float('inf'))
    for r, got in read_pages(store, rows, read, deadline, 'descriptions', 'posting pages', log):
        if got is None:
            store.count('descriptions not tried')
            continue
        outcome, text, extra = got
        if outcome == 'ok' and (why := job_list(store, r, text)):
            outcome, extra = 'failed', {'error': why}
        if r['key'] in school:
            if outcome != 'ok':  # not closed: an agent opens it signed in
                store.count('only his school sees')
                continue
            store.do('UPDATE jobs SET url = ? WHERE key = ?', r['url'], r['key'])
        store.count(f'descriptions {outcome}')
        with store.tx():
            if outcome == 'ok':
                if sources.lists.is_list(r['spec']):  # a list shows only its newest jobs, so the page is what says it is still open
                    store.do('UPDATE jobs SET last_seen = ? WHERE key = ?', now(), r['key'])
                if r['desc_fails']:
                    store.count('descriptions recovered')
                loc = better_place(r['loc'], extra.get('loc'))
                if loc != r['loc']:
                    store.event('job.edited', r['key'], field='loc', before=r['loc'], after=loc)
                store.do('UPDATE jobs SET loc = ?, ends = ?, posted = ? WHERE key = ?', loc, extra.get('ends') or r['ends'],
                         extra.get('posted') if extra.get('posted') and (not r['posted'] or r['posted'].startswith('on or')) else r['posted'], r['key'])
                save_description(store, r['key'], text, 'page')
            elif outcome == 'closed':
                close(store, r['key'], "the posting's own page says it is closed")
            else:
                store.do('UPDATE jobs SET desc_fails = desc_fails + 1 WHERE key = ?', r['key'])
                store.event('description.failed', r['key'], why=extra.get('error', ''))
