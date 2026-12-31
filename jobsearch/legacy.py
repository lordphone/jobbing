"""Bring over what the old search knows: the one place that reads its files, and it changes none. Done on December 23; only an empty
database would need it again, and nothing else depends on it."""
import hashlib
import json
import os

from . import paths, sources, titles
from .collect import save_description, sync_boards
from .applied import Applications


OLD = os.path.join(paths.REPO, 'timeline', 'data')
TEXTS = os.path.join(os.environ.get('TMPDIR', '/tmp'), 'newgrad-sweep')  # descriptions the old search fetched lately


def old_text(key):
    try:
        return load(os.path.join(TEXTS, hashlib.sha1(key.encode()).hexdigest() + '.json')).get('text') or ''
    except (OSError, ValueError, AttributeError):
        return ''


def load(path):
    with open(path) as f:
        return json.load(f)


def bring_over(store, boards, data=None):
    data = data or OLD
    if store.one('SELECT 1 FROM jobs LIMIT 1'):
        raise RuntimeError('the database already has jobs')
    ledger, cover = load(os.path.join(data, 'ledger.json')), load(os.path.join(data, 'coverage.json'))
    sync_boards(store, boards)
    tier = {b.spec: b.tier for b in boards}
    with store.tx():
        for spec, c in cover.items():
            if c.get('full') and c.get('read'):
                store.do('UPDATE boards SET last_full = ?, last_ok = ?, last_try = ?, good_count = ?, last_outcome = ?, last_note = ?, secs = ? WHERE spec = ?',
                         *[c['date'] + ' 12:00:00'] * 3, c['read'], 'full', c['note'], c.get('secs'), spec)
        for old_key, e in ledger.items():
            key = sources.key(e['url'])
            if store.one('SELECT 1 FROM jobs WHERE key = ?', key):
                store.count('left behind: same posting twice')
                continue
            ok, _ = titles.state(store, e['t'], e.get('label', ''))
            person = e['by'].split(' ')[0] in ('agent', 'prior', 'review')
            if not person and (ok == 0 or not titles.in_range(e['loc'])):
                store.count('left behind: title or place')
                continue
            # a keyword script's "no" isn't carried over: those jobs are the ones a reader should see
            keep = person or e['v'] == 'yes'
            store.do('''INSERT INTO jobs (key, company, tier, spec, title, loc, url, label, posted, first_seen, last_seen, closed, closed_why,
                        title_ok, old_verdict, old_why, old_by, ends, no_sponsor) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)''',
                     key, e['c'], tier.get(e['spec'], 5), e['spec'], e['t'], e['loc'] or '', e['url'], e.get('label', ''), e['posted'] or '',
                     e['first'] + ' 12:00:00', (e['last'] or e['first']) + ' 12:00:00', e['gone'] + ' 12:00:00' if e['gone'] else None,
                     'closed in the old search' if e['gone'] else None, 1 if keep and e['v'] == 'yes' else ok,
                     e['v'] if keep and e['v'] in ('yes', 'no') else None, e['why'] if keep else None, e['by'] if keep else None,
                     e.get('ends') or '', bool(e.get('nospon')))
            store.event('job.imported', key, old_verdict=e['v'], old_by=e['by'], old_why=e['why'], first=e['first'])
            store.count('jobs brought over')
            text = old_text(old_key)
            if len(text) >= 80:
                save_description(store, key, text, 'legacy')
                store.count('descriptions brought over')
        for key, status in Applications().keys.items():
            if status not in ('draft', 'skipped') and store.one('SELECT 1 FROM jobs WHERE key = ?', key):
                store.do("INSERT INTO labels (job_key, good, why, source, at) VALUES (?, 1, ?, 'applied', datetime('now', 'localtime'))", key, status)
                store.count('applications used as labels')
