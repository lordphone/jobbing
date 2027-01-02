"""python3 -m jobsearch <command>. See jobsearch/DESIGN.md."""
import argparse
import json
import random
import sys

from . import applied, collect, legacy, listing, measure, paths, places, reading, sources, titles
from .db import Busy, Store
from .decide import preferences


TOKENS = 4200  # what reading one posting cost on average in the December 25 trial


def parser():
    p = argparse.ArgumentParser(prog='jobsearch', description=__doc__)
    sub = p.add_subparsers(dest='command', required=True)

    def add(name, text):
        return sub.add_parser(name, help=text, description=text)
    c = add('collect', 'read the boards that are due')
    c.add_argument('--only', help='company names, separated by |')
    c.add_argument('--seconds', type=int, help='stop after this long; without it, every board is read')
    sn = add('seen', 'save a board an agent read in the browser')
    sn.add_argument('spec', help='the board, as sites-to-open names it')
    sn.add_argument('file', help='a JSON list of {title, loc, url, text?, date?}')
    sn.add_argument('--full', action='store_true', help='every page of the list was read')
    tx = add('texts', 'save descriptions an agent copied in the browser')
    tx.add_argument('file', help='JSON: {link: text}')
    nr = add('not-read', 'record a board the browser could not read either')
    nr.add_argument('spec')
    nr.add_argument('outcome', choices=('blocked', 'failed'), help='blocked: refused us, a CAPTCHA or a sign-in; failed: down or broken')
    nr.add_argument('why', nargs='+')
    so = add('sites-to-open', 'list the job boards an agent has to read in the browser')
    so.add_argument('--failed', action='store_true', help='those a script just failed to read, after collect')
    ss = add('save-sites', 'save the job boards agents have finished reading in the browser')
    ss.add_argument('--unfinished', action='store_true', help='also what a stopped agent left; only when none is running')
    ld = add('leads', 'list the newgrad-jobs.com jobs whose own posting an agent has to find')
    ld.add_argument('--limit', type=int)
    fd = add('found', 'save the postings agents found for leads')
    fd.add_argument('files', nargs='+', help='JSON: {id: link, or "" when the company does not list it}')
    op = add('to-open', 'list the pages an agent has to open in the browser')
    op.add_argument('--limit', type=int)
    pg = add('pages', "save the postings agents opened, copied from the agents' logs")
    pg.add_argument('logs', nargs='+')
    add('handshake', "read Handshake's postings of the last week, beside everything else")
    sc = add('school', "save what an agent read on Handshake signed in as him, copied from its log; without a log, print where the agent should stop")
    sc.add_argument('log', nargs='?')
    sc.add_argument('--problem', choices=('blocked', 'failed'), help="it didn't get that far: a bot check or sign-in page, or anything else")
    sc.add_argument('--why', help='the problem in a few words')
    d = add('describe', 'fetch missing and old descriptions')
    d.add_argument('--seconds', type=int, help='stop after this long; without it, every page is opened')
    d.add_argument('--limit', type=int)
    dd = add('describe-dropped', 'fetch the text of recent postings the rules dropped, to measure what they lose')
    dd.add_argument('--since', required=True, help='posted on or after this day, YYYY-MM-DD')
    dd.add_argument('--seconds', type=int, default=10800)
    dd.add_argument('--limit', type=int)
    e = add('export', 'write batches for agents')
    e.add_argument('kind', choices=('places', 'titles', 'jobs', 'second'))
    e.add_argument('--limit', type=int, required=True, help='most items to hand out; there is no default because agents cost money')
    e.add_argument('--catch-up', action='store_true', help='include jobs only the old search judged')
    e.add_argument('--everything', action='store_true', help='ignore the first day in settings.json and his areas')
    e.add_argument('--applied', action='store_true', help='read the jobs he applied to, to test the readers')
    i = add('import', 'check and store what agents returned')
    i.add_argument('--reader', required=True, help='the model that read them')
    pb = add('publish', 'decide again and write jobsearch/LIST.md')
    pb.add_argument('--force', action='store_true')
    add('applied-to-check', 'list the jobs an agent has to compare with his applications')
    co = add('compared', 'save what agents answered to applied-to-check')
    co.add_argument('files', nargs='+')
    rc = add('recent', 'the table of open jobs he has not applied to')
    rc.add_argument('--days', type=int, default=7, help='posted, or without a date discovered, in this many days')
    rc.add_argument('--max-tier', type=int, default=5)
    rc.add_argument('--any-location', action='store_true', help='also outside his areas; most of those no agent has read, so few are judged')
    rc.add_argument('--posted', action='store_true', help='only jobs whose own posted date is in the window')
    rc.add_argument('--all', action='store_true', help='every open one, by tier')
    rc.add_argument('--stretches', action='store_true', help='stretches too, not only good fits')
    rc.add_argument('--json', action='store_true', help='for a script')
    rc.add_argument('--out', help='write it to this file')
    r = add('report', 'what a run did')
    r.add_argument('run', nargs='?', type=int)
    add('summary', 'what happened since the boards were last read, added up')
    add('health', 'is it working? exits 1 when a measure fails')
    add('queue', 'what is waiting for agents, and boards that need a browser')
    tx1 = add('text', "print a posting's saved description")
    tx1.add_argument('url')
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
    add('undescribed', 'every open job without a description or held back from agents, and why')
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
        collect.collect(store, sources.boards(), only=set(a.only.split('|')) if a.only else None, seconds=a.seconds)
        collect.reconsider(store, preferences())
    elif a.command == 'handshake':
        collect.handshake(store, sources.boards())
        collect.reconsider(store, preferences())
    elif a.command == 'school':
        if not a.log:
            print(f'stop at {collect.school_stop()}')
            return
        collect.school(store, sources.boards(), {**collect.school_log(a.log), 'problem': a.problem, 'why': a.why})
        collect.reconsider(store, preferences())
    elif a.command == 'seen':
        with open(a.file) as f:
            collect.seen(store, sources.boards(), a.spec, json.load(f), a.full)
    elif a.command == 'texts':
        with open(a.file) as f:
            collect.texts(store, json.load(f))
    elif a.command == 'not-read':
        collect.not_read(store, sources.boards(), a.spec, a.outcome, ' '.join(a.why))
    elif a.command == 'sites-to-open':
        lists = collect.sites_to_open(store, sources.boards(), sources.pages(), a.failed)
        for i, part in enumerate(collect.by_session(lists, 0 if a.failed else paths.settings()['browser_helpers'])):
            print(f'helper {i}:' if i else 'this session:', json.dumps(part))
    elif a.command == 'save-sites':
        print('\n'.join(collect.save_sites(store, sources.boards(), a.unfinished)))
    elif a.command == 'leads':
        print('\n'.join(collect.leads(store, limit=a.limit)))
    elif a.command == 'found':
        for name in a.files:
            with open(name) as f:
                collect.found(store, json.load(f))
    elif a.command == 'to-open':
        print('\n'.join(collect.to_open(store, limit=a.limit)))
    elif a.command == 'pages':
        collect.pages(store, a.logs)
    elif a.command == 'describe':
        collect.describe(store, seconds=a.seconds, limit=a.limit)
    elif a.command == 'describe-dropped':
        collect.describe_dropped(store, a.since, seconds=a.seconds, limit=a.limit)
    elif a.command == 'export':
        prefs = None if a.everything else preferences()
        if a.kind == 'places':
            made = reading.export_places(store, preferences(), a.limit)
        elif a.kind == 'titles':
            made = reading.export_titles(store, a.limit, prefs)
        elif a.kind == 'second':
            rows = store.all("SELECT * FROM jobs j WHERE closed IS NULL AND EXISTS (SELECT 1 FROM facts f WHERE f.job_key = j.key AND f.sig = j.sig "
                             "AND f.role = 'main') AND NOT EXISTS (SELECT 1 FROM facts f WHERE f.job_key = j.key AND f.role = 'second')")
            made = reading.export_jobs(store, random.sample(rows, min(a.limit, len(rows))), 'second')
        elif a.applied:
            made = reading.export_jobs(store, store.all("SELECT * FROM jobs WHERE desc_hash IS NOT NULL AND key IN (SELECT job_key FROM labels WHERE source = 'applied') "
                                                        "AND key NOT IN (SELECT job_key FROM facts)"), limit=a.limit)
        else:
            made = reading.export_jobs(store, reading.waiting(store, a.catch_up, prefs), limit=a.limit)
        kind = 'jobs' if a.kind == 'second' else a.kind
        name = kind if kind == 'places' or not reading.judging() else f'{kind}-fit'
        print('workflow args:', json.dumps({'kind': kind, 'batches': made, 'prompt': f'{paths.REPO}/jobsearch/prompts/{name}.md'}))
    elif a.command == 'import':
        left = reading.import_batches(store, a.reader)
        collect.reconsider(store, preferences())
        if left:
            print('not returned yet:', left)
    elif a.command == 'publish':
        listing.publish(store, preferences(), force=a.force)
    elif a.command == 'applied-to-check':
        listing.redecide(store, preferences())  # jobs agents read since the last list count too
        print('\n'.join(applied.to_check(store, listing.listed(store, applied.Applications()))))
    elif a.command == 'compared':
        for name in a.files:
            applied.compared(store, name)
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
    elif a.command == 'summary':
        print(measure.summary(store))
    elif a.command == 'text':
        r = store.one('SELECT * FROM jobs WHERE key = ?', sources.key(a.url))
        if not r or not r['desc_hash']:
            print('no description saved' if r else 'this posting was never saved')
            return 1
        print(f'{r["company"]}: {r["title"]}\n{r["loc"]}\nposted {r["posted"] or "unknown"}, page last read {r["desc_at"]}'
              + (f', CLOSED {r["closed"]}' if r['closed'] else '') + f'\n\n{reading.body(store, r)}')
    elif a.command == 'recent':
        what, rows = listing.recent(store, preferences(), a.days, a.max_tier, a.any_location, a.posted, a.all, a.stretches)
        text = json.dumps(listing.as_data(rows), indent=1, ensure_ascii=False) if a.json else listing.table(what, rows)
        if a.json:
            print(what, file=sys.stderr)  # the script gets clean data; whoever runs it still sees what was left out
        if a.out:
            with open(a.out, 'w') as f:
                f.write(text + '\n')
        else:
            print(text)
    elif a.command == 'why':
        print(measure.why(store, a.url))
    elif a.command == 'title':
        print(*titles.first_cut(' '.join(a.words), students=reading.judging()), sep=': ')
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
        for r in measure.sheet(store, a.n):
            print(f'- [{r["company"]}: {r["title"]}]({r["url"]}) {r["loc"]}')
    elif a.command == 'queue':
        prefs = preferences()
        todo = reading.waiting(store, prefs=prefs)
        read = len({(r['company'], r['title'].lower(), r['desc_hash']) for r in todo})
        where, names = len(reading.waiting_places(store, prefs)), len(reading.waiting_titles(store, prefs))
        blank = sum(places.worth_reading(store, r['loc']) for r in reading.open_jobs(store, 'title_ok = 1 AND desc_hash IS NULL', prefs))
        print(f'waiting, posted since {prefs["since"]}:' if prefs['since'] else 'waiting, any posting date:')
        print(f'  locations to sort: {where:,}\n  titles to sort: {names:,}\n  descriptions to fetch: {blank:,}')
        print(f'  postings to read: {read:,}, about {read * TOKENS / 1e6:.1f} million tokens')
        print(f'  held back, their answer was refused and the description is the same: {len(reading.held(store)):,} (`undescribed` lists them)')
        print(f'{"older or " if prefs["since"] else ""}outside his areas, not read unless he asks: {len(reading.waiting(store)) - len(todo):,}')
        print('\n'.join(measure.unread_boards(store)))
    return 0


def main(argv=None):
    a = parser().parse_args(argv)
    store = Store()
    try:
        if a.command in ('report', 'summary', 'why', 'title', 'health', 'sheet', 'queue', 'recent', 'text', 'drops', 'check', 'undescribed'):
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
