"""python3 -m unittest discover -s jobsearch/tests -t .   No network, no real data."""
import json
import os
import random
import sqlite3
import tempfile
import time
import unittest
from unittest import mock

from jobsearch import applied as A, collect as C, db, decide as D, listing as L, lists, measure as M, places as P, reading as R, sources, titles
from jobsearch.sources import Board

PREFS = {**D.DEFAULTS, 'show_areas': ['New York', 'Remote']}
BOARD = Board('gh:acme', 'Acme', 1)
TEXT = ('We build payment software. Requirements: 1+ years of experience with Python. New grads welcome. '
        'Must be able to obtain a security clearance. ' + 'More about the team and the product. ' * 5)


def posting(n, title='Software Engineer', loc='New York, NY', **k):
    return {'title': title, 'loc': loc, 'date': '2026-12-20', 'url': f'https://boards.greenhouse.io/acme/jobs/{1000 + n}', **k}


def key(n):
    return f'gh:{1000 + n}'


def facts(**k):
    return {'role': 'software', 'level': 'unclear', 'min_years': None, 'new_grad': False, 'class_years': [], 'internship': False, 'phd_only': False,
            'citizenship': 'none', 'clearance': 'none', 'sponsorship': 'unstated', 'skills': ['Python'], 'work': 'Builds payments.', 'deadline': None, 'quotes': {}, **k}


class Case(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.dir = tmp.name
        p = mock.patch('jobsearch.paths.VAR', self.dir)
        p.start()
        self.addCleanup(p.stop)
        self.judge_by('rules')
        self.s = db.Store(os.path.join(self.dir, 'jobs.db'))
        self.addCleanup(self.s.close)

    def judge_by(self, way):
        p = mock.patch('jobsearch.paths.settings', lambda: {'judging': way, 'since': '', 'undated_since': ''})
        p.start()
        self.addCleanup(p.stop)

    def read(self, outcome, jobs, hours_ago=0, board=BOARD):
        """One run that reads one board, as if it happened hours_ago."""
        with self.s.run('collect'):
            C.sync_boards(self.s, [board])
            got = C.save_read(self.s, board, outcome, jobs, 'note', 1, C.Samples())
        if hours_ago:
            self.s.do('UPDATE boards SET last_full = CASE WHEN last_full IS NULL THEN NULL ELSE ? END, '
                      'miss_at = CASE WHEN miss_at IS NULL THEN NULL ELSE ? END, '
                      'suspect_at = CASE WHEN suspect_at IS NULL THEN NULL ELSE ? END', *[db.later(-hours_ago)] * 3)
        return got

    def job(self, n):
        return self.s.one('SELECT * FROM jobs WHERE key = ?', key(n))

    def events(self, kind):
        return self.s.all('SELECT * FROM events WHERE kind = ?', kind)


class Failures(Case):
    def test_failed_read_changes_no_job(self):
        self.read('full', [posting(n) for n in range(5)], 24)
        for outcome in ('failed', 'blocked', 'throttled', 'missing', 'partial'):
            self.read(outcome, [], 24)
        self.assertEqual(self.s.one('SELECT COUNT(*) FROM jobs WHERE closed IS NULL AND misses = 0')[0], 5)

    def test_job_closes_only_after_two_full_reads_without_it(self):
        self.read('full', [posting(1), posting(2)], 24)
        self.read('full', [posting(1)], 24)
        self.assertIsNone(self.job(2)['closed'])
        self.read('full', [posting(1)], 24)
        self.assertIsNotNone(self.job(2)['closed'])
        self.assertIsNone(self.job(1)['closed'])

    def test_two_reads_minutes_apart_count_once(self):
        self.read('full', [posting(1), posting(2)], 24)
        for _ in range(4):
            self.read('full', [posting(1)])
        self.assertIsNone(self.job(2)['closed'])

    def test_frequent_reads_still_close_a_job(self):
        self.read('full', [posting(1), posting(2)])
        clock = [0]
        with mock.patch.object(C, 'now', lambda: db.later(clock[0])), mock.patch.object(C, 'later', lambda h: db.later(clock[0] + h)):
            for _ in range(5):
                clock[0] += 50 / 60
                self.read('full', [posting(1)])
        self.assertIsNotNone(self.job(2)['closed'])

    def test_seen_again_reopens(self):
        self.read('full', [posting(1), posting(2)], 24)
        self.read('full', [posting(1)], 24)
        self.read('full', [posting(1)], 24)
        self.read('full', [posting(1), posting(2)], 24)
        self.assertIsNone(self.job(2)['closed'])
        self.assertEqual(len(self.events('job.reopened')), 1)

    def test_shrunken_board_is_suspicious_until_a_later_read_agrees(self):
        self.read('full', [posting(n) for n in range(150)], 24)
        self.assertEqual(self.read('full', []), 'suspicious')
        self.assertEqual(self.read('full', []), 'suspicious', 'a second read minutes later proves nothing')
        self.s.do('UPDATE boards SET suspect_at = ?', db.later(-7))
        self.assertEqual(self.read('full', []), 'full')
        self.assertEqual(self.s.one('SELECT COUNT(*) FROM jobs WHERE closed IS NOT NULL')[0], 0)

    def test_failures_are_counted_and_success_resets_them(self):
        for _ in range(3):
            self.read('failed', [])
        self.assertEqual(self.s.one('SELECT fails FROM boards')[0], 3)
        self.read('full', [posting(1)])
        self.assertEqual(self.s.one('SELECT fails FROM boards')[0], 0)

    def collect(self, boards, read, **k):
        with self.s.run('collect'):
            C.collect(self.s, boards, read=read, pause=0, log=lambda *_: None, **k)
            return dict(self.s.stats)

    def test_second_try_recovers(self):
        calls = []

        def read(spec):
            calls.append(spec)
            return ('failed', [], 'timeout') if len(calls) == 1 else ('full', [posting(1)], 'read all 1')
        stats = self.collect([BOARD], read)
        self.assertEqual((stats['boards full'], stats['boards recovered on the second try']), (1, 1))
        self.assertEqual(len(self.events('board.retry')), 1)

    def test_one_company_saying_no_does_not_stop_its_job_system(self):
        boards = [Board(f'eightfold:{n}', f'E{n}', 1) for n in range(3)]
        stats = self.collect(boards, lambda s: ('blocked', [], 'HTTP 403') if s == 'eightfold:0' else ('full', [posting(int(s[-1]))], ''))
        self.assertEqual((stats['boards full'], stats['boards blocked']), (2, 1))

    def test_seen_command_reads_a_file(self):
        from jobsearch import __main__ as cli
        path = os.path.join(self.dir, 'x.json') if hasattr(self, 'dir') else os.path.join(os.path.dirname(R.folder('out')), 'x.json')
        with open(path, 'w') as f:
            json.dump([{'title': 'Software Engineer', 'loc': 'New York', 'url': 'https://www.citadel.com/careers/details/x/'}], f)
        a = cli.parser().parse_args(['seen', 'browser:citadel', path, '--full'])
        with self.s.run('seen'):
            cli.run(self.s, a)
        self.assertEqual(self.s.one("SELECT last_outcome FROM boards WHERE spec = 'browser:citadel'")[0], 'full')

    def test_countries_and_the_towns_named_after_them(self):
        for loc, ok in (('Nepal', False), ('Kathmandu, Nepal', False), ('Nepal; India', False), ('Nepal; New York, NY', True), ('Lebanon, NH', True),
                        ('Jamaica, NY', True), ('Panama City, FL', True), ('', True), ('Remote', True)):
            self.assertEqual(titles.in_range(loc), ok, loc)

    def test_pages_are_copied_from_an_agents_log(self):
        self.collect([BOARD], lambda _: ('full', [posting(1), posting(2), posting(3)], ''))
        self.s.do('UPDATE jobs SET desc_hash = NULL, sig = NULL')
        url = [posting(n)['url'] for n in range(4)]
        title = self.job(1)['title']
        def shown(opened, at, body):
            return [f'[navigate] navigated to {opened}\n\nTab Context:\n- x', f'[get_page_text] Title: t\nURL: {at}\nSource element: <main>\n---\n{body}\n\nTab Context:\n- x']
        texts = (shown(url[1], url[1], f'{title} {TEXT * 9}') + shown(url[2], 'https://x.com/moved', f'{self.job(2)["title"]} {TEXT * 9}')
                 + shown(url[3], url[3], 'Verify you are human') + shown('https://x.com/a', 'https://x.com/a', TEXT * 9))
        log = os.path.join(self.dir, 'log.jsonl')
        with open(log, 'w') as f:
            f.write('not json\n' + json.dumps({'message': {'content': [{'type': 'tool_result', 'content': [{'type': 'text', 'text': t} for t in texts]}]}}) + '\n')
        with self.s.run('pages'):
            C.pages(self.s, [log])
        self.assertEqual([bool(self.job(n)['desc_hash']) for n in (1, 2, 3)], [True, True, False])
        self.assertEqual(len(self.events('description.refused')), 1)

    def test_a_job_list_is_not_a_description(self):
        real = ('https://x.com/roles?role=w-1A#job-role-w-1a', 'https://x.com/a/#/job/7#job-job-7', 'https://x.com/jobs/7')
        self.assertEqual([sources.made_up(u) for u in real], [False] * 3)
        jobs = C.with_links([{'title': 'Data Engineer', 'loc': 'Austin', 'url': ''}, {'title': 'Data Engineer', 'loc': 'Austin', 'url': ''},
                             {'title': 'One', 'url': 'https://x.com/v?jk=1'}, {'title': 'Two', 'url': 'https://x.com/v?jk=2'}], 'https://x.com/jobs')
        self.assertEqual([sources.made_up(j['url']) for j in jobs], [True, True, False, False])
        names = [f'Engineer Number{n}x' for n in range(C.MANY + 1)]
        self.collect([BOARD], lambda _: ('full', [posting(n, title=t) for n, t in enumerate(names)], ''))
        self.assertEqual(C.job_list(self.s, self.job(1), 'Engineer Number1x ' + TEXT + ' '.join(names[:9])), '', 'a few related jobs are fine')
        self.assertIn('names 30 other', C.job_list(self.s, self.job(1), ' '.join(names)))
        with self.s.run('describe'):
            C.describe(self.s, read=lambda *a: ('ok', ' '.join(names) * 3, {}), log=lambda *_: None)
            C.texts(self.s, {posting(1)['url']: ' '.join(names) * 3})
        self.assertIsNone(self.job(1)['desc_hash'])
        self.assertEqual(self.job(1)['desc_fails'], 1)
        self.assertIn('names 30 other', dict((j['key'], w) for j, w in M.undescribed(self.s))[key(1)])

    def test_a_site_stopped_partway_is_named_and_closes_nothing(self):
        board = Board('browser:slow', 'Slow Co', 3)
        with self.s.run('collect'):
            C.sync_boards(self.s, [board])
        with mock.patch.object(sources, 'boards', lambda: [board]), mock.patch.object(sources, 'pages', lambda: {'browser:slow': 'https://slow.co/jobs'}):
            for jobs, problem in (([1, 2], None), ([1], 'failed')):
                with open(os.path.join(C.sites_folder(), 'read-browser-slow.json'), 'w') as f:
                    json.dump({'done': True, 'every_page': not problem, 'total': None, 'problem': problem, 'why': 'stopped after 30 minutes' if problem else '', 'page': None,
                               'jobs': [{'title': f'Engineer {n}', 'loc': 'Austin', 'url': f'https://slow.co/jobs/{n}00'} for n in jobs]}, f)
                with self.s.run('save-sites'):
                    self.assertEqual(C.save_sites(self.s, [board]), [])
            self.assertEqual(self.s.one('SELECT COUNT(*), SUM(misses) FROM jobs WHERE closed IS NULL')[:], (2, 0))
            said = M.to_check(self.s)
        self.assertIn('READ ONLY PARTLY, for him to check himself: 1', said)
        self.assertTrue(any('Slow Co' in x and '30 minutes' in x for x in said))

    def test_long_results_kept_in_their_own_file_are_followed(self):
        kept = os.path.join(self.dir, 'tool-results', 'x.json')
        os.makedirs(os.path.dirname(kept))
        with open(kept, 'w') as f:
            json.dump([{'type': 'text', 'text': 'one'}, {'type': 'text', 'text': 'two'}], f)
        o = {'content': [{'type': 'tool_result', 'content': f'<persisted-output>\nOutput too large (52KB). Full output saved to: {kept}\n\nPreview: one'}]}
        self.assertEqual(list(C.tool_texts(o)), ['one', 'two'])

    def test_one_companys_failing_pages_stop_only_that_company(self):
        many = [posting(n) for n in range(40)]
        self.collect([BOARD], lambda _: ('full', many, ''))
        self.s.do('UPDATE jobs SET desc_hash = NULL, sig = NULL, desc_at = NULL')
        asked = []
        def read(url, spec, title):
            asked.append(url)
            return 'failed', '', {'error': 'an empty page'}
        with self.s.run('describe'):
            C.describe(self.s, read=read, log=lambda *_: None)
        self.assertLess(len(asked), 25)
        self.assertEqual([e['subject'] for e in self.events('system.stopped')], [BOARD[0]])

    def test_browser_texts_are_saved_and_short_ones_refused(self):
        self.collect([BOARD], lambda _: ('full', [posting(1), posting(2), posting(3)], ''))
        self.s.do('UPDATE jobs SET desc_hash = NULL, sig = NULL')
        with self.s.run('texts') as _:
            C.texts(self.s, {posting(1)['url']: TEXT * 9, posting(2)['url']: 'CLOSED', posting(3)['url']: 'Loading', 'https://x.com/jobs/12345': TEXT * 9})
        self.assertIsNotNone(self.job(1)['desc_hash'])
        self.assertIsNotNone(self.job(2)['closed'])
        self.assertIsNone(self.job(3)['desc_hash'])
        self.assertEqual(len(self.events('description.refused')), 2)

    def test_eightfold_is_asked_at_a_steady_pace(self):
        b = sources.boardread
        with mock.patch.dict(b.PACE, eightfold=0.05), mock.patch.dict(b._next, clear=True):
            start = time.monotonic()
            for _ in range(4):
                b.pace('eightfold')
        self.assertGreaterEqual(time.monotonic() - start, 0.15)

    def test_quick_boards_first_where_one_is_read_at_a_time_whatever_the_tier(self):
        asked, boards = [], [Board(f'eightfold:{t}', f'E{t}', t) for t in (1, 5, 3)]
        C.sync_boards(self.s, boards)
        self.s.do("UPDATE boards SET secs = CASE tier WHEN 1 THEN 1200 WHEN 3 THEN 60 ELSE 10 END")
        self.collect(boards, lambda s: asked.append(s) or ('full', [posting(1)], ''))
        self.assertEqual(asked, ['eightfold:5', 'eightfold:3', 'eightfold:1'])

    def test_browser_boards_are_saved_but_never_fetched(self):
        spec, asked = 'browser:citadel', []
        boards = [Board(spec, 'Citadel', 1)]
        self.collect(boards, lambda s: asked.append(s))
        job = {'title': 'Software Engineer', 'loc': 'New York', 'url': 'https://www.citadel.com/careers/details/software-engineer/'}
        with self.s.run('seen'):
            C.seen(self.s, boards, spec, [job], True)
        self.assertEqual(self.s.one('SELECT company FROM jobs')[0], 'Citadel')
        with self.s.run('describe'):
            C.describe(self.s, read=lambda *a: asked.append(a), log=lambda *_: None)
        self.assertEqual(asked, [])
        for bad in ([{**job, 'title': ''}], [job, job], [{**job, 'url': 'citadel'}]):
            self.assertRaises(ValueError, C.seen, self.s, boards, spec, bad, True)

    def test_the_report_names_every_company_that_blocked_us(self):
        boards = [Board('browser:tesla', 'Tesla', 2), BOARD]
        self.collect([BOARD], lambda _: ('full', [posting(1)], ''))
        with self.s.run('not-read'):
            C.not_read(self.s, boards, 'browser:tesla', 'blocked', 'Access Denied page')
        with mock.patch.object(M.sources, 'boards', lambda: boards), mock.patch.object(M.sources, 'pages', dict):
            text = M.summary(self.s)
        self.assertRegex(text, r'BLOCKED US[^\n]*: 1\n  Tesla: in the browser: Access Denied page: https://www.tesla.com')
        self.assertIn('DOWN OR NOT READ, for him to check himself: 0', text)
        with self.s.run('seen'):  # blocked after the first page: some jobs are saved, and he still hears about it
            C.seen(self.s, boards, 'browser:tesla', [posting(5)], False, '; blocked: Access Denied from page 2')
        with mock.patch.object(M.sources, 'boards', lambda: boards), mock.patch.object(M.sources, 'pages', dict):
            self.assertRegex(M.summary(self.s), r'BLOCKED US[^\n]*: 1\n  Tesla: read 1 in the browser; blocked: Access Denied from page 2')

    def test_any_board_a_script_cannot_read_goes_to_the_browser(self):
        boards = [Board('browser:cursor', 'Cursor', 1), Board('gem:groq', 'Groq', 4), Board('gem:fine', 'Fine', 1), Board('wd:none', 'NoPage', 2)]
        self.collect(boards, lambda s: ('full', [posting(1)], '') if s == 'gem:fine' else ('blocked', [], 'refused'))
        with mock.patch.object(C.paths, 'VAR', self.dir), self.s.run('sites-to-open'):
            made = C.sites_to_open(self.s, boards, {'Cursor': 'https://cursor.com/careers'}) + C.sites_to_open(self.s, boards, {}, failed=True)
        got = [x for p in made for x in json.load(open(p))]
        self.assertEqual({x['spec']: x['page'] for x in got}, {'browser:cursor': 'https://cursor.com/careers', 'gem:groq': 'https://jobs.gem.com/groq'})
        with self.s.run('seen'):  # a browser read of a script's board saves jobs but closes none
            C.seen(self.s, boards, 'gem:groq', [{'title': 'Software Engineer', 'loc': 'New York', 'url': 'https://jobs.gem.com/groq/1'}], True)
        self.assertEqual(self.s.one("SELECT last_outcome FROM boards WHERE spec = 'gem:groq'")[0], 'partial')

    def test_long_sites_are_spread_over_lists_and_sessions(self):
        boards = [Board(f'browser:s{n}', f's{n}', 3) for n in range(41)]
        with mock.patch.object(C.paths, 'VAR', self.dir), self.s.run('sites-to-open'):
            C.sync_boards(self.s, boards)
            for n, b in enumerate(boards):
                self.s.do('UPDATE boards SET good_count = ? WHERE spec = ?', 1000 - n, b.spec)
            made = C.sites_to_open(self.s, boards, {b.company: f'https://{b.company}.com/jobs' for b in boards})
        got = [[x['company'] for x in json.load(open(p))] for p in made]
        self.assertEqual([x[0] for x in got], [f's{n}' for n in range(11)])  # the 11 longest lead a list each
        self.assertEqual(sorted(x for p in got for x in p), sorted(b.company for b in boards))
        parts = C.by_session(made, 3)
        self.assertEqual([len(p) for p in parts], [3, 3, 3, 2])
        self.assertEqual(sorted(x for p in parts for x in p), sorted(made))
        self.assertEqual(C.by_session(made[:8], 3), [made[:8]])
        self.assertEqual(C.by_session([], 3), [[]])

    def test_finished_sites_are_saved_once(self):
        boards = [Board(f'browser:{n}', n, 3) for n in ('ross', 'miax', 'slow', 'down', 'odd')]
        pages = {b.company: f'https://{b.company}.com/careers' for b in boards}
        self.collect([BOARD], lambda _: ('full', [posting(1)], ''))
        job = lambda n, **k: {'title': f'Engineer {n}', 'loc': 'Austin, TX', 'url': f'https://ross.com/jobs/{n}', **k}
        done = {'done': True, 'every_page': True, 'total': None, 'problem': None, 'why': '', 'page': None}
        with mock.patch.object(sources, 'pages', lambda: pages):
            with self.s.run('sites-to-open'):
                lists = C.sites_to_open(self.s, boards, pages)
            todo = {x['company']: x['save_to'] for p in lists for x in json.load(open(p))}
            self.assertEqual(set(todo), set(pages))
            for name, got in {'ross': {**done, 'total': 2, 'jobs': [job(1), job(2)], 'page': 'https://jobs.ross.com/all'},
                              'miax': {**done, 'jobs': [job(1, url=''), job(2, url=''), job(2, url='')]},  # none has a link of its own
                              'slow': {**done, 'done': False, 'jobs': [job(7)]}, 'down': {**done, 'problem': 'failed', 'why': 'iCIMS is down', 'jobs': []}, 'odd': []}.items():
                json.dump(got, open(todo[name], 'w'))
            with self.s.run('save-sites'):
                self.assertEqual([x.split(':')[0] for x in C.save_sites(self.s, boards)], [todo['odd']])
            state = {r['company']: (r['last_outcome'], r['last_note']) for r in self.s.all('SELECT * FROM boards')}
            self.assertEqual([state[n][0] for n in ('ross', 'miax', 'slow', 'down')], ['full', 'full', None, 'failed'])
            self.assertIn('iCIMS is down', state['down'][1])
            self.assertEqual(sources.page_of(boards[0], pages), 'https://jobs.ross.com/all', 'a page an agent corrected is used from then on')
            links = [r['url'] for r in self.s.all("SELECT url FROM jobs WHERE company = 'miax' ORDER BY url")]
            self.assertEqual(links, [f'https://miax.com/careers#job-engineer-{n}-austin-tx' for n in ('1', '2')] + ['https://miax.com/careers#job-engineer-2-austin-tx-2'])
            with self.s.run('sites-to-open'):  # an interrupted run opens only what is left
                self.assertEqual({x['company'] for p in C.sites_to_open(self.s, boards, pages) for x in json.load(open(p))}, {'slow', 'odd'})
            with self.s.run('save-sites'):
                C.save_sites(self.s, boards, unfinished=True)
            self.assertEqual(self.s.one("SELECT last_outcome FROM boards WHERE company = 'slow'")[0], 'partial')

    def test_links_that_differ_after_the_question_mark_are_different_jobs(self):
        got = C.with_links([{'title': 'Engineer', 'loc': '', 'url': f'https://a.com/job.aspx?ID={n}'} for n in (1, 2, 2)], 'https://a.com')
        self.assertEqual([j['url'] for j in got], ['https://a.com/job.aspx?ID=1#job-id-1', 'https://a.com/job.aspx?ID=2#job-id-2'])
        self.assertEqual(len({sources.key(j['url']) for j in got}), 2)

    def test_ashby_posting_with_the_api_off_is_not_closed(self):
        page = 'window.__appData = {"posting": {"descriptionHtml": "<p>' + TEXT * 3 + '</p>", "locationName": "Austin, TX"}};'
        with mock.patch.object(sources.postings, 'text_of', return_value=('closed', {})):
            with mock.patch.object(sources.boardread, 'fetch', return_value=page):
                self.assertEqual(sources.read_posting('https://jobs.ashbyhq.com/x/1', 'ashby:x')[0], 'ok')
            with mock.patch.object(sources.boardread, 'fetch', return_value='window.__appData = {"posting": null};'):
                self.assertEqual(sources.read_posting('https://jobs.ashbyhq.com/x/1', 'ashby:x')[0], 'closed')

    def test_plain_page_needs_the_title_and_real_text(self):
        long = 'Conception de logiciels embarques avec toute une equipe. ' * 20
        for page, want in ((f'<h1>Data Engineer</h1><p>{long}</p>', 'ok'), (f'<h1>Other Job</h1><p>{long}</p>', 'failed'), ('<h1>Data Engineer</h1>', 'failed'),
                           ('Data Engineer {"a": "b", "c": "d"}' * 40, 'failed'), (f'Data Engineer is no longer accepting applications. {long}', 'closed'), (None, 'closed')):
            with mock.patch.object(sources.postings, 'text_of', return_value=(None, {})), mock.patch.object(sources.boardread, 'fetch', return_value=page):
                self.assertEqual(sources.read_posting('https://x.com/job/1', 'sf:x.com', 'Data Engineer')[0], want, str(page)[:40])

    def test_changed_careers_page_is_a_failure_not_an_empty_board(self):
        with mock.patch.object(sources.boardread, 'fetch', return_value='<html>new design</html>'):
            for name in sources.websites.SITES:
                self.assertEqual(sources.read_board(f'web:{name}')[0], 'failed', name)

    def test_shuffling_board_is_read_until_complete(self):
        import random
        rows = [{'url': f'u{n}'} for n in range(60)]

        def page(off, n):
            random.Random(calls.append(n) or len(calls)).shuffle(rows)
            return rows[off:off + 10], 60
        calls = []
        with mock.patch.object(sources.boardread.cf, 'ThreadPoolExecutor', lambda n, e=C.cf.ThreadPoolExecutor: e(1)):
            got, total, _ = sources.boardread.paged(page, 10)
        self.assertGreaterEqual(len({j['url'] for j in got}), 58)

    def test_breaker_stops_a_refusing_system_and_spares_others(self):
        boards = [Board(f'eightfold:{n}', f'E{n}', 1) for n in range(6)] + [BOARD]
        calls = []

        def read(spec):
            calls.append(spec)
            return ('full', [posting(1)], '') if spec == 'gh:acme' else ('throttled', [], 'HTTP 429')
        stats = self.collect(boards, read)
        self.assertEqual(sum(c.startswith('eightfold') for c in calls), 1)
        self.assertEqual((stats['boards not tried'], stats['boards full']), (5, 1))
        self.assertEqual(len(self.events('board.skipped')), 6, 'five never tried, and one second try')

    def test_failure_is_recorded_when_no_second_try_happens(self):
        self.collect([Board('avt:x', 'X', 1)], lambda _: ('throttled', [], 'HTTP 406'))
        b = self.s.one('SELECT * FROM boards')
        self.assertEqual((b['last_outcome'], b['fails']), ('throttled', 1))

    def test_board_deadline_is_kept_and_system_limits_hold(self):
        self.read('full', [posting(1)])
        with self.s.run('describe'):
            C.describe(self.s, read=lambda *_: ('ok', TEXT, {'ends': '2026-12-28'}), log=lambda *_: None)
        self.assertEqual(self.job(1)['ends'], '2026-12-28')
        with mock.patch.object(C.cf, 'ThreadPoolExecutor', wraps=C.cf.ThreadPoolExecutor) as pool:
            list(C.fan_out([1], lambda _: 'eightfold', lambda _: ('ok',), C.Breaker(), time.monotonic() + 9, workers=4))
        pool.assert_called_once_with(1)

    def test_every_run_reads_every_board_again(self):
        read, site = mock.Mock(return_value=('full', [posting(1)], '')), Board('browser:cursor', 'Cursor', 1)
        for outcome in ('failed', 'missing', 'full'):
            self.read(outcome, [posting(1)] if outcome == 'full' else [])
            read.reset_mock()
            self.collect([BOARD, site], read)
            read.assert_called_once()
        # read a moment before this run began, and still opened in this one
        self.s.do("UPDATE runs SET started = ? WHERE command = 'collect'", db.later(-0.01))
        self.s.do("UPDATE boards SET last_ok = ? WHERE spec = 'browser:cursor'", db.later(-0.02))
        with self.s.run('sites-to-open'):
            self.assertEqual(len(C.sites_to_open(self.s, [BOARD, site], {'Cursor': 'https://cursor.com/careers'})), 1)

    def test_everything_the_rules_drop_is_kept(self):
        today = db.now()[:10]
        rows = [{**posting(1), 'title': 'Registered Nurse', 'date': today, 'text': TEXT}, {**posting(2), 'loc': 'Berlin, Germany', 'date': '2020-01-01', 'text': TEXT},
                {**posting(3), 'title': 'Deployment Strategist', 'date': ''}]
        for _ in range(2):
            self.read('full', rows)
        got = {r['title']: r for r in self.s.all('SELECT * FROM dropped')}
        self.assertEqual(len(got), 3)
        self.assertTrue(got['Registered Nurse']['body'])
        self.assertEqual([bool(r['body']) for r in got.values() if r['loc'].startswith('Berlin')], [False])
        self.assertEqual(self.s.one('SELECT COUNT(*) FROM jobs')[0], 0)

    def test_dropped_postings_get_their_text_and_stay_dropped(self):
        rows = [{**posting(n), 'title': 'Registered Nurse', 'loc': loc, 'date': day, 'text': ''} for n, loc, day in
                ((1, 'New York, NY', '2026-12-20'), (2, 'New York, NY', '2026-12-20'), (3, 'New York, NY', '2026-12-01'), (4, 'Denver, CO', '2026-12-20'))]
        self.read('full', rows)
        asked = []
        for _ in range(2):
            with self.s.run('describe-dropped'):
                C.describe_dropped(self.s, '2026-12-18', read=lambda url, *_: asked.append(url) or (('ok', TEXT, {}) if url == rows[0]['url'] else ('closed', '', {})), log=lambda *_: None)
        self.assertEqual(sorted(asked), sorted(r['url'] for r in rows[:2]))
        self.assertEqual(self.s.one('SELECT COUNT(body) FROM dropped')[0], 1)
        self.assertEqual(self.s.one('SELECT COUNT(*) FROM jobs')[0], 0)

    def test_vague_place_never_replaces_a_specific_one(self):
        for have, new, want in (('Toronto, ON, Canada', 'Canada', 'Toronto, ON, Canada'), ('San Jose, CA', 'United States', 'San Jose, CA'),
                                ('Austin, TX', 'Southlake, Texas, United States', 'Southlake, Texas, United States'), ('Canada', 'Toronto, ON', 'Toronto, ON'),
                                ('New York, NY', '3 Locations', 'New York, NY'), ('', 'Canada', 'Canada'), ('Seattle, WA', None, 'Seattle, WA')):
            self.assertEqual(C.better_place(have, new), want)

    def test_listed_jobs_are_opened_every_run_and_agents_get_what_scripts_cannot(self):
        self.read('full', [posting(1), posting(2)])
        self.s.do("UPDATE jobs SET desc_at = ?, loc = 'New York, NY'", db.later(-24))
        for n, verdict in ((1, 'yes'), (2, 'no')):
            self.s.do('INSERT OR REPLACE INTO decisions (job_key, verdict, why, basis, at) VALUES (?, ?, ?, ?, ?)', self.job(n)['key'], verdict, '', '', db.now())
        asked = []
        for _ in range(2):  # a failure doesn't make the next run skip it
            with self.s.run('describe'):
                C.describe(self.s, read=lambda url, *_: asked.append(url) or ('failed', '', {'error': 'HTTP 500'}), log=lambda *_: None)
        self.assertEqual(asked, [posting(1)['url']] * 2)
        with mock.patch.object(C.paths, 'VAR', self.dir), self.s.run('to-open'):
            made = C.to_open(self.s)
        with open(made[0]) as f:
            self.assertEqual([x['url'] for x in json.load(f)], [posting(1)['url']])
        with self.s.run('describe'):
            C.describe(self.s, read=lambda *_: ('closed', '', {}), log=lambda *_: None)
        self.assertIsNotNone(self.job(1)['closed'])
        self.assertIsNone(self.job(2)['closed'])

    def test_unread_description_keeps_the_job_and_its_verdict(self):
        self.read('full', [posting(1)])
        with self.s.run('describe'):
            C.describe(self.s, read=lambda *_: ('failed', '', {'error': 'HTTP 429'}), log=lambda *_: None)
        self.assertEqual((self.job(1)['closed'], self.job(1)['desc_fails']), (None, 1))
        read = mock.Mock(return_value=('ok', TEXT, {}))
        with self.s.run('describe'):
            C.describe(self.s, read=read, log=lambda *_: None)
        read.assert_called_once()  # tried again on the next run, however recently it failed


class Runs(Case):
    def test_failed_run_is_recorded(self):
        with self.assertRaises(ValueError), self.s.run('x'):
            raise ValueError('boom')
        r = self.s.one('SELECT * FROM runs')
        self.assertEqual(r['outcome'], 'failed')
        self.assertIn('boom', r['error'])

    def test_dead_run_is_marked_crashed(self):
        self.s.do("INSERT INTO runs (command, pid, started) VALUES ('x', 1, '2026-01-01 00:00:00')")
        with self.s.run('y'):
            pass
        self.assertEqual([r['outcome'] for r in self.s.all('SELECT outcome FROM runs ORDER BY id')], ['crashed', 'ok'])

    def test_two_runs_cannot_overlap(self):
        other = db.Store(self.s.path)
        self.addCleanup(other.close)
        with self.s.run('collect'), self.assertRaises(db.Busy), other.run('describe'):
            pass
        with mock.patch.object(db, 'WAIT', 0), self.s.run('import'), self.assertRaises(db.Busy), other.run('export'):
            pass

    def test_handshake_runs_beside_everything_but_itself(self):
        other = db.Store(self.s.path)
        self.addCleanup(other.close)
        self.assertFalse(other.busy('handshake'))
        with self.s.run('handshake'):
            self.assertTrue(other.busy('handshake'))
            for command in ('collect', 'describe', 'import'):
                with other.run(command):
                    pass
            with self.assertRaises(db.Busy), other.run('handshake'):
                pass
        self.assertFalse(other.busy('handshake'))
        self.assertEqual({r['outcome'] for r in self.s.all('SELECT outcome FROM runs')}, {'ok'})

    def test_handshake_keeps_what_it_saved_when_it_stops(self):
        board = Board('handshake:', 'Handshake', 5)
        job = lambda n: {'title': 'Software Engineer', 'loc': 'Austin, TX', 'date': lists.since(), 'text': 'x' * 90, 'label': '', 'company': f'Tiny {n}',
                         'url': f'https://app.joinhandshake.com/public/jobs/{n}'}

        def parts(spec, known):
            self.known = sorted(known)
            yield [job(12000001)], 'opened 1 of 2'
            raise self.end
        self.end = KeyboardInterrupt()
        with self.assertRaises(KeyboardInterrupt), self.s.run('handshake'):
            C.handshake(self.s, [board], parts, log=lambda *_: None)
        self.end = lists.Blocked('HTTP 403')
        with self.s.run('handshake'):
            C.handshake(self.s, [board], parts, log=lambda *_: None)
        self.assertEqual(len(self.known), 1)  # the second run knows what the stopped one saved
        self.assertEqual(self.s.one("SELECT last_outcome FROM boards WHERE spec = 'handshake:'")[0], 'blocked')

    def test_work_is_handed_out_while_boards_are_read(self):
        other = db.Store(self.s.path)
        self.addCleanup(other.close)
        with self.s.run('collect'):
            with other.run('import'):
                other.count('x')
            self.assertEqual(self.s.one("SELECT outcome FROM runs WHERE command = 'collect'")[0], 'running')
        self.assertEqual([r['outcome'] for r in self.s.all('SELECT outcome FROM runs')], ['ok', 'ok'])

    def test_crash_inside_a_board_saves_none_of_it(self):
        with self.assertRaises(KeyError), self.s.run('collect'):
            C.sync_boards(self.s, [BOARD])
            C.save_read(self.s, BOARD, 'full', [posting(1), {'title': 'Software Engineer', 'url': posting(2)['url']}], '', 1, C.Samples())
        self.assertIsNone(self.job(1))

    def test_history_cannot_be_changed(self):
        self.s.event('x', 'y')
        for sql in ('UPDATE events SET kind = 1', 'DELETE FROM events'):
            with self.assertRaises(sqlite3.IntegrityError):
                self.s.do(sql)

    def test_backup_opens(self):
        for _ in range(2):
            with self.s.run('x'):
                pass
        files = os.listdir(os.path.join(self.dir, 'backups'))
        self.assertEqual(len(files), 1)
        copy = sqlite3.connect(os.path.join(self.dir, 'backups', files[0]))
        self.assertEqual(copy.execute('SELECT COUNT(*) FROM runs').fetchone()[0], 1)
        copy.close()


class Titles(unittest.TestCase):
    def test_first_cut(self):
        for title, want in {
                'Member of Technical Staff (New Grad)': 'pass', 'Software Engineer II': 'pass', 'Solutions Engineer': 'pass', 'QA Engineer': 'pass',
                'Member of Data Staff (Data Scientist)': 'unsure', 'Member of Data Staff (Analytics Engineer)': 'unsure', 'Member of Data Staff, Data Scientist': 'unsure',
                'Staff Software Engineer': 'drop', 'Senior Software Engineer': 'drop', 'Registered Nurse': 'drop', 'Software Engineer Intern': 'drop',
                'Staff Accountant': 'drop', 'Mammography Technologist': 'drop', 'Security Officer': 'drop', 'Account Executive': 'drop'}.items():
            self.assertEqual(titles.first_cut(title)[0], want, title)

    def test_no_known_good_title_is_dropped(self):
        """good_titles.txt: titles he applied to, the old search counted, or the public new-grad lists carry."""
        right = {'#Wireless Firmware Engineer', 'CPU Verification ML Tool Engineer', 'Contract Student Worker - Software Engineer - 40hrs/wk', 'Marketing Engineer I',
                 'Software Engineer - AI/Machine Learning - PhD', 'Software Engineer - Android - Level 4', 'Software Engineer - Backend - Level 4',
                 'USA - Tax - Tax Technology and Transformation (TTT) - Artificial Intelligence - Analyst'}
        with open(os.path.join(os.path.dirname(__file__), 'good_titles.txt')) as f:
            good = f.read().splitlines()
        self.assertGreater(len(good), 2000)
        self.assertEqual({t for t in good if titles.first_cut(t)[0] == 'drop'} - right, set())

    def test_same_title_is_sorted_once(self):
        self.assertEqual(titles.clean('Data Analyst (R-123456) 12/11/'), titles.clean('Data Analyst'))


class Reading(Case):
    def setUp(self):
        super().setUp()
        self.read('full', [posting(1, text=TEXT)])

    def answer(self, *answers, kind='jobs'):
        with self.s.run('export'):
            made = R.export_titles(self.s) if kind == 'titles' else R.export_jobs(self.s, R.waiting(self.s), kind)
        with open(os.path.join(R.folder('out'), f'{made[0]}.json'), 'w') as f:
            json.dump(answers, f)
        with self.s.run('import'):
            R.import_batches(self.s, 'test')
            return dict(self.s.stats)

    def test_part_of_a_year_rounds_up(self):
        for years, ok in ((3, True), (2, False)):
            a = facts(min_years=years, quotes={'min_years': '2.5+ years of experience'})
            self.assertEqual(R.problem(a, '2.5+ years of experience in testing') == '', ok)

    def test_good_answer_is_stored(self):
        self.answer({'id': key(1), **facts(min_years=1, quotes={'min_years': '1+ years of experience'})})
        self.assertEqual(R.facts_of(self.s, key(1))['min_years'], 1)
        self.assertEqual(R.waiting(self.s), [])

    def test_bad_answers_are_refused_and_the_job_waits_for_a_new_description(self):
        for bad in (facts(min_years=1, quotes={'min_years': '1+ years of Java'}),           # invented words
                    facts(min_years=3, quotes={'min_years': '1+ years of experience'}),     # the quote says something else
                    facts(clearance='required'),                                            # no quote
                    facts(role='engineer'), {'role': 'software'}, facts(new_grad='yes'), facts(deadline='soon'), {'unreadable': 'garbled'}):
            stats = self.answer({'id': key(1), **bad})
            self.assertEqual(stats['answers refused'], 1, bad)
            self.assertIsNone(R.facts_of(self.s, key(1)))
            self.assertEqual(R.waiting(self.s), [], 'not handed out again')
            self.assertEqual([j['key'] for j in R.held(self.s)], [key(1)])
            self.assertIn('held', M.undescribed(self.s)[0][1])
            self.s.do('DELETE FROM held')
        self.answer({'id': key(1), 'unreadable': 'garbled'})
        self.read('full', [posting(1, text=TEXT.replace('1+ years', '2+ years'))])
        self.assertEqual((len(R.waiting(self.s)), R.held(self.s)), (1, []), 'a new description is read')

    def test_jobs_refused_before_held_existed_are_held(self):
        self.s.event('answer.refused', key(1), why='garbled')
        sql = db.MIGRATIONS[-1]
        self.s.db.executescript('DROP TABLE held;' + sql)
        self.assertEqual([j['held_why'] for j in R.held(self.s)], ['garbled'])
        self.s.do('UPDATE descriptions SET added = ?', db.later(1))
        self.s.db.executescript('DROP TABLE held;' + sql)
        self.assertEqual(R.held(self.s), [], 'the description is newer than the refusal')

    def test_skipped_job_goes_back_in_the_queue(self):
        self.assertEqual(self.answer()['answers missing'], 1)
        self.assertEqual(len(R.waiting(self.s)), 1)

    def test_work_in_flight_is_not_handed_out_twice(self):
        with self.s.run('export'):
            self.assertEqual(len(R.export_jobs(self.s, R.waiting(self.s))), 1)
            self.assertEqual(R.export_jobs(self.s, R.waiting(self.s)), [])
            self.s.do('UPDATE batches SET made = ?', db.later(-13))
            self.assertEqual(len(R.export_jobs(self.s, R.waiting(self.s))), 1, 'work never returned is handed out again')

    def test_changed_requirements_are_read_again_and_other_edits_are_not(self):
        self.answer({'id': key(1), **facts()})
        self.read('full', [posting(1, text=TEXT + ' Our office has a new coffee machine.')])
        self.assertEqual(R.waiting(self.s), [])
        self.read('full', [posting(1, text=TEXT.replace('1+ years', '5+ years'))])
        self.assertEqual(len(R.waiting(self.s)), 1)
        self.assertIsNone(R.facts_of(self.s, key(1)), 'facts about the old wording no longer count')

    def test_sponsorship_edit_is_noticed_and_the_new_text_kept(self):
        self.answer({'id': key(1), **facts()})
        self.read('full', [posting(1, text=TEXT + ' We are unable to sponsor visas.')])
        self.assertEqual(len(R.waiting(self.s)), 1)
        self.assertIn('sponsor visas', R.body(self.s, self.job(1)))

    def test_answer_about_old_text_is_refused(self):
        with self.s.run('export'):
            n = R.export_jobs(self.s, R.waiting(self.s))[0]
        self.read('full', [posting(1, text=TEXT + ' You must be a U.S. citizen.')])
        with open(os.path.join(R.folder('out'), f'{n}.json'), 'w') as f:
            json.dump([{'id': key(1), **facts()}], f)
        with self.s.run('import'):
            R.import_batches(self.s, 'test')
        self.assertIsNone(R.facts_of(self.s, key(1)))
        self.assertEqual(len(R.waiting(self.s)), 1)

    def test_old_verdict_falls_when_the_requirements_change(self):
        self.s.do("UPDATE jobs SET old_verdict = 'yes'")
        self.read('full', [posting(1, text=TEXT + ' Our office moved.')])
        self.assertEqual(self.job(1)['old_verdict'], 'yes')
        self.read('full', [posting(1, text=TEXT.replace('1+ years', '8+ years'))])
        self.assertIsNone(self.job(1)['old_verdict'])
        self.assertEqual(len(R.waiting(self.s)), 1)

    def test_short_list_location_keeps_the_fuller_one(self):
        def read(loc):
            self.read('full', [dict(posting(1), loc=loc)])
            return self.job(1)['loc']
        self.s.do("UPDATE jobs SET loc = 'Eden Prairie, MN; Remote', list_loc = NULL")  # brought over from the old search
        self.assertEqual(read('Eden Prairie, MN'), 'Eden Prairie, MN; Remote')
        self.assertEqual(read('Eden Prairie, MN'), 'Eden Prairie, MN; Remote')
        self.assertEqual(read('Austin, TX'), 'Austin, TX')

    def test_old_database_is_upgraded(self):
        self.assertEqual(self.s.one('PRAGMA user_version')[0], len(db.MIGRATIONS))
        self.assertIn('list_loc', self.job(1).keys())

    def test_each_kind_of_fact_changes_the_signature(self):
        base = C.signature('Engineer', TEXT)
        self.assertEqual(base, C.signature('Engineer', TEXT + ' Our office moved.'))
        for line in ('Applications close on January 5, 2027.', 'We do not sponsor visas.', 'You will mentor junior engineers.', 'Must be a U.S. citizen.'):
            self.assertNotEqual(base, C.signature('Engineer', TEXT + ' ' + line), line)

    def test_title_punctuation_keeps_the_old_verdict(self):
        self.read('full', [posting(1, 'Software Engineer - Tools')])
        self.s.do("UPDATE jobs SET old_verdict = 'yes'")
        self.read('full', [posting(1, 'Software Engineer, Tools')])
        self.assertEqual(self.job(1)['old_verdict'], 'yes')
        self.read('full', [posting(1, 'Software Engineer, Payments')])
        self.assertIsNone(self.job(1)['old_verdict'])

    def test_agent_can_check_its_own_file(self):
        with self.s.run('export'):
            n = R.export_jobs(self.s, R.waiting(self.s))[0]
        self.assertEqual(len(R.check_file(n)), 1)
        for quotes, problems in (([], 1), ({}, 0)):  # a list of quotes is what half the pilot's answers had
            with open(os.path.join(R.folder('out'), f'{n}.json'), 'w') as f:
                json.dump([{'id': key(1), **facts(quotes=quotes)}], f)
            self.assertEqual(len(R.check_file(n)), problems)

    def test_late_eligibility_line_reaches_the_reader(self):
        self.assertIn('You must be a U.S. citizen.', R.shorten('We build things together. ' * 500 + 'You must be a U.S. citizen.'))

    def test_quotes_survive_typography(self):
        self.assertTrue(R.found('You’ll need 1–2 years', "you'll need 1-2  years of work"))
        self.assertTrue(R.found('We need ... Python', 'We need strong Python'))
        self.assertFalse(R.found('Python ... we need', 'We need strong Python'))
        self.assertFalse(R.found(' ... ', 'anything'))

    def test_sorted_title_opens_every_job_with_it(self):
        self.read('full', [posting(n, 'Member of Data Staff') for n in (2, 3)])
        self.assertIsNone(self.job(2)['title_ok'])
        self.answer({'id': 0, 'ok': True, 'why': 'level-less'}, kind='titles')
        self.assertEqual((self.job(2)['title_ok'], self.job(3)['title_ok']), (1, 1))


class Decide(unittest.TestCase):
    JOB = {'title_ok': 1, 'loc': 'New York, NY', 'old_verdict': None, 'old_why': None}

    def verdict(self, prefs=PREFS, job=None, **k):
        return D.decide(job or self.JOB, facts(**k), prefs)[0]

    def test_rules(self):
        for want, k in (('yes', {'new_grad': True}), ('yes', {'new_grad': True, 'min_years': 5}), ('yes', {'min_years': 2}), ('no', {'min_years': 3}),
                        ('no', {'min_years': 1, 'level': 'senior'}), ('no', {'new_grad': True, 'level': 'senior'}), ('yes', {'level': 'junior'}), ('unclear', {}), ('yes', {'role': 'adjacent', 'min_years': 0}),
                        ('no', {'role': 'hardware', 'new_grad': True}), ('no', {'clearance': 'required', 'new_grad': True}),
                        ('yes', {'clearance': 'preferred', 'new_grad': True}), ('no', {'citizenship': 'required', 'new_grad': True}),
                        ('yes', {'sponsorship': 'no', 'new_grad': True}), ('no', {'class_years': [2026], 'new_grad': True}),
                        ('yes', {'class_years': [2026, 2027], 'new_grad': True}), ('yes', {'class_years': [2026, 2028], 'new_grad': True}),
                        ('no', {'class_years': [2028], 'new_grad': True}), ('no', {'internship': True, 'new_grad': True}), ('no', {'phd_only': True})):
            self.assertEqual(self.verdict(**k), want, k)

    def test_changing_a_preference_needs_no_reader(self):
        self.assertEqual(self.verdict({**PREFS, 'max_required_years': 3}, min_years=3), 'yes')

    def test_unread_is_never_no(self):
        self.assertEqual(D.decide(self.JOB, None, PREFS)[0], 'unread')

    def test_real_rules_file_parses(self):
        self.assertIn('show_areas', D.preferences())


class Listing(Case):
    def setUp(self):
        super().setUp()
        self.out, self.tracker = os.path.join(self.dir, 'LIST.md'), os.path.join(self.dir, 'TRACKER.md')
        with open(self.tracker, 'w') as f:
            f.write(f'| 2026-12-01 | Acme | Engineer | {posting(0)["url"]} | applied | — |\n')
        self.read('full', [posting(n) for n in range(40)])
        self.s.do("UPDATE jobs SET old_verdict = 'yes'")

    def publish(self, prefs=PREFS, **k):
        with self.s.run('publish'):
            return L.publish(self.s, prefs, out=self.out, tracker=self.tracker, **k)

    def text(self):
        with open(self.out) as f:
            return f.read()

    def test_leaves_out_jobs_he_applied_to(self):
        self.assertEqual(self.publish(), 39)
        with open(self.out) as f:
            self.assertNotIn('/1000)', f.read())

    def similar(self):
        """Two jobs that look like applications under other links: one by its title, one by a number."""
        with open(self.tracker, 'a') as f:
            f.write('| 2026-12-01 | Acme | Platform Engineer | https://elsewhere.com/x | applied | — | acme-platform | | |\n'
                    '| 2026-12-01 | Parent of Acme | Other | https://elsewhere.com/y | rejected | — | | | 87654321; note |\n')
        self.s.do("UPDATE jobs SET title = 'Platform Engineer' WHERE key = ?", key(5))
        self.s.do("UPDATE jobs SET url = 'https://acme.com/jobs/87654321' WHERE key = ?", key(6))

    def compare(self, **answers):
        """An agent's round: {application id: same}."""
        with self.s.run('applied-to-check'):
            made = A.to_check(self.s, L.listed(self.s, A.Applications(self.tracker)))
        for name in made:
            pairs = json.load(open(name))
            with open(pairs[0]['save_to'], 'w') as f:
                json.dump({p['id']: {'same': answers[p['application']['id']], 'why': 'read both'} for p in pairs if p['application']['id'] in answers}, f)
            with self.s.run('compared'):
                A.compared(self.s, pairs[0]['save_to'])
        return made

    def test_a_script_never_decides_he_applied_under_another_link(self):
        self.publish()
        self.similar()
        self.assertEqual(self.publish(), 39)
        self.assertIn('maybe the same as your applied of Dec 1, Platform Engineer', self.text())

    def test_an_agent_decides_it_and_is_asked_once(self):
        self.publish()
        self.similar()
        other = '2026-12-01 Parent of Acme Other'
        self.compare(**{'acme-platform': True, other: False})
        self.assertEqual(self.publish(), 38)
        self.assertNotIn('maybe the same', self.text())
        self.assertEqual(self.compare(), [])

    def test_an_unsure_agent_leaves_the_job_with_its_note(self):
        self.publish()
        self.similar()
        self.compare(**{'acme-platform': None})
        self.assertEqual(self.publish(), 39)
        self.assertIn('maybe the same', self.text())
        self.assertEqual(len(self.compare()), 1, 'the pair nobody answered is asked again')

    def recent(self, **k):
        return L.recent(self.s, PREFS, tracker=self.tracker, **k)

    def test_recent_shows_the_window_and_what_the_last_run_added(self):
        self.publish()
        self.s.do("UPDATE jobs SET posted = '2026-01-01'")
        self.s.do("UPDATE jobs SET posted = ? WHERE key = ?", db.now()[:10], key(7))
        self.s.do("UPDATE published SET at = '2026-01-01 00:00:00'")
        self.assertEqual([r['key'] for r in self.recent()[1]], [key(7)])
        self.s.do('UPDATE published SET keys = ?', json.dumps([key(n) for n in range(40) if n != 8]))
        self.assertEqual({(r['key'], r['new']) for r in self.recent()[1]}, {(key(7), False), (key(8), True)})
        self.assertEqual(len(self.recent(everything=True)[1]), 39)

    def test_a_run_that_publishes_twice_keeps_its_new_marks(self):
        self.publish()
        self.s.do("UPDATE published SET at = '2026-01-01 00:00:00', keys = ?", json.dumps([key(n) for n in range(40) if n != 8]))
        for _ in range(2):
            self.publish()
            self.assertEqual([x.split('](')[1].split(')')[0] for x in self.text().splitlines() if x.startswith('| ') and '**new**' in x], [posting(8)['url']])
        self.assertEqual(json.loads(self.s.one('SELECT stats FROM runs ORDER BY id DESC LIMIT 1')[0])['listed new'], 1)

    def test_all_is_by_tier_then_newest_then_entry_level(self):
        self.s.do("UPDATE jobs SET posted = '2026-12-01'")
        self.s.do("UPDATE jobs SET posted = '2026-11-01', title = 'Software Engineer, New Grad' WHERE key = ?", key(5))
        self.s.do("UPDATE jobs SET title = 'Software Engineer, New Grad' WHERE key = ?", key(6))
        self.s.do("UPDATE jobs SET posted = '', first_seen = '2026-12-20 09:00:00' WHERE key = ?", key(7))
        self.publish()
        got = [r['key'] for r in self.recent(everything=True)[1]]
        self.assertEqual((got[:2], got[-1]), ([key(7), key(6)], key(5)))

    def test_agents_get_undated_jobs_by_the_day_they_were_found(self):
        self.s.do("UPDATE jobs SET posted = '2026-12-10' WHERE key = ?", key(1))
        self.s.do("UPDATE jobs SET posted = '', first_seen = '2026-12-20 01:00:00' WHERE key = ?", key(2))
        self.s.do("UPDATE jobs SET posted = '', first_seen = '2026-12-01 23:59:59' WHERE key = ?", key(3))
        rows = sorted((self.job(n) for n in (1, 2, 3)), key=lambda j: R.rank(self.s, j))
        self.assertEqual([r['key'] for r in rows], [key(2), key(1), key(3)])

    def test_recent_says_how_many_stretches_it_leaves_out(self):
        self.publish()
        self.s.do("UPDATE decisions SET verdict = 'stretch' WHERE job_key = ?", key(7))
        what, rows = self.recent(everything=True)
        self.assertEqual(len(rows), 38)
        self.assertIn('Left out: 1 stretches', what)
        self.assertEqual(len(self.recent(everything=True, stretches=True)[1]), 39)

    def test_recent_gives_scripts_plain_dates(self):
        self.publish()
        self.s.do("UPDATE jobs SET ends = '2027-01-05' WHERE key = ?", key(7))
        self.assertIn('2027-01-05', {j['deadline'] for j in L.as_data(self.recent(everything=True)[1])})

    def test_marks_and_order(self):
        self.s.do("UPDATE jobs SET title = 'Software Engineer, New Grad' WHERE key = ?", key(9))
        self.s.do("UPDATE jobs SET no_sponsor = 1, last_seen = '2026-12-01 00:00:00', ends = '2027-01-05' WHERE key = ?", key(9))
        self.publish()
        first = next(x for x in self.text().splitlines() if '](http' in x)
        self.assertIn('New Grad](https://boards.greenhouse.io/acme/jobs/1009) (no sponsorship, last seen Dec 1)', first)
        self.assertIn('| Jan 5 |', first)

    def test_a_better_filter_reaches_saved_jobs(self):
        self.s.do("UPDATE jobs SET title_ok = 0, old_verdict = NULL WHERE key = ?", key(3))
        self.s.do("UPDATE jobs SET title = 'Registered Nurse', old_verdict = NULL WHERE key = ?", key(4))
        with self.s.run('x'):
            titles.refilter(self.s)
        self.assertEqual((self.job(3)['title_ok'], self.job(4)['title_ok']), (1, 0))
        self.s.do("UPDATE jobs SET title_ok = 0 WHERE key = ?", key(3))
        self.publish()
        self.assertEqual(self.job(3)['title_ok'], 1, 'publish applies the filter')

    def test_renamed_job_is_not_a_loss(self):
        self.publish()
        with self.s.run('x'), self.s.tx():
            self.s.do('PRAGMA defer_foreign_keys = ON')
            for table, col in (('facts', 'job_key'), ('decisions', 'job_key'), ('jobs', 'key')):
                self.s.do(f"UPDATE {table} SET {col} = 'new' WHERE {col} = ?", key(5))
            self.s.event('job.rekeyed', 'new', was=key(5))
        before = len(self.text().splitlines())
        self.publish()
        self.assertEqual(len(self.text().splitlines()), before)

    def test_mass_loss_is_held(self):
        self.publish()
        before = self.text()
        self.s.do("UPDATE jobs SET old_verdict = 'no'")
        with self.assertRaises(L.Held):
            self.publish()
        self.assertEqual(self.text(), before)
        self.assertEqual(len(self.events('list.held')), 1)
        self.assertEqual(self.publish(force=True), 0)

    def test_closed_jobs_do_not_hold_the_list(self):
        self.publish()
        self.s.do("UPDATE jobs SET closed = '2026-12-23 00:00:00'")
        self.assertEqual(self.publish(), 0)

    def test_every_flip_is_in_the_history(self):
        self.publish()
        self.s.do("UPDATE jobs SET old_verdict = 'no' WHERE key = ?", key(1))
        self.publish()
        self.assertIn('verdict=no', M.why(self.s, posting(1)['url']))


class Measures(Case):
    def test_no_data_and_small_samples_never_pass(self):
        self.assertEqual(M.share('x', 0, 0, 0.9).state, 'no data')
        self.assertEqual(M.share('x', 5, 5, 0.9).state, 'too few')
        self.assertEqual(M.share('x', 95, 100, 0.9).state, 'pass')
        self.assertEqual(M.share('x', 80, 100, 0.9).state, 'FAIL')

    def test_wilson_matches_a_known_value(self):
        lo, hi = M.wilson(8, 10)
        self.assertAlmostEqual(lo, 0.490, 3)
        self.assertAlmostEqual(hi, 0.943, 3)

    def test_labels_catch_a_miss_and_a_wrong_listing(self):
        self.read('full', [posting(n, text=TEXT + str(n)) for n in range(4)])
        for n, y in enumerate((1, 9, 1, 9)):
            h = self.job(n)['desc_hash']
            self.s.do("INSERT INTO facts (job_key, sig, desc_hash, reader, prompt, at, data) VALUES (?, ?, ?, 't', 1, '', ?)",
                      key(n), self.job(n)['sig'], h, json.dumps(facts(min_years=y)))
        for n, good in enumerate((True, True, False, False)):
            M.label(self.s, posting(n)['url'], good)
        got = M.against_labels(self.s, PREFS, 'him')
        self.assertEqual([got[a, b] for a in (True, False) for b in (True, False)], [1, 1, 1, 1])

    def test_good_jobs_we_never_saved_or_dropped_are_misses(self):
        self.read('full', [posting(1)])
        self.s.do('UPDATE jobs SET title_ok = 0')
        self.assertTrue(M.label(self.s, posting(1)['url'], True))
        self.assertFalse(M.label(self.s, posting(99)['url'], True))
        self.assertEqual(M.against_labels(self.s, PREFS, 'him')[True, False], 2)

    def test_jobs_without_a_description_are_named_with_the_reason(self):
        self.read('full', [posting(1), posting(2)])
        self.s.do('UPDATE jobs SET desc_hash = NULL')
        with self.s.run('x'):
            self.s.do('UPDATE jobs SET desc_fails = 1 WHERE key = ?', key(1))
            self.s.event('description.failed', key(1), why='HTTP 500')
        self.assertEqual(sorted(w for _, w in M.undescribed(self.s)), ['failed 1 times: HTTP 500', 'not tried yet'])
        with mock.patch.object(M, 'public_jobs', return_value=[]):
            m = next(m for m in M.health(self.s, PREFS) if m.name == 'Open jobs with a description')
        self.assertNotEqual(m.state, 'pass')

    def test_sampled_drops_can_be_judged(self):
        with self.s.run('collect'):
            C.sync_boards(self.s, [BOARD])
            samples = C.Samples()
            C.save_read(self.s, BOARD, 'full', [posting(1, 'Registered Nurse')], '', 1, samples)
            samples.save(self.s)
        n = self.s.one('SELECT id FROM dropped_samples')[0]
        M.judge_drop(self.s, n, True)
        with mock.patch.object(M, 'public_jobs', return_value=[]):
            self.assertIn('too few', [m.state for m in M.health(self.s, PREFS)])
        self.assertRaises(KeyError, M.judge_drop, self.s, 999, True)

    def test_health_runs_on_an_empty_database(self):
        with mock.patch.object(M, 'public_jobs', return_value=[]):
            self.assertEqual({m.state for m in M.health(self.s, PREFS)}, {'no data'})

    def test_samples_are_random_and_bounded(self):
        s = C.Samples(5, random.Random(1))
        for n in range(1000):
            s.offer('a', n)
        self.assertEqual(len(s.kept['a']), 5)
        self.assertGreater(max(s.kept['a']), 100)


class Eightfold(unittest.TestCase):
    """12 new US jobs, 1 abroad, 2 saved: one still there, one gone."""
    def read(self, listed, known, live=(), pages=()):
        E, asked = sources.eightfold, []
        job = lambda n: {'title': f'Engineer {n}', 'loc': 'Austin, TX', 'date': '', 'url': f'https://x.eightfold.ai/careers/job/{n}'}

        def one(host, domain, n):
            asked.append(n)
            return job(n) if n in live else None
        page = lambda off: ([job(n) for n in pages[off:off + 10]], len(pages))
        with mock.patch.object(E, 'sitemap', lambda *_: listed), mock.patch.object(E, 'one', one), mock.patch.object(E, 'lists', lambda *_: [page]):
            outcome, jobs, _ = E.read('eightfold:x.eightfold.ai/x.com', {n: (job(n), f) for n, f in known.items()})
        return outcome, {E.number(j['url']) for j in jobs}, asked

    def test_only_new_jobs_are_looked_up(self):
        n = [str(1000000 + i) for i in range(100)]
        listed = {**{x: '-engineer-austin-texas-united-states' for x in n}, '2000000': '-engineer-pune-india'}
        known = {**dict.fromkeys(n[:98], False), '3000000': True, '3000001': True, n[0]: True, **dict.fromkeys(n[1:5], True)}
        outcome, got, asked = self.read(listed, known, live={n[99], '3000001'}, pages=[n[98]] + n[:98])
        self.assertEqual((outcome, asked), ('full', [n[99], '3000000', '3000001']))
        self.assertEqual(got, set(n) | {'3000001'})  # not the one abroad, nor the one that is gone

    def test_a_board_never_read_is_read_to_its_end(self):
        n = [str(1000000 + i) for i in range(95)]
        outcome, got, asked = self.read({x: '-united-states' for x in n}, dict.fromkeys(n[:50], False), pages=n)
        self.assertEqual((outcome, len(got), asked), ('full', 95, []))

    def test_an_empty_file_means_reading_the_pages(self):
        with mock.patch.object(sources.eightfold.boardread, 'read', lambda _: mock.Mock(full=True, jobs=[], note='pages')):
            self.assertEqual(self.read({}, {'1000000': True})[0], 'full')


class Queue(unittest.TestCase):
    def test_deadline_stops_new_work(self):
        got = list(C.fan_out([1, 2], lambda _: 'gh', lambda _: ('full',), C.Breaker(), time.monotonic() - 1))
        self.assertEqual([r for _, r in got], [None, None])

    def test_different_postings_keep_different_keys(self):
        for a, b in (('https://www.valvesoftware.com/en/jobs?job_id=14', 'https://www.valvesoftware.com/en/jobs?job_id=85'),
                     ('https://x.wd1.myworkdayjobs.com/careers/job/NY/A_R25_0000003306', 'https://x.wd1.myworkdayjobs.com/careers/job/NY/B_R26_0000003306'),
                     ('https://jobs.jobvite.com/t/job/oXAPAfwG', 'https://jobs.jobvite.com/t/job/oxAPAfwg'),
                     ('https://e.fa.us6.oraclecloud.com/hcmUI/CandidateExperience/en/sites/CX/job/190000FL', 'https://e.fa.us6.oraclecloud.com/hcmUI/CandidateExperience/en/sites/CX/job/190000GX')):
            self.assertNotEqual(sources.key(a), sources.key(b))
        self.assertEqual(sources.key('https://x.wd1.myworkdayjobs.com/careers/job/NY/A_JR123'), sources.key('https://x.wd1.myworkdayjobs.com/en-US/careers/job/LA/Renamed_JR123?src=1'))

    def test_atlassian_job_is_one_job_on_both_sites(self):
        self.assertEqual(sources.key('https://www.atlassian.com/company/careers/details/25813'),
                         sources.key('https://campus-americas.icims.com/jobs/25813/software-engineer%2c-2027-graduate-u.s./job'))

    def test_shared_board_goes_to_the_company_it_is_named_after(self):
        with mock.patch.object(sources.postings, 'specs', return_value={'gh:spacex': ['SpaceXAI (xAI)', 'SpaceX']}):
            b = sources.boards()[0]
        self.assertEqual((b.company, b.names), ('SpaceX', ('SpaceXAI (xAI)', 'SpaceX')))

    def test_errors_are_classified(self):
        self.assertEqual(sources.classify(sources.boardread.Blocked('HTTP 403')), 'blocked')
        self.assertEqual(sources.classify(sources.boardread.Failed('HTTP 429')), 'throttled')
        self.assertEqual(sources.classify(sources.boardread.Failed('no such board')), 'missing')
        self.assertEqual(sources.classify(sources.boardread.Failed('timed out')), 'failed')


FIT = {**PREFS, 'judging': 'fit', 'since': '2026-12-18', 'undated_since': '2026-12-26'}


class Judging(Case):
    """The agent's own judgment, beside the fixed rules."""
    JOB = {'title_ok': 1, 'loc': 'New York, NY', 'old_verdict': None, 'old_why': None}

    def setUp(self):
        super().setUp()
        self.judge_by('fit')

    def test_judgment_decides_except_for_three_hard_rules(self):
        for f, verdict in ((facts(fit='good', fit_why='x', min_years=5, internship=True), 'yes'), (facts(fit='stretch', fit_why='x', class_years=[2026]), 'stretch'),
                           (facts(fit='no', fit_why='x', new_grad=True), 'no'), (facts(fit='good', fit_why='x', citizenship='required'), 'no'),
                           (facts(fit='good', fit_why='x', clearance='required'), 'no'), (facts(fit='good', fit_why='x', phd_only=True), 'no'),
                           (facts(fit='good', fit_why='x', clearance='preferred'), 'yes'), (facts(min_years=5), 'no')):
            self.assertEqual(D.decide(self.JOB, f, FIT)[0], verdict, f)

    def test_switching_back_needs_no_new_reading(self):
        f = facts(fit='stretch', fit_why='Asks 3 years', min_years=3)
        self.assertEqual((D.decide(self.JOB, f, FIT)[0], D.decide(self.JOB, f, PREFS)[0]), ('stretch', 'no'))

    def test_an_answer_without_a_judgment_is_refused(self):
        self.assertIn('fit', R.problem(facts(), TEXT, judged=True))
        self.assertIn('fit_why', R.problem(facts(fit='good', fit_why=' '), TEXT, judged=True))
        self.assertEqual(R.problem(facts(fit='good', fit_why='Open to new grads'), TEXT, judged=True), '')

    def test_internships_are_sorted_by_the_work(self):
        for title, cut in (('Software Engineer Intern, Summer 2027', 'pass'), ('Software Engineering Co-op', 'pass'), ('Marketing Intern', 'unsure'), ('AI Engineer, Master’s/PhD New Grad (2027)', 'pass'),
                           ('Senior Manager, Intern Programs', 'drop'), ('2027 Summer Internship Program', 'unsure'), ('Software Engineer, New Grad 2026', 'pass'),
                           ('PhD Research Intern', 'drop'), ('Senior Software Engineer', 'drop'), ('Mechanical Engineering Intern', 'unsure'), ('Data Science Intern', 'unsure')):
            self.assertEqual(titles.first_cut(title, students=True)[0], cut, (title, titles.first_cut(title, students=True)))
            if 'Intern' in title or 'Co-op' in title or 'PhD' in title:
                self.assertEqual(titles.first_cut(title)[0], 'drop', title)

    def test_no_title_is_turned_down_by_keywords(self):
        self.judge_by('fit')
        self.read('full', [{**posting(1, 'Release Engineer, Internal Tooling', text=TEXT), 'date': db.now()[:10]}, posting(2, 'Registered Nurse'), posting(3, 'Cashier', loc='Pune, India')])
        self.assertIsNone(self.job(1))
        P.save(self.s, 'Pune, India', {'where': 'out', 'areas': []}, 'x', db.now())
        self.assertEqual(set(R.waiting_titles(self.s, FIT)), {'release engineer, internal tooling', 'registered nurse'})
        with self.s.run('export'):
            n = R.export_titles(self.s, prefs=FIT)[0]
        items = json.load(open(os.path.join(R.folder('in'), f'{n}.json')))
        json.dump([{'id': x['id'], 'ok': 'Release' in x['title'], 'why': 'x'} for x in items], open(os.path.join(R.folder('out'), f'{n}.json'), 'w'))
        with self.s.run('import'):
            R.import_batches(self.s, 'x')
            C.reconsider(self.s, FIT)
        self.assertEqual((self.job(1)['title_ok'], bool(self.job(1)['desc_hash']), self.job(2)), (1, True, None))
        self.assertEqual(R.waiting_titles(self.s, FIT), {})

    def test_list_has_its_sections_and_both_answers(self):
        self.read('full', [posting(n, text=TEXT) for n in (1, 2, 3)] + [posting(4, loc='', text=TEXT)])
        with self.s.run('import'):
            P.save(self.s, 'New York, NY', {'where': 'in', 'areas': ['New York']}, 'x', db.now())
            for n, fit in ((1, 'good'), (2, 'stretch'), (3, 'no'), (4, 'good')):
                j = self.job(n)
                self.s.do('INSERT INTO facts (job_key, sig, desc_hash, reader, prompt, at, data) VALUES (?, ?, ?, ?, 4, ?, ?)', j['key'], j['sig'], j['desc_hash'],
                          'x', db.now(), json.dumps(facts(fit=fit, fit_why=f'why {n}', min_years=4)))
        tracker, out = os.path.join(self.dir, 't.md'), os.path.join(self.dir, 'LIST.md')
        open(tracker, 'w').close()
        with self.s.run('publish'):
            self.assertEqual(L.publish(self.s, FIT, out=out, tracker=tracker), 3)
        text = open(out).read()
        good, stretch, unknown = (text.index(h) for h in ('## Good fits (1)', '## Stretches (1)', '## Location unknown (1)'))
        self.assertTrue(good < text.index('why 1') < stretch < text.index('why 2') < unknown < text.index('why 4'))
        self.assertNotIn('why 3', text)
        self.assertEqual({r['rules_verdict'] for r in self.s.all('SELECT * FROM decisions')}, {'no'})


class Places(Case):
    def sort(self, answers):
        """One round of location sorting, as the workflow does it."""
        with self.s.run('export'):
            made = R.export_places(self.s, FIT)
        for n in made:
            items = json.load(open(os.path.join(R.folder('in'), f'{n}.json')))
            json.dump([{'id': x['id'], **answers[x['location']]} for x in items if x['location'] in answers], open(os.path.join(R.folder('out'), f'{n}.json'), 'w'))
        with self.s.run('import'):
            R.import_batches(self.s, 'x')
            C.reconsider(self.s, FIT)
        return made

    def test_agent_answer_beats_the_patterns(self):
        self.assertTrue(P.areas(self.s, 'Guatemala (Virtual)'))
        P.save(self.s, 'Guatemala (Virtual)', {'where': 'out', 'areas': []}, 'x', db.now())
        self.assertEqual((P.areas(self.s, 'Guatemala  (Virtual)'), P.in_range(self.s, 'Guatemala (Virtual)')), ((), False))

    def test_a_job_that_looked_abroad_comes_back(self):
        self.read('full', [posting(1, loc='London, ON; Toronto House, India St', text=TEXT), posting(2, loc='Pune, India', text=TEXT), posting(3, loc='Boise, ID')])
        self.assertIsNone(self.job(2))
        first = self.s.one('SELECT MIN(first_seen) FROM dropped')[0]
        self.sort({'London, ON; Toronto House, India St': {'where': 'in', 'areas': ['Toronto']}, 'Pune, India': {'where': 'out', 'areas': []}, 'Boise, ID': {'where': 'in', 'areas': []}})
        self.assertEqual((self.job(1)['first_seen'], bool(self.job(1)['desc_hash'])), (first, True))
        self.assertIsNone(self.job(2))
        self.assertEqual(self.sort({}), [], 'each text is asked about once')

    def test_only_recent_titles_that_may_fit_are_asked_about(self):
        self.read('full', [posting(1, title='Nurse', loc='Pune, India'), {**posting(2, loc='Oslo, Norway'), 'date': '2026-11-01'}, {**posting(3, loc='Berlin, Germany'), 'date': ''}])
        self.assertNotIn('Boise, ID', R.waiting_places(self.s, {**FIT, 'undated_since': '2999-01-01'}))

    def test_wrong_answers_are_refused(self):
        for a, ok in (({'where': 'in', 'areas': ['Remote']}, True), ({'where': 'here', 'areas': []}, False), ({'where': 'in', 'areas': ['Texas']}, False),
                      ({'where': 'out', 'areas': ['Remote']}, False), ({'where': 'in'}, False)):
            self.assertEqual(not P.problem(a), ok, a)

    def test_a_vague_place_is_found_in_the_posting(self):
        self.judge_by('fit')
        text = TEXT + ' This role is based in Austin, TX.'
        self.read('full', [posting(1, loc='2 Locations', text=text)])
        self.assertIn('place', R.problem(facts(fit='good', fit_why='x'), text, True, True))
        self.assertIn('place', R.problem(facts(fit='good', fit_why='x', place='Chicago, IL'), text, True, True))
        P.save(self.s, '2 Locations', {'where': 'unknown', 'areas': []}, 'x', db.now())
        with self.s.run('export'):
            [n] = R.export_jobs(self.s, R.waiting(self.s, prefs=FIT))
        [item] = json.load(open(os.path.join(R.folder('in'), f'{n}.json')))
        self.assertTrue(item['location_unknown'])
        json.dump([{'id': item['id'], **facts(fit='good', fit_why='x', place='Austin, TX')}], open(os.path.join(R.folder('out'), f'{n}.json'), 'w'))
        self.assertEqual(R.check_file(n), [])
        with self.s.run('import'):
            R.import_batches(self.s, 'x')
            L.redecide(self.s, FIT)
        self.assertEqual(self.job(1)['loc'], 'Austin, TX')
        self.assertEqual(R.waiting_places(self.s, FIT), ['Austin, TX'], 'the new place is sorted like any other')
        self.read('full', [posting(1, loc='2 Locations', text=text)])
        self.assertEqual(self.job(1)['loc'], 'Austin, TX', 'the board repeating itself does not undo it')


class TwoTexts(Case):
    """A board's list and the job's own page word one posting differently. That is not an edit."""
    PAGE = 'Skip to main content. Software Engineer. Apply now. ' + TEXT + ' Pay: $100,000. 401k. Bachelor degree required.' + ' Benefits and perks for all. ' * 20
    LONG = TEXT + ' Our team ships every week and learns together. ' * 20

    def save(self, text, source):
        with self.s.run('describe'):
            C.save_description(self.s, key(1), text, source)
        return R.body(self.s, self.job(1))

    def setUp(self):
        super().setUp()
        self.read('full', [posting(1, text=self.LONG)])
        self.s.do("UPDATE jobs SET old_verdict = 'yes'")

    def test_the_other_source_is_not_an_edit(self):
        for text, source in ((self.PAGE, 'page'), (self.LONG, 'list'), (self.PAGE, 'page')):
            self.assertEqual(self.save(text, source), self.LONG)
        self.assertEqual((self.events('job.edited'), self.job(1)['old_verdict']), ([], 'yes'))

    def test_a_real_edit_on_either_source_counts(self):
        self.save(self.PAGE, 'page')
        new = self.PAGE.replace('1+ years', '6+ years')
        self.assertEqual(self.save(new, 'page'), new)
        self.assertEqual((len(self.events('job.edited')), self.job(1)['old_verdict']), (1, None))

    def test_a_summary_never_replaces_the_posting(self):
        self.save(self.PAGE, 'page')
        self.assertEqual(self.save('We need 1+ years of experience. We build payment software for shops and banks all over the world.', 'page'), self.LONG)
        self.assertEqual((self.job(1)['old_verdict'], len(self.events('description.shorter'))), ('yes', 1))

    def test_a_first_short_text_gives_way_to_the_full_one(self):
        self.read('full', [posting(2, text=TEXT[:200])])
        with self.s.run('describe'):
            C.save_description(self.s, key(2), self.LONG, 'page')
        self.assertEqual(R.body(self.s, self.job(2)), self.LONG)

    def test_other_jobs_under_a_posting_do_not_change_it(self):
        self.save(self.PAGE + ' Related Jobs Software Engineer, 2+ years of experience required.', 'page')
        self.save(self.PAGE + ' Related Jobs Data Engineer, 5+ years of experience required.', 'page')
        self.assertEqual(self.events('job.edited'), [])


class OnItsOwn(unittest.TestCase):
    def test_nothing_but_the_one_time_import_names_the_old_search(self):
        folder = os.path.dirname(L.__file__)
        for name in sorted(os.listdir(folder)):
            if name.endswith('.py') and name != 'legacy.py':
                with open(os.path.join(folder, name)) as f:
                    self.assertNotRegex(f.read(), r"new-grad-timeline|full-search|'timeline'|sys\.path", name)


class PublicLists(Case):
    LIST = Board('builtin:', 'Built In', 5)

    def setUp(self):
        super().setUp()
        for name, value in (('load_companies', [{'id': 1, 'name': 'Acme', 'tier': 1, 'keys': ['acme']}]),):
            p = mock.patch(f'jobsearch.common.{name}', lambda v=value: v)
            p.start()
            self.addCleanup(p.stop)

    def item(self, n, company='Acme Inc.', title='Software Engineer', **k):
        return {**posting(n, title), 'url': f'https://builtin.com/job/x/{90000 + n}', 'company': company, **k}

    def rows(self, where="spec = 'builtin:'"):
        return self.s.all(f'SELECT * FROM jobs WHERE {where} ORDER BY key')

    def test_job_is_saved_under_its_own_company_and_tier(self):
        self.read('partial', [self.item(1), self.item(2, 'Tiny Startup')], board=self.LIST)
        self.assertEqual([(r['company'], r['tier']) for r in self.rows()], [('Acme', 1), ('Tiny Startup', 5)])

    def test_own_board_wins_over_the_list(self):
        self.read('full', [posting(1)])
        self.read('partial', [self.item(1), self.item(2, title='Data Engineer')], board=self.LIST)
        self.assertEqual(self.rows(), [])  # the first is on its board; the second would be, if it were open
        self.assertEqual(self.job(1)['spec'], 'gh:acme')

    def test_employer_link_is_kept_even_when_its_board_was_read(self):
        self.read('full', [posting(1)])
        self.read('partial', [{**posting(7, 'Data Engineer'), 'company': 'Acme'}, {**posting(1), 'company': 'Acme'}], board=Board('github:', 'GitHub', 5))
        self.assertEqual([r['key'] for r in self.rows("spec = 'github:'")], [key(7)])
        self.assertEqual(self.job(1)['spec'], 'gh:acme')

    def test_list_copy_closes_once_the_board_has_the_job(self):
        self.read('partial', [self.item(1)], board=self.LIST)
        self.read('full', [posting(1)])
        with self.s.run('collect'):
            C.close_doubles(self.s)
        self.assertTrue(self.rows()[0]['closed'])
        self.assertIsNone(self.job(1)['closed'])

    def test_missing_from_a_list_closes_nothing_and_a_closed_job_stays_closed(self):
        for _ in range(4):
            self.read('partial', [self.item(1, 'Tiny')], 24, self.LIST)
        self.read('partial', [], 24, self.LIST)
        self.assertIsNone(self.rows()[0]['closed'])
        with self.s.run('describe'):
            C.close(self.s, self.rows()[0]['key'], 'its page says so')
        self.read('partial', [self.item(1, 'Tiny')], board=self.LIST)
        self.assertTrue(self.rows()[0]['closed'])

    def test_same_job_on_two_lists_is_saved_once(self):
        self.read('partial', [self.item(1, 'Tiny, Inc.')], board=self.LIST)
        self.read('partial', [{**self.item(1, 'Tiny'), 'url': 'https://app.joinhandshake.com/public/jobs/12000001'},
                              {**self.item(1, 'Tiny', loc='Austin, TX'), 'url': 'https://app.joinhandshake.com/public/jobs/12000002'}], board=Board('handshake:', 'Handshake', 5))
        self.assertEqual([r['loc'] for r in self.rows("spec = 'handshake:'")], ['Austin, TX'])

    def test_signed_in_list_is_copied_from_the_log(self):
        import datetime as dt
        page = """Title: Jobs | Handshake
URL: https://app.joinhandshake.com/job-search?page=1
Source element: <main>
---
2 jobs found
Tiny
Software Engineer
$80K/yr · Full-time
CMU collection
Austin, TX + 7
∙
3d ago
Other, Inc.
Nurse
Full-time
Promoted
∙
Remote
∙
New

Tab Context:"""
        links = """- button "Tiny Software Engineer $80K/yr · Full-time CMU collection Austin, TX + 7 3d ago" [ref_1] href="/job-search/11?page=1"
- button "Save Nurse" [ref_2]"""
        jobs, lost = C.school_list([page, links], dt.date(2027, 1, 1))
        self.assertEqual(jobs, [{'id': 11, 'company': 'Tiny', 'title': 'Software Engineer', 'loc': 'Austin, TX + 7', 'posted': '2026-12-29'}])
        self.assertEqual(len(lost), 1)  # seen without its link

    def test_signed_in_handshake_jobs(self):
        boards, today = [Board('school:', 'Handshake, signed in', 5)], db.now()[:10]
        seen = {'jobs': [{'id': n, 'company': f'Tiny {n}', 'title': 'Software Engineer', 'loc': 'Austin, TX', 'posted': p} for n, p in ((1, today), (2, 'on or before ' + today), (3, '2020-01-01'))], 'problem': None}
        with mock.patch.object(C.paths, 'VAR', self.dir):
            with self.s.run('school'):
                C.school(self.s, boards, {**seen, 'problem': 'blocked', 'why': 'bot check'})
            self.assertEqual(C.school_stop(), 'a week')  # a read that was stopped doesn't count
            self.assertEqual({r['url'] for r in self.rows("spec = 'school:'")}, {lists.SIGNED_IN + '1', lists.SIGNED_IN + '2'})
            with self.s.run('school'):
                C.school(self.s, boards, seen)
            self.assertEqual(C.school_stop(), 'the jobs of the last read: 1 2 3')
            with self.s.run('describe'):  # the second has no public page
                C.describe(self.s, read=lambda url, *_: ('ok', 'x' * 900, {}) if url == lists.PUBLIC + '1' else ('closed', '', {}), log=lambda *_: None)
            self.assertEqual([(r['url'], r['closed'], bool(r['desc_hash'])) for r in self.rows("spec = 'school:'")], [(lists.PUBLIC + '1', None, True), (lists.SIGNED_IN + '2', None, False)])
            with self.s.run('to-open'):
                made = C.to_open(self.s)
            with open(made[0]) as f:
                self.assertEqual([x['url'] for x in json.load(f)], [lists.SIGNED_IN + '2'])

    def test_places_not_shown_may_be_in_his_areas(self):
        P = C.places
        for loc in ('Chicago, IL + 21', 'Chicago, IL', 'New York, NY + 2'):
            P.save(self.s, loc, {'where': 'in', 'areas': [x for x in P.common.RULES['show_areas'][:1] if 'New York' in loc]}, 't', db.now())
        self.assertEqual([P.unknown(self.s, x) for x in ('Chicago, IL + 21', 'Chicago, IL', 'New York, NY + 2')], [True, False, False])
        self.assertTrue(P.worth_reading(self.s, 'Chicago, IL + 21'))

    def test_lead_becomes_the_employers_posting(self):
        lead = 'https://jobright.ai/jobs/info/6b1ac2e049662caa721ad3f'
        self.read('partial', [{**self.item(n, f'Tiny {n}'), 'url': lead + str(n)} for n in (1, 2, 3)], board=Board('jobright:', 'newgrad-jobs.com', 5))
        with self.s.run('leads'):
            made = C.leads(self.s)
        with open(made[0]) as f:
            ids = [x['id'] for x in json.load(f)]
        self.assertEqual(len(ids), 3)
        with self.s.run('to-open'):
            self.assertEqual(C.to_open(self.s), [])  # we may not read the lead's own page
        with self.s.run('found'):
            C.found(self.s, {ids[0]: 'https://jobs.lever.co/tiny/0a0a0a0a-0a0a-0a0a-0a0a-0a0a0a0a0a0a', ids[1]: '', ids[2]: 'https://www.linkedin.com/jobs/view/1'})
        still = self.rows('closed IS NULL')
        self.assertEqual({r['key'] for r in still}, {'0a0a0a0a-0a0a-0a0a-0a0a-0a0a0a0a0a0a', ids[2]})

    def test_lists_never_go_to_browser_agents(self):
        self.read('blocked', [], board=self.LIST)
        with self.s.run('sites-to-open'):
            self.assertEqual(C.sites_to_open(self.s, [self.LIST], {}, failed=True), [])


class ListPages(Case):
    def test_one_failing_site_does_not_stop_the_github_lists(self):
        rows = [{'url': f'https://bad.example/{n}', 'spec': 'github:', 'title': 'x'} for n in range(40)] + [{'url': 'https://good.example/1', 'spec': 'github:', 'title': 'x'}]
        with self.s.run('describe'), mock.patch.dict(sources.WORKERS, {'github': 1}):
            got = list(C.read_pages(self.s, rows, lambda url, *a: ('failed' if 'bad' in url else 'ok', '', {}), time.monotonic() + 60, 'descriptions', 'pages', print))
        self.assertEqual(sum(g is None for _, g in got), 40 - C.POSTING_FAILS)
        self.assertEqual([g[0] for r, g in got if 'good' in r['url']], ['ok'])


class ReadingLists(unittest.TestCase):
    def test_built_in_dates(self):
        import datetime as dt
        day = dt.date(2026, 12, 30)
        for words, want in (('6 Days Ago', '2026-12-24'), ('An Hour Ago', '2026-12-30'), ('15 Minutes Ago', '2026-12-30'), ('Yesterday', '2026-12-29'),
                            ('One Month Ago', 'on or before 2026-11-30'), ('Reposted 8 Days Ago', 'on or before 2026-12-22'), ('Reposted 4 Months Ago', 'on or before 2026-09-01')):
            self.assertEqual(lists.when(words, day), want, words)

    def handshake(self, open_now, known, broken=None, old=(), size=200):
        asked = []

        def get(_, url):
            if url.endswith('.xml'):
                return '<loc>https://x/1/</loc>'
            if url == 'https://x/1/':
                return ''.join(f'<loc>https://app.joinhandshake.com/public/jobs/{n}</loc>' for n in open_now)
            n = int(url.split('/')[-1])
            asked.append(n)
            if n == broken:
                raise lists.Blocked('HTTP 403')
            if broken == 'down' and 104 in asked[:-1]:
                raise lists.Failed('timed out')
            return '<script type="application/ld+json">' + json.dumps({'@type': 'JobPosting', 'title': 'Software Engineer', 'description': 'x' * 90, 'datePosted': '2020-01-01' if n in old else lists.since(),
                                                                      'hiringOrganization': {'name': 'Tiny'}}) + '</script>'
        with mock.patch.object(lists, 'get', get):
            got = list(lists.handshake({n: ({'url': f'https://app.joinhandshake.com/public/jobs/{n}', 'title': 'Old', 'company': 'Tiny'}, True) for n in known}, size))
        self.parts = [[lists.number(j['url']) for j in jobs] for jobs, _ in got]
        return sorted(set(asked)), sorted(n for p in self.parts for n in p), got[-1][1]

    def test_handshake_opens_only_new_postings(self):
        self.assertEqual(self.handshake([100, 200, 300], [50, 200])[:2], ([300], [200, 300]))  # 50 is gone, 100 was turned away before

    def test_handshake_goes_back_one_week_and_no_further(self):
        numbers = list(range(1000, 2000))
        asked, got, _ = self.handshake(numbers, [], old=range(1000, 1700))
        self.assertEqual(got, list(range(1700, 2000)))
        self.assertLess(len([n for n in asked if n < 1700]), 12)
        self.assertEqual(self.handshake(numbers, [1200], old=range(1000, 1700))[1], [1200, *range(1700, 2000)])  # after a long gap too

    def test_handshake_hands_over_as_it_goes(self):
        self.handshake(list(range(100, 105)), [], size=2)
        self.assertEqual(self.parts, [[100, 101], [102, 103], [104]])

    def test_one_bad_page_does_not_stop_the_search_for_the_week(self):
        def page(n):
            if n == 5:
                raise lists.Failed('timed out')
            return {'datePosted': lists.since() if n >= 7 else '2020-01-01'}
        with mock.patch.object(lists, 'on_page', page):
            self.assertEqual(lists.week_start(list(range(10))), 7)

    def test_handshake_stops_when_nothing_loads(self):
        asked, got, note = self.handshake(list(range(100, 200)), [50], broken='down')
        self.assertEqual((got, 119 in asked, 120 in asked), ([100, 101, 102, 103, 104], True, False))
        self.assertIn('; stopped: timed out', note)

    def test_only_the_last_week_is_taken(self):
        jobs = [{'title': 'x', 'company': 'c', 'url': d or 'none', 'date': d} for d in (lists.since(), 'on or before ' + lists.since(), '2020-01-01', 'on or before 2020-01-01', '')]
        with mock.patch.object(lists, 'builtin', lambda known: (jobs, 'read 5')):
            _, got, note = lists.read('builtin:', {})
        self.assertEqual([j['date'] for j in got], [lists.since(), 'on or before ' + lists.since()])
        self.assertIn('3 left out as older than 7 days, 1 of them without a date', note)

    def test_handshake_keeps_what_it_read_before_a_block(self):
        asked, got, note = self.handshake(list(range(100, 110)), [50], broken=109)
        self.assertEqual((asked[-1], got), (109, list(range(100, 109))))
        self.assertIn('; blocked: ', note)

    def test_jobs_told_apart_only_after_the_question_mark(self):
        for a, b in (('https://workforcenow.adp.com/mascsr/default/mdf/recruitment/recruitment.html?cid=267cfc8f-e6d3-499b-8a38-c6abe8ee3d82&jobId=9206_1', 'https://workforcenow.adp.com/mascsr/default/mdf/recruitment/recruitment.html?cid=267cfc8f-e6d3-499b-8a38-c6abe8ee3d82&jobId=9207_1'),
                     ('https://recruiting2.ultipro.com/goo/JobBoard/75022464-9dbd-43d2-af44-2840603d5823/OpportunityDetail?opportunityId=88b9', 'https://recruiting2.ultipro.com/goo/JobBoard/75022464-9dbd-43d2-af44-2840603d5823/OpportunityDetail?opportunityId=0ed8'),
                     ('https://sjobs.brassring.com/TGnewUI/Search/home/HomeWithPreLoad?partnerid=25&siteid=5&PageType=JobDetails&jobid=305', 'https://sjobs.brassring.com/TGnewUI/Search/home/HomeWithPreLoad?partnerid=25&siteid=5&PageType=JobDetails&jobid=306'),
                     ('https://recruitingbypaycor.com/career/JobIntroduction.action?clientId=8a&id=8b', 'https://recruitingbypaycor.com/career/JobIntroduction.action?clientId=8a&id=8c')):
            self.assertNotEqual(sources.key(a), sources.key(b))
        self.assertEqual(sources.key('https://boards.greenhouse.io/embed/job_app?for=x&token=7918610'), sources.key('https://boards.greenhouse.io/x/jobs/7918610'))

    def test_built_in_end_date_is_not_a_deadline(self):
        page = '<script type="application/ld&#x2B;json">' + json.dumps({'@graph': [{'@type': 'JobPosting', 'title': 'x', 'description': 'y', 'validThrough': '2020-01-01'}]}) + '</script>'
        with mock.patch.object(lists, 'get', lambda *a: page):
            self.assertEqual(lists.posting('https://builtin.com/job/x/1')[0], 'y')
            self.assertEqual(lists.posting('https://app.joinhandshake.com/public/jobs/1')[0], 'closed')

    def test_link_loses_only_its_tracking(self):
        self.assertEqual(lists.clean_link('https://apply.workable.com/acme/j/EE42775BE3/apply?utm_source=x'), 'https://apply.workable.com/acme/j/EE42775BE3')
        self.assertEqual(lists.clean_link('https://www.amazon.jobs/jobs/1063/apply'), 'https://www.amazon.jobs/jobs/1063/apply')
        self.assertEqual(lists.clean_link('https://a.com/j?gh_jid=5&utm_source=Simplify&ref=x'), 'https://a.com/j?gh_jid=5')
        self.assertEqual(lists.clean_link('https://a.com/j?ref=x'), 'https://a.com/j')


if __name__ == '__main__':
    unittest.main()
