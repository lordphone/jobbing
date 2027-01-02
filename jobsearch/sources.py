"""Everything that touches the network, behind two calls, so the rest can be tested without it."""
import collections
import csv
import json
import os
import re

from . import boardread, common, eightfold, lists, paths, postings, websites

Board = collections.namedtuple('Board', 'spec company tier names', defaults=((),))

# Every customer of these sits behind one shared limit: one refusal speaks for all of them.
SHARED = {'eightfold': 1, 'avt': 1, 'wd': 6, 'gh': 6, 'ashby': 6, 'lever': 6, 'sr': 6, 'oracle': 8}
WORKERS = {'gh': 4, 'ashby': 4, 'lever': 4, 'sr': 3, 'wk': 1, 'rip': 2, 'gem': 2, 'eightfold': 1, 'avt': 1, 'wd': 8, 'oracle': 8,
           'builtin': 1, 'jobright': 1, 'github': 4}


def kind(spec):
    return spec.partition(':')[0]


# job systems whose links tell jobs apart only after the "?": (address, the part that names the job)
AFTER_MARK = ((r'workforcenow\.adp\.com/.*recruitment\.html', 'jobId'), (r'[\w.-]+\.(?:ultipro\.com|ukg\.net)/.*OpportunityDetail', 'opportunityId'),
              (r'[\w.-]*brassring\.com/', 'jobid'), (r'recruitingbypaycor\.com/career/JobIntroduction', 'id'), (r'boards(?:\.eu)?\.greenhouse\.io/embed/job_app', 'token'))


def key(url):
    """One key per posting, whichever link shows it. `pkey`, except where that would merge different postings."""
    m = re.search(r'//(?:www\.)?([^?]+).*#job-([\w-]+)$', url or '')
    if m:  # a page that lists jobs without a link of their own
        return f'{m[1].rstrip("/").lower()}#{m[2]}'
    for where, name in AFTER_MARK:
        m = re.match(rf'https?://({where})[^?]*\?(?:.*&)?{name}=([\w-]+)', url or '', re.I)
        if m:
            return f'gh:{m[2]}' if name == 'token' else f'{m[1].split("/")[0].lower()}:{m[2].lower()}'
    m = re.search(r'//(?:www\.)?([^/]+)/[^?#]*\?(?:[^#]*&)?(?:job_id|selectedPosition)=(\w+)', url or '')
    if m:  # Valve and Renaissance tell jobs apart after the question mark
        return f'{m[1].lower()}:{m[2]}'
    m = re.search(r'//([\w-]+)\.wd\d+\.myworkdayjobs\.com/[^?#]*_([A-Za-z]{0,4}-?\d{2,4}_[^/_?#]*\d[^/_?#]*)', url or '')
    if m:  # R25_0000003306 and R26_0000003306 are two jobs
        return f'wd:{m[1]}:{m[2].upper()}'
    m = re.search(r'//([^/]+)/hcmUI/CandidateExperience/[^?#]*/job/(\w+)', url or '')
    if m:  # 190000FL and 190000GX too
        return f'{m[1].lower()}:{m[2]}'
    m = re.search(r'//(?:www\.atlassian\.com/company/careers/details|[\w-]*atlassian\.icims\.com/jobs|campus-americas\.icims\.com/jobs)/(\d+)', url or '')
    if m:  # Atlassian's own page and its hiring system number a job alike
        return f'atlassian:{m[1]}'
    m = re.search(r'//jobs\.jobvite\.com/(?:[^/]+/)+job/(\w+)', url or '')
    if m:  # Jobvite's ids differ by case alone
        return f'jobvite:{m[1]}'
    return postings.pkey(url)


def boards():
    """Every board, with its company and tier: those a script reads, the public lists, then the companies only a browser can read."""
    return scripted() + [Board(f'{k}:', name, 5, (name,)) for k, (name, _) in lists.SITES.items()] + [Board(browser_spec(c), c, t, (c,)) for c, t, page in unscripted() if page]


def browser_spec(company):
    return 'browser:' + re.sub(r'[^a-z0-9]+', '-', company.lower()).strip('-')


def scripted():
    tier = {c['name']: c['tier'] for c in common.load_companies()}
    out = []
    for s, cs in postings.specs().items():
        if s in REPLACED:
            continue
        c = postings.owner(s, cs)  # a board several companies share belongs to the one it is named after
        out.append(Board(s, c, tier.get(c, 5), tuple(cs)))
    out += [Board(s, c, tier.get(c, 5), (c,)) for s, c in own_boards()]
    return out


# These refuse scripts but open for a person, so an agent reads them in the browser and saves them with `seen`.
PAGES_NEED_BROWSER = ('ibm:',)  # the list reads fine by script, but every posting's page is a bot check
BROWSER = {'browser:citadel': ('Citadel', 'https://www.citadel.com/careers/open-opportunities/'),
           'browser:citadelsecurities': ('Citadel Securities', 'https://www.citadelsecurities.com/careers/open-opportunities/'),
           'browser:meta': ('Meta', 'https://www.metacareers.com/jobsearch'),
           'browser:tesla': ('Tesla', 'https://www.tesla.com/careers/search/?site=US')}


REPLACED = {'ashby:magic.dev'}  # gone; web:magic reads the company's own page


def own_boards():
    """Boards the company list doesn't name: companies' own pages, and shared systems the company list has no address for."""
    return [(f'web:{n}', c) for n, (c, _) in websites.SITES.items()] + [('ashby:whatnot', 'Whatnot')] + [(s, c) for s, (c, _) in BROWSER.items()]


def unscripted():
    """Companies with a careers page and no board a script can read: (company, tier, page)."""
    have = {c for b in scripted() for c in b.names}
    with open(os.path.join(paths.COMPANIES, 'sources.csv')) as f:
        return [(r['Company'], int(r['Tier']), r['Jobs page']) for r in csv.DictReader(f) if r['Company'] not in have]


# Where a person sees the same board a script reads, so that both give a job the same link.
HOSTED = {'gem': 'https://jobs.gem.com/', 'ashby': 'https://jobs.ashbyhq.com/', 'gh': 'https://job-boards.greenhouse.io/', 'lever': 'https://jobs.lever.co/'}


def pages():
    """The careers page of each company, from the company list."""
    with open(os.path.join(paths.COMPANIES, 'sources.csv')) as f:
        return {r['Company']: r['Jobs page'] for r in csv.DictReader(f)}


def found_pages():
    """{board: careers page} for boards whose page in the company list was wrong and an agent found the right one."""
    return paths.load('pages.json', {})


def page_of(board, pages):
    """The page an agent opens to read a board in the browser, or ''."""
    if lists.is_list(board.spec):
        return lists.SITES[kind(board.spec)][1]
    if board.spec in (better := found_pages()):
        return better[board.spec]
    if board.spec in BROWSER:
        return BROWSER[board.spec][1]
    host = HOSTED.get(kind(board.spec))
    return host + board.spec.partition(':')[2] if host else pages.get(board.company) or ''


def classify(err):
    """blocked (refuses scripts), throttled, missing (no such board) or failed."""
    s = str(err)
    if '429' in s or '406' in s:
        return 'throttled'
    if isinstance(err, boardread.Blocked):
        return 'blocked'
    return 'missing' if re.search('no such board', s, re.I) else 'failed'


KNOWN = {}  # {Eightfold board: jobs already saved}, filled by collect: only new ones need a page


def read_board(spec):
    """(outcome, jobs, note). Outcome is full, partial, or one of classify()'s. Never raises for a site's fault."""
    try:
        if kind(spec) == 'eightfold':
            return eightfold.read(spec, KNOWN.get(spec, {}))
        if lists.is_list(spec):
            return lists.read(spec, KNOWN.get(spec, {}))
        if kind(spec) == 'web':
            return ('full', *websites.read(spec.partition(':')[2]))
        r = boardread.read(spec)
    except boardread.Failed as e:
        return classify(e), [], str(e)[:200]
    return ('full' if r.full else 'partial'), r.jobs, r.note


def ashby_page(url):
    """(text, extra) from the public page of an Ashby posting, or None when the page shows no posting."""
    m = re.search(r'window\.__appData\s*=\s*(\{.*?\});', boardread.fetch(url) or '', re.S)
    p = m and json.loads(m[1]).get('posting')
    if not p or not p.get('descriptionHtml'):
        return None
    places = [p.get('locationName') or '', *(p.get('secondaryLocationNames') or [])] + (['Remote'] if p.get('workplaceType') == 'Remote' else [])
    return boardread.text(p['descriptionHtml']), {'loc': '; '.join(x for x in places if x), 'ends': boardread.day(p.get('applicationDeadline'))}


GONE = re.compile(r'no longer (?:available|accepting|open|active)|(?:position|job|role) (?:has been |is )(?:filled|closed)|job not found', re.I)


def plain_page(url, title):
    """A posting's words from any page that shows its title and enough text; 'closed' when the page says so; else ''."""
    t = boardread.fetch(url)
    if t is None:
        return 'closed'
    if not t.strip():
        raise boardread.Failed('an empty page, usually a bot check: it needs a browser')
    return judge_page(websites.visible(t), title)


def slug(text):
    return re.sub(r'\W+', '-', text.lower()).strip('-')


def made_up(url):
    """True for the link `with_links` gives a job that has none: it opens the company's whole job list. A real link that got a
    "#job-" mark only to tell it from others repeats there what follows its own "?" or "#"."""
    page, mark, name = url.rpartition('#job-')
    return bool(mark) and name != slug(re.split(r'[?#]', page, maxsplit=1)[-1])


def judge_page(body, title):
    """The page's words when they are this job's posting, 'closed' when it says so, else ''."""
    if GONE.search(body[:300]):  # a closed job's page often no longer names it
        return 'closed'
    words = {w for w in re.findall(r'\w{3,}', title.lower())}
    if not words or sum(w in body.lower() for w in words) < 0.8 * len(words):
        return ''
    if GONE.search(body[:1500]):
        return 'closed'
    # themes and settings that some sites print as text are not a description
    return body if len(body) >= 700 and body.count('{') + body.count('"') < len(body) / 60 else ''


def read_posting(url, spec, title=''):
    """(outcome, text, extra). Outcome is ok, closed or failed."""
    try:
        if lists.is_list(spec) and re.match(r'https://(?:builtin\.com|app\.joinhandshake\.com)/', url):
            text, extra = lists.posting(url)
        elif lists.is_list(spec):  # the employer's own link: its address says which job system it is
            text, extra = postings.text_of({'url': url, 'spec': postings.board_of(url) or 'gh:'})
        else:
            text, extra = (websites.posting(url), {}) if kind(spec) == 'web' else postings.text_of({'url': url, 'spec': spec})
    except Exception as e:  # one odd page must not stop a run; the reason is logged with the job
        return 'failed', '', {'error': f'{type(e).__name__}: {str(e)[:150]}'}
    if text in ('closed', 'missing'):
        shown = ashby_page(url) if kind(spec) == 'ashby' else None  # a company with its API off looks closed there
        if not shown:
            return 'closed', '', {}
        text, extra = shown
    if not text or len(text) < 80:
        try:
            text, extra = plain_page(url, title), {}
        except boardread.Failed as e:
            return 'failed', '', {'error': str(e)[:150]}
        if text == 'closed':
            return 'closed', '', {}
        if not text:
            return 'failed', '', {'error': 'no description on the page'}
    return 'ok', text, extra
