"""python3 -m jobsearch <command>. See jobsearch/DESIGN.md."""
import argparse
import json
import random
import sys

from . import collect, legacy, listing, measure, reading, sources, titles
from .db import Busy, Store
from .decide import preferences


def tiers(s):
    lo, _, hi = s.partition('-')
    return int(lo), int(hi or lo)


def parser():
    p = argparse.ArgumentParser(prog='jobsearch', description=__doc__)
    sub = p.add_subparsers(dest='command', required=True)

    def add(name, text):
        return sub.add_parser(name, help=text, description=text)
    c = add('collect', 'read the boards that are due')
    c.add_argument('--tier', type=tiers, default=(1, 5))
    c.add_argument('--only', help='company names, separated by |')
    c.add_argument('--force', action='store_true', help='also try boards still waiting after a failure')
    c.add_argument('--seconds', type=int, default=3600)
    sn = add('seen', 'save a board an agent read in the browser')
    sn.add_argument('spec', choices=sorted(sources.BROWSER))
    sn.add_argument('file', help='a JSON list of {title, loc, url, text?, date?}')
    sn.add_argument('--full', action='store_true', help='every page of the list was read')
    tx = add('texts', 'save descriptions an agent copied in the browser')
    tx.add_argument('file', help='JSON: {link: text}')
    op = add('to-open', 'list the pages an agent has to open in the browser')
    op.add_argument('--limit', type=int)
    pg = add('pages', "save the postings agents opened, copied from the agents' logs")
    pg.add_argument('logs', nargs='+')
    d = add('describe', 'fetch missing and old descriptions')
    d.add_argument('--seconds', type=int, default=1800)
    d.add_argument('--limit', type=int)
    dd = add('describe-dropped', 'fetch the text of recent postings the rules dropped, to measure what they lose')
    dd.add_argument('--since', required=True, help='posted on or after this day, YYYY-MM-DD')
    dd.add_argument('--seconds', type=int, default=10800)
    dd.add_argument('--limit', type=int)
    e = add('export', 'write batches for agents')
    e.add_argument('kind', choices=('titles', 'jobs', 'second'))
    e.add_argument('--limit', type=int, required=True, help='most items to hand out; there is no default because agents cost money')
    e.add_argument('--catch-up', action='store_true', help='include jobs only the old search judged')
    e.add_argument('--applied', action='store_true', help='read the jobs he applied to, to test the readers')
    i = add('import', 'check and store what agents returned')
    i.add_argument('--reader', required=True, help='the model that read them')
    pb = add('publish', 'decide again and write jobsearch/LIST.md')
    pb.add_argument('--force', action='store_true')
    r = add('report', 'what a run did')
    r.add_argument('run', nargs='?', type=int)
    add('health', 'is it working? exits 1 when a measure fails')
    add('queue', 'what is waiting for agents, and boards that need a browser')
    w = add('why', 'the full history of one posting')
    w.add_argument('url')
    t = add('title', 'what the title filter does with a title')
    t.add_argument('words', nargs='+')
    la = add('label', 'record his own judgment of a posting')
    la.add_argument('url')
    la.add_argument('good', choices=('yes', 'no'))
    la.add_argument('reason', nargs='*')
    s = add('sheet', 'postings for him to judge')
    s.add_argument('-n', type=int, default=20)
    add('undescribed', 'every open job without a description, and why')
    dr = add('drops', 'sampled titles the filter dropped, for checking by eye')
    dr.add_argument('-n', type=int, default=30)
    jd = add('judge-drop', 'say whether a sampled drop was right')
    jd.add_argument('number', type=int)
    jd.add_argument('was', choices=('right', 'wrong'))
    ck = add('check', 'check an answer file; agents run it before they return')
    ck.add_argument('batch', type=int)
    add('bring-over', 'fill an empty database from the old search')
    return p


def run(store, a):
    """Commands that change something: recorded, one at a time."""
    if a.command == 'collect':
        collect.collect(store, sources.boards(), tiers=a.tier, only=set(a.only.split('|')) if a.only else None, force=a.force, seconds=a.seconds)
    elif a.command == 'seen':
        with open(a.file) as f:
            collect.seen(store, sources.boards(), a.spec, json.load(f), a.full)
    elif a.command == 'texts':
        with open(a.file) as f:
            collect.texts(store, json.load(f))
    elif a.command == 'to-open':
        print('\n'.join(collect.to_open(store, limit=a.limit)))
    elif a.command == 'pages':
        collect.pages(store, a.logs)
    elif a.command == 'describe':
        collect.describe(store, seconds=a.seconds, limit=a.limit)
    elif a.command == 'describe-dropped':
        collect.describe_dropped(store, a.since, seconds=a.seconds, limit=a.limit)
    elif a.command == 'export':
        if a.kind == 'titles':
            made = reading.export_titles(store, a.limit)
        elif a.kind == 'second':
            rows = store.all("SELECT * FROM jobs j WHERE closed IS NULL AND EXISTS (SELECT 1 FROM facts f WHERE f.job_key = j.key AND f.sig = j.sig "
                             "AND f.role = 'main') AND NOT EXISTS (SELECT 1 FROM facts f WHERE f.job_key = j.key AND f.role = 'second')")
            made = reading.export_jobs(store, random.sample(rows, min(a.limit, len(rows))), 'second')
        elif a.applied:
            made = reading.export_jobs(store, store.all("SELECT * FROM jobs WHERE desc_hash IS NOT NULL AND key IN (SELECT job_key FROM labels WHERE source = 'applied') "
                                                        "AND key NOT IN (SELECT job_key FROM facts)"), limit=a.limit)
        else:
            made = reading.export_jobs(store, reading.waiting(store, a.catch_up), limit=a.limit)
        print('batches:', made)
    elif a.command == 'import':
        left = reading.import_batches(store, a.reader)
        if left:
            print('not returned yet:', left)
    elif a.command == 'publish':
        listing.publish(store, preferences(), force=a.force)
    elif a.command == 'label':
        if not measure.label(store, a.url, a.good == 'yes', ' '.join(a.reason)):
            print('this posting was never saved' + (', so it counts as a miss' if a.good == 'yes' else ''))
    elif a.command == 'judge-drop':
        measure.judge_drop(store, a.number, a.was == 'wrong')
    elif a.command == 'bring-over':
        legacy.bring_over(store, sources.boards())
        listing.redecide(store, preferences())


def show(store, a):
    """Commands that only look. Returns the exit code."""
    if a.command == 'report':
        print(measure.report(store, a.run))
    elif a.command == 'why':
        print(measure.why(store, a.url))
    elif a.command == 'title':
        print(*titles.first_cut(' '.join(a.words)), sep=': ')
    elif a.command == 'health':
        got = measure.health(store, preferences())
        for m in got:
            print(f'{m.state:8} {m.name}: {m.value or "-"}, target {m.target}, {m.n:,} cases' + (f'. {m.note}' if m.note else ''))
        return int(any(m.state == 'FAIL' for m in got))
    elif a.command == 'undescribed':
        for j, why in measure.undescribed(store):
            print(f'tier {j["tier"]}  {j["company"]}: {j["title"]}  ({why})  {j["url"]}')
    elif a.command == 'drops':
        for r in store.all('SELECT * FROM dropped_samples WHERE wrong IS NULL ORDER BY RANDOM() LIMIT ?', a.n):
            print(f'{r["id"]:6}  {r["company"]}: {r["title"]}  ({r["why"]})')
    elif a.command == 'check':
        done = store.one('SELECT done FROM batches WHERE id = ?', a.batch)
        bad = ['no such batch here: stop, this is the wrong folder'] if done is None else \
            ['this batch was imported already: stop, this is the wrong batch or folder'] if done['done'] else reading.check_file(a.batch)
        print('\n'.join(bad) or 'every answer passes')
        return int(bool(bad))
    elif a.command == 'sheet':
        for r in measure.sheet(store, preferences(), a.n):
            print(f'- [{r["company"]}: {r["title"]}]({r["url"]}) {r["loc"]}')
    elif a.command == 'queue':
        fresh, every = reading.waiting(store), reading.waiting(store, True)
        for name, rows in (('never read', fresh), ('judged only by the old search', [r for r in every if r['old_verdict']])):
            shown = [r for r in rows if listing.areas(r['loc'])]
            print(f'{name}: {len(rows):,}; in his areas {len(shown):,}; and tier 1-3 {sum(r["tier"] <= 3 for r in shown):,}')
        print(f'titles to sort: {len(reading.waiting_titles(store)):,}')
        for r in measure.needs_him(store):
            print(f'  needs a browser: tier {r["tier"]} {r["company"]} ({r["spec"]}): {r["last_outcome"]}, {r["last_note"]}')
        by = {}
        for company, t, page in sources.unscripted():
            by.setdefault(t, []).append(company)
        print('companies with no board a script reads: ' + ', '.join(f'tier {t}: {len(c)}' for t, c in sorted(by.items())))
    return 0


def main(argv=None):
    a = parser().parse_args(argv)
    store = Store()
    try:
        if a.command in ('report', 'why', 'title', 'health', 'sheet', 'queue', 'drops', 'check', 'undescribed'):
            return show(store, a)
        with store.run(a.command, **{k: v for k, v in vars(a).items() if k != 'command' and v not in (None, False)}) as s:
            run(s, a)
        print(measure.report(store))
        return 0
    except (Busy, listing.Held, KeyError, RuntimeError) as e:
        print(f'{type(e).__name__}: {e}', file=sys.stderr)
        return 2
    finally:
        store.close()


if __name__ == '__main__':
    sys.exit(main())
