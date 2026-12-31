"""Has he applied to a job already? The tracker is applications/TRACKER.md."""
import collections
import json
import re

from . import common, paths, sources
from .collect import hand_out
from .common import norm_title as plain
from .db import now

LONG = 8  # an id this long names one posting whatever the company is called (Audible's jobs are on Amazon's site)
ID = re.compile(common.POSTING_ID)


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


def answers(store, key):
    """{application: 1 the same job, 0 not, None couldn't tell}, for the applications an agent compared this job with."""
    return {r['application']: r['same'] for r in store.all('SELECT application, same FROM compared WHERE job_key = ?', key)}


def applied_to(store, applied, job):
    """(how we know that he applied to it, or '', the applications that may be to the same job and that no agent has ruled out)."""
    if job['key'] in applied.keys:
        return 'link', []
    rows = applied.alike(job)
    said = answers(store, job['key']) if rows else {}
    if any(said.get(r['id']) == 1 for r in rows):
        return 'an agent', []
    return '', [r for r in rows if said.get(r['id']) != 0]


def to_check(store, jobs, size=60):
    """Write the listed jobs that may be ones he applied to under another link, for agents to compare. Each pair is compared once."""
    pairs = []
    for j in jobs:
        done = answers(store, j['key']) if j['maybe'] else {}
        pairs += [{'id': f'{j["key"]} = {r["id"]}', 'job': {k: j[k] for k in ('company', 'title', 'loc', 'url', 'posted', 'first_seen')},
                   'application': {**r, 'folder': f'applications/{r["id"]}'}, 'job_key': j['key']} for r in j['maybe'] if r['id'] not in done]
    pairs.sort(key=lambda p: (p['job']['company'], p['id']))
    store.count('jobs to compare with his applications', len(pairs))
    return hand_out('applied', pairs, size, '-compared.json')


def compared(store, path):
    """Save what an agent answered: {id: {"same": true, false or null, "why": "..."}}. null means it couldn't tell; the job stays listed."""
    with open(path) as f:
        got = json.load(f)
    with open(re.sub(r'-compared\.json$', '.json', path)) as f:
        asked = {p['id']: p for p in json.load(f)}
    for i, a in got.items():
        same = a.get('same') if isinstance(a, dict) else 'missing'
        if i not in asked or same not in (True, False, None) or not str(a.get('why') or '').strip():
            store.count('comparisons refused')
            continue
        key, application, why = asked[i]['job_key'], asked[i]['application']['id'], str(a['why'])[:300]
        store.do('INSERT OR REPLACE INTO compared (job_key, application, same, why, at) VALUES (?, ?, ?, ?, ?)', key, application, same, why, now())
        store.event('job.compared', key, application=application, same=same, why=why)
        store.count({True: 'already applied to', False: 'not the same job', None: 'an agent could not tell'}[same])
    store.count('comparisons not returned', len(set(asked) - set(got)))
