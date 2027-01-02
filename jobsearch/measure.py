"""Is it working? Every measure has a target, a sample size and, when the sample is small, a range."""
import collections
import datetime as dt
import json
import math
import random
import statistics

from . import places, reading, sources
from .db import later, now
from .decide import LISTED, decide
from .lists import public_jobs
from .reading import facts_of

Measure = collections.namedtuple('Measure', 'name state value target n note')
FEW = 20  # below this many cases a measure is reported, but can't pass or fail


def wilson(k, n, z=1.96):
    """95% range for a share, honest for small samples."""
    if not n:
        return 0.0, 1.0
    p, d = k / n, 1 + z * z / n
    mid, half = (p + z * z / (2 * n)) / d, z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return max(0.0, mid - half), min(1.0, mid + half)


def share(name, k, n, target, note=''):
    """pass or fail only with enough cases; 'too few' and 'no data' never look like a pass."""
    if not n:
        return Measure(name, 'no data', '', f'{target:.0%}', 0, note)
    lo, hi = wilson(k, n)
    value = f'{k / n:.1%}' + (f' (95% range {lo:.0%} to {hi:.0%})' if n < 400 else '')
    return Measure(name, 'too few' if n < FEW else 'pass' if k / n >= target else 'FAIL', value, f'{target:.0%}', n, note)


def undescribed(store):
    """Every open job without a description, best companies first, each with the reason: [(job, why)]. Then those held back from agents."""
    out = []
    for j in store.all('SELECT * FROM jobs WHERE closed IS NULL AND title_ok = 1 AND desc_hash IS NULL ORDER BY tier, company, title'):
        failed = store.one("SELECT data FROM events WHERE kind = 'description.failed' AND subject = ? ORDER BY id DESC LIMIT 1", j['key'])
        board = store.one('SELECT last_outcome FROM boards WHERE spec = ?', j['spec'])
        why = ('its site has no page of its own for each job' if sources.made_up(j['url']) else
               'its site refuses scripts: an agent has to open it in the browser' if (j['spec'] or '').startswith('browser:') or j['spec'] in sources.PAGES_NEED_BROWSER or j['url'].startswith(sources.lists.SIGNED_IN) else
               f'failed {j["desc_fails"]} times: {json.loads(failed["data"]).get("why", "")}' if failed else
               f'its board is {board["last_outcome"]}' if board and board['last_outcome'] in ('blocked', 'throttled', 'missing') else 'not tried yet')
        out.append((j, why))
    return out + [(j, f'held, its answer was refused: {j["held_why"]}') for j in reading.held(store)]


def newest_labels(store, source):
    """{job key: good}, the latest label of each job."""
    return {r['job_key']: bool(r['good']) for r in store.all('SELECT job_key, good FROM labels WHERE source = ? ORDER BY id', source)}


def verdict_now(store, key, prefs):
    j = store.one('SELECT * FROM jobs WHERE key = ?', key)
    return decide(j, facts_of(store, key), prefs, places.in_range(store, j['loc'])) if j else ('missing', 'never collected', 'none')


def against_labels(store, prefs, source):
    """How his labels compare with what we decided. A good job we never saved, or dropped by its title or place, is a miss.
    Jobs still waiting for a reader, or judged only by the old search, say nothing about this system yet."""
    out = collections.Counter()
    for key, good in newest_labels(store, source).items():
        verdict, _, basis = verdict_now(store, key, prefs)
        if basis in ('facts', 'title', 'place') or verdict == 'missing':
            out[good, verdict in LISTED] += 1
        else:
            out['unread'] += 1
    return out


def outside_check(store):
    """Jobs on the public lists whose board we read in full lately: do we have them?"""
    fresh = {r['spec'].lower() for r in store.all('SELECT spec FROM boards WHERE last_full > ?', later(-48))}
    have = {r['key'] for r in store.all('SELECT key, spec FROM jobs') if not sources.lists.is_list(r['spec'])}  # the lists can't vouch for themselves
    hit, missed, uncovered = 0, [], 0
    for company, title, url in public_jobs():
        spec = sources.postings.board_of(url).lower()
        if not spec or spec not in fresh:
            uncovered += 1
        elif sources.key(url) in have:
            hit += 1
        else:
            missed.append((company, title, url))
    return hit, missed, uncovered


def health(store, prefs):
    out = []
    b = store.one('SELECT COUNT(*) n, SUM(COALESCE(last_ok, \'\') > ?) k, SUM(COALESCE(last_full, \'\') > ?) whole FROM boards WHERE active = 1', later(-48), later(-48))
    out.append(share('Boards read, last 2 days', b['k'] or 0, b['n'], 0.95, f'{b["whole"] or 0:,} of them in full'))
    d = store.one('SELECT COUNT(*) n, COUNT(desc_hash) k FROM jobs WHERE closed IS NULL AND title_ok = 1')
    out.append(share('Open jobs with a description', d['k'], d['n'], 1.0, 'see `undescribed` for the rest' if d['k'] < d['n'] else ''))
    w = [places.known(store, j['loc']) for j in store.all("SELECT j.loc FROM jobs j JOIN decisions d ON d.job_key = j.key WHERE j.closed IS NULL AND d.verdict IN ('yes', 'stretch')")]
    out.append(share('Listed jobs whose location an agent sorted', sum(x is not None for x in w), len(w), 0.99))
    a = store.one("SELECT SUM(accepted) k, SUM(accepted + refused + missing) n FROM batches WHERE kind IN ('jobs', 'second') AND done > ?", later(-24 * 30))
    out.append(share('Agent answers accepted, last 30 days', a['k'] or 0, a['n'] or 0, 0.97))
    same = total = 0
    for r in store.all("SELECT DISTINCT job_key FROM facts WHERE role = 'second'"):
        one, two = facts_of(store, r['job_key']), facts_of(store, r['job_key'], 'second')
        if one and two:
            j = store.one('SELECT * FROM jobs WHERE key = ?', r['job_key'])
            total += 1
            same += decide(j, one, prefs)[0] == decide(j, two, prefs)[0]
    out.append(share('Two readers reach the same decision', same, total, 0.90))
    him = against_labels(store, prefs, 'him')
    out.append(share('Found among jobs he labelled good', him[True, True], him[True, True] + him[True, False], 0.95))
    out.append(share('Listed jobs he agrees with', him[True, True], him[True, True] + him[False, True], 0.85))
    ap = against_labels(store, prefs, 'applied')
    out.append(share('Found among jobs he applied to', ap[True, True], ap[True, True] + ap[True, False], 0.90, 'weak evidence: the old search chose most of these'))
    hit, missed, uncovered = outside_check(store)
    out.append(share('Open jobs on public lists that we also have', hit, hit + len(missed), 0.90, f'{uncovered} more are on boards scripts don\'t read or links that hide the board'))
    # the first two days find everything already open, which says nothing about how fast new jobs are found
    lag = [(dt.date.fromisoformat(r['first_seen'][:10]) - dt.date.fromisoformat(r['posted'])).days for r in store.all(
        "SELECT posted, first_seen FROM jobs WHERE posted GLOB '????-??-??' AND posted >= ? AND first_seen > (SELECT datetime(MIN(started), '+2 days') FROM runs)", later(-24 * 14)[:10])]
    lag = [max(0, x) for x in lag]
    out.append(Measure('Days from posting to discovery (median)', 'no data' if not lag else 'too few' if len(lag) < FEW else 'pass' if statistics.median(lag) <= 1 else 'FAIL',
                       f'{statistics.median(lag):g}' if lag else '', '1', len(lag), 'jobs posted in the last 14 days'))
    s = store.one('SELECT COUNT(wrong) n, SUM(wrong) k FROM dropped_samples')
    out.append(share('Sampled title drops that were right', (s['n'] or 0) - (s['k'] or 0), s['n'] or 0, 0.98))
    return out


# ---- his labels ----
def label(store, url, good, why='', source='him'):
    """Returns whether we had saved the job. If not, the label still counts: a good job we never saved is a miss."""
    key = sources.key(url)
    saved = bool(store.one('SELECT 1 FROM jobs WHERE key = ?', key))
    store.do('INSERT INTO labels (job_key, good, why, source, at) VALUES (?, ?, ?, ?, ?)', key, good, why, source, now())
    store.event('job.labelled', key, good=good, why=why, source=source, url=url, saved=saved)
    return saved


def judge_drop(store, number, wrong):
    if not store.do('UPDATE dropped_samples SET wrong = ? WHERE id = ?', int(wrong), number).rowcount:
        raise KeyError(f'no sample {number}')
    store.event('drop.judged', f'drop:{number}', wrong=wrong)


def sheet(store, n=20, rng=None):
    """Jobs for him to judge: half we list and half we read and left out, so both kinds of mistake can show."""
    rng = rng or random.Random()
    done = set(newest_labels(store, 'him'))
    rows = [r for r in store.all("SELECT j.*, d.verdict FROM jobs j JOIN decisions d ON d.job_key = j.key WHERE d.basis = 'facts' AND j.closed IS NULL")
            if r['key'] not in done and places.areas(store, r['loc'])]
    yes, no = [r for r in rows if r['verdict'] in LISTED], [r for r in rows if r['verdict'] not in LISTED]
    picked = rng.sample(yes, min(len(yes), n - n // 2)) + rng.sample(no, min(len(no), n // 2))
    rng.shuffle(picked)  # and the sheet doesn't say which is which
    return picked


# ---- history ----
def why(store, url):
    """Everything recorded about one posting, oldest first."""
    key = sources.key(url)
    j = store.one('SELECT * FROM jobs WHERE key = ?', key)
    lines = []
    if j:
        d = store.one('SELECT * FROM decisions WHERE job_key = ?', key)
        lines += [f'{j["company"]}: {j["title"]} ({j["loc"]})', f'  key {key}, last seen {j["last_seen"]}' + (f', closed {j["closed"]}: {j["closed_why"]}' if j['closed'] else ''),
                  f'  now: {d["verdict"]}, {d["why"]} (from {d["basis"]})' if d else '  not decided yet', '']
    else:
        spec = sources.postings.board_of(url)
        b = store.one('SELECT * FROM boards WHERE lower(spec) = ?', spec.lower()) if spec else None
        lines += [f'No saved job with key {key}.', f'  its board {spec}: last tried {b["last_try"]}, {b["last_outcome"]} ({b["last_note"]})' if b else
                  '  its board is not one a script reads', "  If the board was read in full, the title or place filter dropped it: see `title <words>`."]
    for e in store.all('SELECT * FROM events WHERE subject = ? ORDER BY id', key):
        data = ', '.join(f'{k}={v}' for k, v in json.loads(e['data']).items() if v not in (None, ''))
        lines.append(f'  {e["ts"]}  run {e["run_id"]}  {e["kind"]}  {data}')
    return '\n'.join(lines)


def report(store, run_id=None):
    """What one run did, from what it recorded."""
    r = store.one('SELECT * FROM runs WHERE id = ?', run_id) if run_id else store.one("SELECT * FROM runs WHERE outcome != 'running' ORDER BY id DESC LIMIT 1")
    if not r:
        return 'no runs yet'
    took = (dt.datetime.fromisoformat(r['ended']) - dt.datetime.fromisoformat(r['started'])).seconds if r['ended'] else 0
    lines = [f'Run {r["id"]}: {r["command"]} {r["args"]}, {r["outcome"]}, {r["started"]}, {took // 60}m {took % 60}s']
    lines += [f'  {k}: {v:,}' for k, v in sorted(json.loads(r['stats']).items()) if v]
    if r['error']:
        lines += ['  error: ' + r['error'].strip().splitlines()[-1]]
    for kind, head in (('system.stopped', 'Job systems left alone'), ('list.held', 'List held')):
        for e in store.all('SELECT * FROM events WHERE run_id = ? AND kind = ?', r['id'], kind):
            lines.append(f'  {head}: {e["subject"]} {e["data"]}')
    odd = [e for e in store.all("SELECT * FROM events WHERE run_id = ? AND kind = 'board.read'", r['id']) if json.loads(e['data'])['outcome'] == 'suspicious']
    lines += [f'  Suspicious board: {e["subject"]}: {json.loads(e["data"])["note"]}' for e in odd]
    return '\n'.join(lines)


def summary(store):
    """Everything since the last time the boards were read, added up: what the skill tells him."""
    first = store.one("SELECT MAX(id) id FROM runs WHERE command = 'collect'")['id'] or 0
    runs, total = store.all('SELECT * FROM runs WHERE id >= ? ORDER BY id', first), collections.Counter()
    for r in runs:
        total.update({k: v for k, v in json.loads(r['stats']).items() if isinstance(v, (int, float)) and not k.startswith(('listed', 'open jobs:'))})
    lines = [f'Since {runs[0]["started"]}: ' + ', '.join(f'{r["command"]}{"" if r["outcome"] == "ok" else " " + r["outcome"].upper()}' for r in runs)] if runs else ['no runs yet']
    lines += [f'  {k}: {v:,}' for k, v in sorted(total.items()) if v]
    last = store.one("SELECT stats FROM runs WHERE id >= ? AND command = 'publish' AND outcome = 'ok' ORDER BY id DESC LIMIT 1", first)
    lines += [f'  {k}: {v:,}' for k, v in json.loads(last['stats']).items() if k.startswith('listed')] if last else ['  THE LIST WAS NOT UPDATED']
    lines += to_check(store)
    return '\n'.join(lines)


def to_check(store):
    """The companies this run could not read, for him to look at himself: who, why, and a link."""
    from . import collect
    boards, pages = {b.spec: b for b in sources.boards()}, sources.pages()
    rows = store.all('SELECT * FROM boards WHERE active = 1 AND COALESCE(last_ok, \'\') < ? ORDER BY company', collect.run_start(store))
    partway, cut = (store.all('SELECT * FROM boards WHERE active = 1 AND last_ok >= ? AND last_note LIKE ? ORDER BY company', collect.run_start(store), f'%; {x}: %') for x in ('blocked', 'stopped'))
    out = []
    for head, those in (('BLOCKED US', [r for r in rows if r['last_outcome'] in ('blocked', 'throttled')] + partway),
                        ('DOWN OR NOT READ', [r for r in rows if r['last_outcome'] not in ('blocked', 'throttled')]),
                        ('READ ONLY PARTLY', cut)):
        out.append(f'{head}, for him to check himself: {len(those)}')
        out += [f'  {r["company"]}: {r["last_note"] or "not tried"}: {sources.page_of(boards[r["spec"]], pages) if r["spec"] in boards else ""}' for r in those]
    pages_blocked = store.all("""SELECT company, COUNT(*) n, MIN(url) url FROM jobs WHERE closed IS NULL AND title_ok = 1 AND desc_hash IS NULL
                                 AND spec IN (SELECT spec FROM boards WHERE last_ok IS NOT NULL) GROUP BY company ORDER BY n DESC""")
    out.append(f'LIST READ, BUT NOT THESE JOB PAGES: {sum(r["n"] for r in pages_blocked)} at {len(pages_blocked)} companies')
    out += [f'  {r["company"]}: {r["n"]}, such as {r["url"]}' for r in pages_blocked]
    held = reading.held(store)
    return out + [f'HELD BACK FROM AGENTS until the description changes: {len(held)} jobs. Their last answer was refused; `undescribed` says why'] * bool(held)


def unread_boards(store):
    """Boards nobody has read in 2 days, by why, worst first."""
    out = {}
    for b in store.all("""SELECT * FROM boards WHERE active = 1 AND COALESCE(last_ok, '') < ?
                          ORDER BY fails DESC, company""", later(-48)):
        out.setdefault(b['last_outcome'] or 'never tried', []).append(b['company'])
    return [f'  boards not read in 2 days, {why}: {len(c)}: {", ".join(c)}' for why, c in out.items()]
