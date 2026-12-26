"""sweep.py apply: rewrite timeline/research/<slug>.json from the ledger, for every company whose board was read.

A board read in full decides which postings are open. A board read in part, or not at all, only adds postings: nothing
is dropped unless the posting's own page or API says it is gone. Fields the sweep knows nothing about (last cycle,
sponsorship, exclusion) keep what research found.
"""
import concurrent.futures as cf, time
from sweep import *
import jobs


def owner(spec, cs):
    """Which company a shared board's postings belong to (Salesforce's board also carries Slack and Tableau)."""
    key = re.sub(r'[^a-z0-9]', '', spec.partition(':')[2].lower())
    hit = [c for c in cs if re.sub(r'[^a-z0-9]', '', norm(re.sub(r'\(.*?\)|/.*', '', c)))[:9] in key]
    return min(hit or cs, key=lambda c: (cs.index(c)))


def out_posting(e, old):
    ends = e.get('ends') or ''
    level = 'new-grad title' if ENTRY.search(e['t']) or e.get('label', '').lower().startswith(('entry', 'college')) else 'unlabeled'
    opened = e['posted'] or (old or {}).get('opened') or f"on or before {e['first']}"
    url = e['url']
    if old and old.get('url') and pkey(old['url']) == pkey(url):
        url = old['url']  # keep the link he has already seen, so the reports don't call it a repost
    p = {'title': e['t'], 'url': url, 'location': e['loc'], 'opened': opened, 'date_source': 'job board' if e['posted'] else (old or {}).get('date_source') or 'first seen',
         'deadline': ends if ends >= DAY else (old or {}).get('deadline'), 'grad_window': (old or {}).get('grad_window'), 'live_verified': 'api',
         'level': level, 'level_basis': (e['why'] or 'reads entry-level') if level == 'unlabeled' else None, 'no_sponsorship': bool(e.get('nospon'))}
    if old and re.search(r'\d+ locations|multiple', p['location'], re.I) or not p['location']:
        p['location'] = (old or {}).get('location') or p['location']
    return p


def main():
    led, cov = load(LEDGER, {}), load(COVER, {})
    comps = load_companies()
    tier = {c['name']: c['tier'] for c in comps}
    rows = {r['Company']: r for r in csv.DictReader(open(f'{TIMELINE}/sources.csv'))}
    by_spec = {}
    for k, e in led.items():
        by_spec.setdefault(e['spec'], []).append(k)
    live, boards = set(), {}  # keys on any board today; {company: [(spec, coverage, is this its own board)]}
    for s, cs in specs().items():
        c0 = cov.get(s) or {}
        if c0.get('date') != DAY or not c0.get('read'):
            continue
        live |= set(load(os.path.join(CACHE_DIR, 'live-' + hashlib.sha1(s.encode()).hexdigest() + '.json'), []))
        own = owner(s, cs)
        for c in cs:
            boards.setdefault(c, []).append((s, c0, c == own))
    plan, check = [], {}
    for c, bs in boards.items():
        f = f'{TIMELINE}/research/{slug(c)}.json'
        old = load(f, {})
        olds = {}
        for p in (old.get('postings') or []) if old.get('status') == 'open' else []:
            if isinstance(p, dict) and p.get('url'):
                k = pkey(p['url'])
                m = re.search(r'/(\d{7,10})/?$', p['url'])
                olds['gh:' + m[1] if k not in led and m and 'gh:' + m[1] in led else k] = p
        cand = [k for s, _, own in bs if own for k in by_spec.get(s, [])]
        yes = {k for k in cand if led[k]['v'] == 'yes' and not led[k]['gone']} | \
              {k for k in olds if k in led and led[k]['v'] == 'yes' and k in live}
        for k in olds:
            if k not in yes and not (k in led and led[k]['v'] == 'no') and not (k in live and k in led):
                check[(c, k)] = olds[k]['url']
        plan.append((c, bs, f, old, olds, yes, cand))

    def state(u):
        for pause in (2, 6, 0):
            try:
                p = jobs.posting(u)
            except Exception:
                return 'noapi'
            if p != 'failed':
                return 'live' if isinstance(p, dict) else p
            time.sleep(pause)
        return 'failed'
    with cf.ThreadPoolExecutor(16) as ex:
        states = dict(zip(check, ex.map(state, check.values())))
    n = {'files': 0, 'open': 0, 'kept unverified': 0, 'gone': 0, 'ruled out': 0}
    for c, bs, f, old, olds, yes, cand in plan:
        full = all(c0.get('full') for _, c0, _ in bs)
        main_spec = (rows.get(c) or {}).get('jobs.py spec') or bs[0][0]
        posts, dropped = [], []
        for k in sorted(yes, key=lambda k: led[k]['t']):
            posts.append(out_posting(led[k], olds.get(k)))
        for k, p in olds.items():
            if k in yes:
                continue
            e, st, home = led.get(k), states.get((c, k)), board_of(p['url']).lower()
            c0 = next((c0 for s, c0, _ in bs if s.lower() == home), None if home else bs[0][1])
            twin = next((led[y]['url'] for y in yes if led[y]['t'].lower() == p['title'].lower()), '')
            if e and e['v'] == 'no':
                dropped.append({'url': p['url'], 'reason': f'ruled out: {e["why"]}'})
                n['ruled out'] += 1
            elif st in ('closed', 'missing') or (st == 'noapi' and c0 and c0.get('full') and k not in live):
                dropped.append({'url': p['url'], 'reason': f'reposted: {twin}' if twin else f'gone: the board says {st}' if st != 'noapi' else
                                f'gone: not among the {c0["read"]} postings on its board'})
                n['gone'] += 1
                if e:
                    e['gone'] = e['gone'] or DAY
            else:
                ok = st == 'live' or k in live
                posts.append({**p, 'live_verified': 'api' if ok else p.get('live_verified') or 'no'})
                n['kept unverified'] += not ok
        prev = old.get('status')
        status = 'open' if posts else 'closed' if prev in ('open', 'closed') else prev if prev in ('excluded', 'not_yet', 'leftover_2026') else \
            'no_program_found' if full else prev or 'unknown'
        if status != 'open' and prev != 'open' and not posts:
            posts, dropped = old.get('postings') or [], old.get('dropped') or []  # what an excluded or last-cycle company has on file stays
        if status == 'open' and prev != 'open':  # what a company that wasn't open had on file and no longer counts
            have = {pkey(x['url']) for x in posts + dropped if x.get('url')}
            dropped += [{'url': x['url'], 'reason': 'ruled out: ' + ((led.get(pkey(x['url'])) or {}).get('why') or f'on file while the company was {prev}')}
                        for x in old.get('postings') or [] if isinstance(x, dict) and x.get('url') and pkey(x['url']) not in have]
        if old.get('checked') == DAY:  # a second apply, or one after agents: keep the reasons already recorded today
            have = {pkey(x['url']) for x in posts + dropped if x.get('url')}
            dropped = dropped + [x for x in old.get('dropped') or [] if isinstance(x, dict) and x.get('url') and pkey(x['url']) not in have]
        wait = sum(1 for k in cand if led[k]['v'] == 'ask' and not led[k]['gone'])
        note = '; '.join(f'{s}: {c0["note"]}' for s, c0, _ in bs)
        d = {**old, 'company': c, 'tier': tier.get(c), 'checked': DAY, 'status': status, 'postings': posts, 'dropped': dropped,
             'last_cycle_opened': old.get('last_cycle_opened'), 'last_cycle_basis': old.get('last_cycle_basis'),
             'excluded_reason': old.get('excluded_reason') if status == 'excluded' else None, 'no_sponsorship': bool(old.get('no_sponsorship')),
             'jobs_page': old.get('jobs_page') or (rows.get(c) or {}).get('Jobs page') or '', 'jobs_spec': main_spec,
             'jobs_spec_basis': old.get('jobs_spec_basis') or f'{main_spec} is the board its careers page uses',
             'evidence': f"{DAY} sweep of {note}. {sum(1 for k in cand if not led[k]['gone'])} possible software jobs, {len(posts)} counted"
                         + (f', {wait} not judged yet' if wait else '') + '.', 'confidence': 'high' if full and not wait else 'medium'}
        json.dump(d, open(f, 'w'), indent=2, ensure_ascii=False)
        n['files'] += 1
        n['open'] += bool(posts)
    save(LEDGER, led)
    print(f'apply: {n}')
