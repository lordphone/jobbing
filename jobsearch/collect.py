"""Read job boards and save what they show. A failed read never changes a job."""
import collections
import concurrent.futures as cf
import functools
import hashlib
import json
import os
import random
import re
import threading
import time

from . import paths, places, sources, titles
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
    o = sources.old
    keep = {re.sub(r'\W+', ' ', x).strip().lower() for x in o.sentences(text)
            if any(p.search(x) for p in (o.KEEP, o.ELIG, o.NOSPONSOR, o.DEADLINE, o.DUTIES, o.CODE))}
    return hashlib.sha256('\n'.join([title.lower(), *sorted(keep)]).encode()).hexdigest()[:20]


COUNTRY = re.compile(r'\W*(canada|united states( of america)?|u\.?s\.?a?\.?|north america)\W*', re.I)


def better_place(have, new):
    """The new place, unless it says less than the one we have ("Canada" for "Toronto, ON, Canada")."""
    if not have or not new:
        return new or have
    less = sources.old.place(new) == 'maybe' or COUNTRY.fullmatch(new) or set(words(new)) < set(words(have))
    return have if less else new


RELATED = re.compile(r'\b(?:related|similar|recommended|other open) (?:jobs|positions|openings|roles)\b', re.I)
SHORTER = 0.5  # a new text under this share of the one we have is a summary, not an edit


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
            if sources.old.req_hash(row['title'], before) != sources.old.req_hash(row['title'], text):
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
        loc = j['loc'] if moved and not (sources.old.place(j['loc']) == 'maybe' and row['loc']) else row['loc']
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
    with store.tx():
        for r in dropped_lately(store, prefs):
            if not places.in_range(store, r['loc']):
                continue
            save_job(store, sources.Board(r['spec'], r['company'], r['tier']),
                     {'title': r['title'], 'loc': r['loc'], 'url': r['url'], 'label': r['label'], 'date': r['posted'], 'text': unpack(r['body']) if r['body'] else ''}, samples)
            store.do('UPDATE jobs SET first_seen = ?, last_seen = ? WHERE key = ?', r['first_seen'], r['last_seen'], r['key'])
            store.do('DELETE FROM dropped WHERE key = ?', r['key'])
            store.count('dropped postings taken back')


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
        seen = {save_job(store, board, j, samples) for j in jobs if j.get('url') and j.get('title')}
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


def collect(store, boards, read=sources.read_board, only=None, seconds=None, pause=45, log=print):
    """Read every board, then give the ones that failed for a passing reason a second, slower try."""
    sync_boards(store, boards)
    rows = {r['spec']: r for r in store.all('SELECT * FROM boards WHERE active = 1')}
    boards = [b for b in boards if sources.kind(b.spec) != 'browser']
    todo = [b for b in boards if not only or only & {b.company, *b.names}]
    todo = sorted(todo,
                  # slow boards first, but quick ones first where one at a time is read, so a huge board can't use up the time
                  key=lambda b: (rows[b.spec]['secs'] or 5) * (1 if sources.WORKERS.get(sources.kind(b.spec)) == 1 else -1))
    breaker, samples, deadline = Breaker(), Samples(), time.monotonic() + (seconds or float('inf'))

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
    samples.save(store)


# ---- descriptions that the board's list doesn't include ----
def seen(store, boards, spec, jobs, full):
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
    outcome = save_read(store, board, 'full' if full else 'partial', jobs, f'read {len(jobs)} in the browser', 0, samples)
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


def sites_to_open(store, boards, pages, size=8):
    """Write lists of the job boards an agent has to read in the browser, because no script can or the script just failed.
    One list per agent, each with different sites."""
    sync_boards(store, boards)
    rows = {r['spec']: r for r in store.all('SELECT * FROM boards WHERE active = 1')}
    due = []
    for b in boards:
        r, page = rows[b.spec], sources.page_of(b, pages)
        stale = (r['last_ok'] or '') < run_start(store)
        if stale and page and (sources.kind(b.spec) == 'browser' or r['last_outcome'] in REFUSED):
            due.append((b, page))
    folder = os.path.join(paths.VAR, 'browser', 'sites')
    os.makedirs(folder, exist_ok=True)
    for old in os.listdir(folder):
        os.remove(os.path.join(folder, old))
    host = lambda x: re.sub(r'^https?://(?:www\.)?([^/]+).*', r'\1', x[1])
    due.sort(key=host)  # one agent per site
    made, group = [], []
    for i, x in enumerate(due):
        group.append({'spec': x[0].spec, 'company': x[0].company, 'page': x[1],
                      'save_to': os.path.join(folder, 'read-' + re.sub(r'\W+', '-', x[0].spec) + '.json')})
        if i + 1 == len(due) or len(group) >= size and host(due[i + 1]) != host(x):
            made.append(os.path.join(folder, f'list-{len(made) + 1}.json'))
            with open(made[-1], 'w') as f:
                json.dump(group, f, indent=1, ensure_ascii=False)
            group = []
    store.count('sites to open', len(due))
    return made


def texts(store, found):
    """Save descriptions an agent copied in the browser: {link: text}, or "CLOSED" when the page itself says so."""
    for url, text in found.items():
        row = store.one('SELECT * FROM jobs WHERE key = ?', sources.key(url))
        if row is None or not isinstance(text, str) or text != 'CLOSED' and len(text) < 300:
            store.count('descriptions refused')
            store.event('description.refused', url, why='no such job' if row is None else 'too short')
            continue
        with store.tx():
            if text == 'CLOSED':
                close(store, row['key'], "the posting's own page says it is closed")
            else:
                save_description(store, row['key'], text, 'page')
            store.count('descriptions closed' if text == 'CLOSED' else 'descriptions ok')


def to_open(store, size=40, limit=None):
    """Write lists of the pages an agent has to open: listed jobs whose page a script just couldn't check, then jobs without a
    description on sites that refuse scripts or that a script tried and couldn't read."""
    areas = functools.partial(places.areas, store)
    rows = store.all("""SELECT * FROM jobs WHERE closed IS NULL AND title_ok = 1 AND desc_hash IS NULL AND (spec LIKE 'browser:%' OR spec = 'ibm:' OR desc_fails > 0
                        OR spec IN (SELECT subject FROM events WHERE kind = 'system.stopped' AND ts > ?))""", later(-24))
    check = [r for r in store.all("""SELECT j.* FROM jobs j JOIN decisions d ON d.job_key = j.key LEFT JOIN boards b ON b.spec = j.spec
        WHERE j.closed IS NULL AND d.verdict IN ('yes', 'stretch') AND j.desc_hash IS NOT NULL AND j.desc_at < ? AND j.spec NOT LIKE 'browser:%'
          AND (j.desc_fails > 0 OR b.last_outcome IN ('blocked', 'throttled', 'missing')
               OR j.spec IN (SELECT subject FROM events WHERE kind = 'system.stopped' AND ts > ?))""", run_start(store), later(-24))
             if areas(r['loc']) and r['spec'] not in sources.PAGES_NEED_BROWSER]
    rows.sort(key=lambda r: (r['posted'] or r['first_seen'])[-10:], reverse=True)
    rows.sort(key=lambda r: not areas(r['loc']))
    rows = check + rows
    folder = os.path.join(paths.VAR, 'browser', 'todo')
    os.makedirs(folder, exist_ok=True)
    for old in os.listdir(folder):
        os.remove(os.path.join(folder, old))
    rows, made = rows[:limit], []
    for i in range(0, len(rows), size):
        made.append(os.path.join(folder, f'{i // size + 1}.json'))
        with open(made[-1], 'w') as f:
            json.dump([{'title': r['title'], 'url': r['url']} for r in rows[i:i + size]], f, indent=1, ensure_ascii=False)
    store.count('pages to open', len(rows))
    return made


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
                        with store.tx():
                            if got == 'closed':
                                close(store, row['key'], "the posting's own page says it is closed")
                            elif got:
                                save_description(store, row['key'], got, 'page')
                            else:
                                store.event('description.refused', row['key'], why='the page does not show this job')
                            store.count('pages closed' if got == 'closed' else 'pages saved' if got else 'pages refused')


def read_pages(store, todo, read, deadline, what, pages, log):
    """Open each posting's own page. Yields (row, answer), or (row, None) when it wasn't tried. A company or a job system whose
    pages keep failing is left alone for the rest of the run."""
    systems = Breaker(dict.fromkeys(sources.WORKERS, 2 * POSTING_FAILS), bad=('failed',))  # more than one company can use up alone
    boards = Breaker({}, bad=('failed',), default=POSTING_FAILS)  # one company's pages can fail while its job system is fine

    def one(r):
        if r['spec'] in sources.PAGES_NEED_BROWSER or not boards.allows(r['spec']):
            return None
        got = read(r['url'], r['spec'], r['title'])
        if r['spec']:
            boards.record(r['spec'], got[0])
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
          AND j.spec NOT LIKE 'browser:%'
          AND COALESCE(b.last_outcome, '') NOT IN ('blocked', 'throttled', 'missing')''', run_start(store), later(-24 * 42))
    old = later(-24 * 42)
    rows = [r for r in rows if r['spec'] not in sources.PAGES_NEED_BROWSER and (places.worth_reading(store, r['loc']) or not r['desc_at'] or r['desc_at'] < old)]
    rows.sort(key=lambda r: (r['verdict'] not in LISTED or not areas(r['loc']), r['desc_at'] is not None, not areas(r['loc']), r['key']))
    deadline = time.monotonic() + (seconds or float('inf'))
    for r, got in read_pages(store, [dict(r) for r in rows[:limit]], read, deadline, 'descriptions', 'posting pages', log):
        if got is None:
            store.count('descriptions not tried')
            continue
        outcome, text, extra = got
        store.count(f'descriptions {outcome}')
        with store.tx():
            if outcome == 'ok':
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
