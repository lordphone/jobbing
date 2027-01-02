"""Hand work to agents and check what comes back. An answer is refused unless it is complete and its quotes are real."""
import collections
import datetime as dt
import json
import os
import re

from . import collect, common, paths, places, sources, titles
from .db import later, now, unpack

PROMPT = 4            # raise it when a file in prompts/ changes what a field means
SIZES = {'jobs': 30, 'second': 30, 'titles': 400, 'places': 200}
EXPIRES = 12          # hours before work an agent never returned is handed out again
TEXT = 7000           # characters of a posting always sent; requirement lines after that are added
ENUMS = {'role': ('software', 'adjacent', 'hardware', 'other'), 'level': ('senior', 'junior', 'unclear'),
         'citizenship': ('required', 'preferred', 'none'), 'clearance': ('required', 'preferred', 'none'),
         'sponsorship': ('yes', 'no', 'unstated')}
SILENT = {'level': 'unclear', 'citizenship': 'none', 'clearance': 'none', 'sponsorship': 'unstated'}
FITS = ('good', 'stretch', 'no')
WORDS = 'zero one two three four five six seven eight nine ten eleven twelve'.split()


def folder(way):
    d = os.path.join(paths.VAR, 'batches', way)
    os.makedirs(d, exist_ok=True)
    return d


# ---- handing out ----
def shorten(text):
    """The start of the posting, and any later sentence about requirements or eligibility."""
    if len(text) <= TEXT:
        return text
    late = [s for s in sources.postings.sentences(text[TEXT:]) if sources.postings.KEEP.search(s)]
    return text[:TEXT] + ' [...] ' + ' '.join(late)


def in_flight(store):
    """Job keys and titles an agent is working on now."""
    rows = store.all('SELECT items FROM batches WHERE done IS NULL AND made > ?', later(-EXPIRES))
    return {k for r in rows for x in json.loads(r['items']).values() for k in x['keys']}


def rank(store, job):
    return (not places.areas(store, job['loc']), [-ord(c) for c in common.posted_or_found(job)], job['key'])


def open_jobs(store, where, prefs=None):
    """Open jobs that match. With prefs, only the recent ones agents read, when the settings name a first day."""
    recent = f'AND {collect.RECENT}' if prefs and prefs['since'] else ''
    return store.db.execute(f'SELECT * FROM jobs j WHERE closed IS NULL AND {where} {recent}', collect.window(prefs) if recent else {}).fetchall()


def waiting(store, catch_up=False, prefs=None):
    """Open jobs with a description no reader has seen. catch_up adds those only the old search judged. With prefs, only recent
    ones in his areas or whose place nobody knows yet."""
    rows = open_jobs(store, f'''title_ok = 1 AND desc_hash IS NOT NULL {'' if catch_up else 'AND old_verdict IS NULL'}
        AND NOT EXISTS (SELECT 1 FROM facts f WHERE f.job_key = j.key AND f.role = 'main' AND f.sig = j.sig)
        AND NOT EXISTS (SELECT 1 FROM held h WHERE h.job_key = j.key AND h.desc_hash = j.desc_hash)''', prefs)
    ok = places.worth_reading if prefs else places.in_range
    return sorted((r for r in rows if ok(store, r['loc'])), key=lambda r: rank(store, r))


def held(store):
    """Open jobs whose answer was refused and whose description hasn't changed since, each with why: no agent gets them again until it does."""
    return store.all('''SELECT j.*, h.why held_why FROM jobs j JOIN held h ON h.job_key = j.key AND h.desc_hash = j.desc_hash
        WHERE j.closed IS NULL AND j.title_ok = 1
          AND NOT EXISTS (SELECT 1 FROM facts f WHERE f.job_key = j.key AND f.role = 'main' AND f.sig = j.sig) ORDER BY j.tier, j.company, j.title''')


def waiting_titles(store, prefs=None):
    out, ok = {}, places.worth_reading if prefs else places.in_range
    rows = open_jobs(store, 'title_ok IS NULL', prefs)
    for r in sorted(rows, key=lambda r: rank(store, r)):
        if ok(store, r['loc']):
            out.setdefault(titles.clean(r['title']), r)
    if prefs and prefs['judging'] == 'fit':  # and those keywords would turn down: an agent sorts every title
        said, fits = {r['title'] for r in store.all('SELECT title FROM titles')}, {}
        for r in collect.set_aside(store, prefs):
            t, loc = titles.clean(r['title']), r['loc']
            if t in said or t in out:
                continue
            if loc not in fits:  # "3 Locations" may include one of his
                fits[loc] = ok(store, loc) or places.known(store, loc) is None and sources.postings.place(loc) == 'maybe'
            if fits[loc] and titles.parked(r['title'], r['label']):
                out[t] = r
    return out


def waiting_places(store, prefs):
    """Location texts no agent has sorted, listed jobs first: of listed jobs, of the other jobs, and of postings set aside."""
    rows = store.all("SELECT j.loc FROM jobs j JOIN decisions d ON d.job_key = j.key WHERE j.closed IS NULL AND d.verdict IN ('yes', 'stretch')")
    rows += open_jobs(store, 'COALESCE(title_ok, 1) = 1', prefs)
    if prefs['judging'] == 'fit':  # every place, except those only of titles an agent said no to
        no = {r['title'] for r in store.all('SELECT title FROM titles WHERE ok = 0')}
        rows += [r for r in collect.set_aside(store, prefs) if titles.clean(r['title']) not in no]
    else:
        rows += collect.dropped_lately(store, prefs)
    return [t for t in dict.fromkeys(places.clean(r['loc']) for r in rows) if t and places.known(store, t) is None]


def body(store, job):
    return unpack(store.one('SELECT body FROM descriptions WHERE hash = ?', job['desc_hash'])['body'])


def make_batch(store, kind, payload, items):
    n = store.do('INSERT INTO batches (run_id, kind, items, made) VALUES (?, ?, ?, ?)', store.run_id, kind, json.dumps(items), now()).lastrowid
    with open(os.path.join(folder('in'), f'{n}.json'), 'w') as f:
        json.dump(payload, f, indent=1, ensure_ascii=False)
    store.event('batch.made', f'batch:{n}', what=kind, items=len(items))
    return n


def export_jobs(store, rows, kind='jobs', limit=None):
    """One item per distinct posting: the same text under the same title in ten cities is read once."""
    busy, groups = in_flight(store), {}
    for r in rows:
        if r['key'] not in busy:
            groups.setdefault((r['company'], r['title'].lower(), r['desc_hash']), []).append(r)
    chosen, made = list(groups.values())[:limit], []
    for i in range(0, len(chosen), SIZES[kind]):
        part = chosen[i:i + SIZES[kind]]
        payload = [{'id': g[0]['key'], 'company': g[0]['company'], 'title': g[0]['title'], 'location': g[0]['loc'][:200],
                    **({'label': g[0]['label']} if g[0]['label'] else {}),
                    **({'location_unknown': True} if any(places.unknown(store, r['loc']) for r in g) else {}), 'text': shorten(body(store, g[0]))} for g in part]
        made.append(make_batch(store, kind, payload, {g[0]['key']: {'keys': [r['key'] for r in g], 'hash': g[0]['desc_hash'],
                                                                      'unplaced': any(places.unknown(store, r['loc']) for r in g)} for g in part}))
    store.count('postings handed out', len(chosen))
    return made


def export_places(store, prefs, limit=None):
    busy = in_flight(store)
    todo, made = [t for t in waiting_places(store, prefs) if t not in busy][:limit], []
    for i in range(0, len(todo), SIZES['places']):
        part = todo[i:i + SIZES['places']]
        made.append(make_batch(store, 'places', [{'id': n, 'location': t[:3000]} for n, t in enumerate(part)], {str(n): {'keys': [t]} for n, t in enumerate(part)}))
    store.count('locations handed out', len(todo))
    return made


def export_titles(store, limit=None, prefs=None):
    busy = in_flight(store)
    todo = [(t, r) for t, r in waiting_titles(store, prefs).items() if t not in busy][:limit]
    made = []
    for i in range(0, len(todo), SIZES['titles']):
        part = todo[i:i + SIZES['titles']]
        made.append(make_batch(store, 'titles', [{'id': n, 'title': r['title'], 'company': r['company']} for n, (t, r) in enumerate(part)],
                               {str(n): {'keys': [t]} for n, (t, r) in enumerate(part)}))
    store.count('titles handed out', len(todo))
    return made


# ---- checking answers ----
def flat(s):
    s = re.sub(r'[\u2018\u2019\u02bc`]', "'", str(s))
    s = re.sub(r'[\u201c\u201d]', '"', s)
    s = re.sub(r'[\u2010-\u2015\u2212]', '-', s)
    return re.sub(r'\s+', ' ', s).strip().lower()


def found(quote, source):
    """True when every part of the quote (split at an ellipsis) is in the posting, in order."""
    at, source = 0, flat(source)
    parts = [p.strip(' .,;:"') for p in re.split(r'\.\.\.|\u2026|\[\.\.\.\]', flat(quote))]
    parts = [p for p in parts if p]
    for p in parts:
        i = source.find(p, at)
        if i < 0:
            return False
        at = i + len(p)
    return bool(parts)


def problem(a, source, judged=False, unplaced=False):
    """Why an answer can't be accepted, or ''. judged: it must give its own judgment. unplaced: it must say where the job is."""
    if judged and (a.get('fit') not in FITS or not str(a.get('fit_why') or '').strip()):
        return f'fit is {a.get("fit")!r}' if a.get('fit') not in FITS else 'fit_why is missing'
    if unplaced and 'place' not in a:
        return 'place is missing: give the words, or null'
    if unplaced and a['place'] is not None and not (isinstance(a['place'], str) and 0 < len(a['place'].split()) <= 20 and found(a['place'], source)):
        return 'place is not in the posting'
    for name, allowed in ENUMS.items():
        if a.get(name) not in allowed:
            return f'{name} is {a.get(name)!r}'
    for name in ('new_grad', 'internship', 'phd_only'):
        if not isinstance(a.get(name), bool):
            return f'{name} is not true or false'
    y = a.get('min_years', 'absent')
    if not (y is None or isinstance(y, int) and not isinstance(y, bool) and 0 <= y <= 30):
        return f'min_years is {y!r}'
    if not isinstance(a.get('class_years'), list) or not all(isinstance(c, int) and 2020 <= c <= 2035 for c in a['class_years']):
        return 'class_years is not a list of years'
    if not isinstance(a.get('skills'), list) or not str(a.get('work') or '').strip():
        return 'skills or work is missing'
    if a.get('deadline') is not None:
        try:
            dt.date.fromisoformat(a['deadline'])
        except (TypeError, ValueError):
            return f'deadline is {a["deadline"]!r}'
    quotes = a.get('quotes')
    if not isinstance(quotes, dict):
        return 'quotes is missing'
    need = [n for n, quiet in SILENT.items() if a[n] != quiet] + ['new_grad'] * a['new_grad'] + ['min_years'] * (y is not None)
    for name in need:
        if not quotes.get(name):
            return f'no quote for {name}'
        if not found(quotes[name], source):
            return f'the quote for {name} is not in the posting'
    said = flat(quotes.get('min_years') or '')
    if y and not re.search(rf'(?<![\d.]){y}(?!\d|\.[1-9])|(?<![\d.]){y - 1}\.[1-9]' + (rf'|\b{WORDS[y]}\b' if y < len(WORDS) else ''), said):
        return f'the quote for min_years does not say {y}'
    return ''


def load_answers(path):
    """{id: answer}, or None when the file is missing or isn't a JSON list."""
    try:
        with open(path) as f:
            got = json.load(f)
    except (OSError, ValueError):
        return None
    return {str(a.get('id')): a for a in got if isinstance(a, dict)} if isinstance(got, list) else None


def check_file(number):
    """What an agent runs on its own output before it returns: every problem, so it can fix them."""
    with open(os.path.join(folder('in'), f'{number}.json')) as f:
        items = json.load(f)
    got = load_answers(os.path.join(folder('out'), f'{number}.json'))
    if got is None:
        return ['the output is missing or is not a JSON list']
    out = [f'{i}: not an id in the input' for i in set(got) - {str(x['id']) for x in items}]
    for x in items:
        a = got.get(str(x['id']))
        if a is None:
            out.append(f'{x["id"]}: no answer')
        elif 'text' not in x and 'location' in x:
            out += [f'{x["id"]}: {why}'] * bool(why := places.problem(a))
        elif 'text' not in x:
            out += [f'{x["id"]}: ok is not true or false'] * (not isinstance(a.get('ok'), bool))
        elif not a.get('unreadable') and (why := problem(a, ' '.join((x['title'], x.get('label', ''), x['text'])), judging(), bool(x.get('location_unknown')))):
            out.append(f'{x["id"]}: {why}')
    return out


def judging():
    return paths.settings()['judging'] == 'fit'


def accept_place(store, loc, a, reader):
    why = places.problem(a)
    if why:
        store.event('answer.refused', f'place:{loc}', why=why, reader=reader)
        return 'refused'
    places.save(store, loc, a, reader, now())
    store.event('place.sorted', f'place:{loc}', where=a['where'], areas=a['areas'], reader=reader)
    return 'accepted'


def import_batches(store, reader):
    """Store every answer that passes, for each batch that has an output file. A refused posting waits for a new description (`held`); what is missing goes back in the queue."""
    left, unsorted = [], collections.defaultdict(list)
    for r in store.all('SELECT key, title FROM jobs WHERE title_ok IS NULL'):
        unsorted[titles.clean(r['title'])].append(r['key'])
    for b in store.all('SELECT * FROM batches WHERE done IS NULL ORDER BY id'):
        got = load_answers(os.path.join(folder('out'), f'{b["id"]}.json'))
        if got is None:
            left.append(b['id'])
            continue
        items, tally = json.loads(b['items']), {'accepted': 0, 'refused': 0, 'missing': 0}
        with store.tx():
            for i, item in items.items():
                a = got.get(i)
                if a is None:
                    result = 'missing'
                elif b['kind'] == 'places':
                    result = accept_place(store, item['keys'][0], a, reader)
                elif b['kind'] == 'titles':
                    result = accept_title(store, item['keys'][0], a, reader, unsorted)
                else:
                    result = accept_job(store, item, a, reader, 'second' if b['kind'] == 'second' else 'main')
                tally[result] += 1
            store.do('UPDATE batches SET done = ?, accepted = ?, refused = ?, missing = ? WHERE id = ?', now(), *tally.values(), b['id'])
            store.event('batch.done', f'batch:{b["id"]}', what=b['kind'], reader=reader, **tally)
        for name, n in tally.items():
            store.count(f'answers {name}', n)
    store.count('batches not returned', len(left))
    return left


def accept_title(store, title, a, reader, unsorted):
    if not isinstance(a.get('ok'), bool):
        store.event('answer.refused', f'title:{title}', why='ok is not true or false', reader=reader)
        return 'refused'
    why = str(a.get('why') or 'sorted by an agent')[:100]
    store.do('INSERT OR REPLACE INTO titles (title, ok, why, reader, at) VALUES (?, ?, ?, ?, ?)', title, a['ok'], why, reader, now())
    for k in unsorted.get(title, ()):
        store.do('UPDATE jobs SET title_ok = ? WHERE key = ?', a['ok'], k)
        store.event('title.sorted', k, ok=a['ok'], why=why, reader=reader)
    return 'accepted'


def accept_job(store, item, a, reader, role):
    rows = [store.one('SELECT * FROM jobs WHERE key = ?', k) for k in item['keys']]
    same = [r for r in rows if r['desc_hash'] == item['hash']]
    for r in rows:
        if r not in same:
            store.event('answer.refused', r['key'], why='the posting changed while it was being read', reader=reader)
    if not same:
        return 'refused'
    rows = same
    if a.get('unreadable'):
        why = str(a['unreadable'])[:200]
    else:
        why = problem(a, ' '.join((rows[0]['title'], rows[0]['label'], body(store, rows[0]))), judging(), item.get('unplaced', False))
    for r in rows:
        if why:
            store.event('answer.refused', r['key'], why=why, reader=reader)
            if role == 'main':
                store.do('INSERT OR REPLACE INTO held (job_key, desc_hash, why, at) VALUES (?, ?, ?, ?)', r['key'], r['desc_hash'], why, now())
            continue
        data = json.dumps({k: v for k, v in a.items() if k != 'id'}, ensure_ascii=False)
        store.do('INSERT INTO facts (job_key, sig, desc_hash, reader, prompt, role, at, data) VALUES (?, ?, ?, ?, ?, ?, ?, ?)',
                 r['key'], r['sig'], r['desc_hash'], reader, PROMPT, role, now(), data)
        store.event('job.read', r['key'], reader=reader, role=role)
        if a.get('place') and places.unknown(store, r['loc']):  # the posting's own words; an agent sorts them next, like any location
            store.do('UPDATE jobs SET loc = ? WHERE key = ?', a['place'].strip(), r['key'])
            store.event('job.edited', r['key'], field='loc', before=r['loc'], after=a['place'].strip(), why='the posting says where')
            store.count('locations found in the posting')
    return 'refused' if why else 'accepted'


def facts_of(store, key, role='main'):
    """The newest facts for the posting as it reads now; older wording doesn't count."""
    r = store.one('SELECT f.data FROM facts f JOIN jobs j ON j.key = f.job_key AND j.sig = f.sig '
                  'WHERE f.job_key = ? AND f.role = ? ORDER BY f.id DESC LIMIT 1', key, role)
    return json.loads(r['data']) if r else None
