"""The database: schema, runs and the append-only history. Only the main thread writes."""
import contextlib
import datetime as dt
import fcntl
import glob
import json
import os
import sqlite3
import time
import traceback
import zlib

from . import paths

MIGRATIONS = ["""
CREATE TABLE runs (
  id INTEGER PRIMARY KEY, command TEXT NOT NULL, args TEXT NOT NULL DEFAULT '{}', pid INTEGER NOT NULL,
  started TEXT NOT NULL, ended TEXT, outcome TEXT NOT NULL DEFAULT 'running'
    CHECK (outcome IN ('running', 'ok', 'failed', 'stopped', 'crashed')),
  error TEXT, stats TEXT NOT NULL DEFAULT '{}');
CREATE TABLE events (
  id INTEGER PRIMARY KEY, ts TEXT NOT NULL, run_id INTEGER REFERENCES runs(id), kind TEXT NOT NULL,
  subject TEXT NOT NULL, data TEXT NOT NULL DEFAULT '{}');
CREATE INDEX events_subject ON events(subject, id);
CREATE INDEX events_run ON events(run_id, kind);
CREATE TRIGGER events_no_update BEFORE UPDATE ON events BEGIN SELECT RAISE(ABORT, 'events are append-only'); END;
CREATE TRIGGER events_no_delete BEFORE DELETE ON events BEGIN SELECT RAISE(ABORT, 'events are append-only'); END;
CREATE TABLE boards (
  spec TEXT PRIMARY KEY, company TEXT NOT NULL, tier INTEGER NOT NULL, active INTEGER NOT NULL DEFAULT 1,
  last_try TEXT, last_outcome TEXT, last_note TEXT, last_ok TEXT, last_full TEXT, good_count INTEGER,
  suspect_count INTEGER, suspect_at TEXT, miss_at TEXT, fails INTEGER NOT NULL DEFAULT 0, next_try TEXT, secs REAL);
CREATE TABLE descriptions (hash TEXT PRIMARY KEY, body BLOB NOT NULL, added TEXT NOT NULL);
CREATE TABLE jobs (
  key TEXT PRIMARY KEY, company TEXT NOT NULL, tier INTEGER NOT NULL, spec TEXT NOT NULL, title TEXT NOT NULL,
  loc TEXT NOT NULL DEFAULT '', url TEXT NOT NULL, label TEXT NOT NULL DEFAULT '', posted TEXT NOT NULL DEFAULT '',
  first_seen TEXT NOT NULL, last_seen TEXT NOT NULL, misses INTEGER NOT NULL DEFAULT 0, closed TEXT, closed_why TEXT,
  ends TEXT NOT NULL DEFAULT '', no_sponsor INTEGER NOT NULL DEFAULT 0,
  title_ok INTEGER, desc_hash TEXT REFERENCES descriptions(hash), sig TEXT, desc_at TEXT, desc_fails INTEGER NOT NULL DEFAULT 0,
  desc_next TEXT, old_verdict TEXT, old_why TEXT, old_by TEXT);
CREATE INDEX jobs_spec ON jobs(spec);
CREATE TABLE facts (
  id INTEGER PRIMARY KEY, job_key TEXT NOT NULL REFERENCES jobs(key), sig TEXT NOT NULL, desc_hash TEXT NOT NULL, reader TEXT NOT NULL,
  prompt INTEGER NOT NULL, role TEXT NOT NULL DEFAULT 'main' CHECK (role IN ('main', 'second')), at TEXT NOT NULL,
  data TEXT NOT NULL);
CREATE INDEX facts_job ON facts(job_key, id);
CREATE TABLE titles (title TEXT PRIMARY KEY, ok INTEGER NOT NULL, why TEXT NOT NULL, reader TEXT NOT NULL, at TEXT NOT NULL);
CREATE TABLE dropped_samples (
  id INTEGER PRIMARY KEY, run_id INTEGER NOT NULL, title TEXT NOT NULL, company TEXT NOT NULL, url TEXT NOT NULL,
  why TEXT NOT NULL, wrong INTEGER);
CREATE TABLE labels (
  id INTEGER PRIMARY KEY, job_key TEXT NOT NULL, good INTEGER NOT NULL, why TEXT NOT NULL DEFAULT '',
  source TEXT NOT NULL CHECK (source IN ('him', 'applied')), at TEXT NOT NULL);
CREATE INDEX labels_job ON labels(job_key, id);
CREATE TABLE decisions (job_key TEXT PRIMARY KEY REFERENCES jobs(key), verdict TEXT NOT NULL, why TEXT NOT NULL,
  basis TEXT NOT NULL, at TEXT NOT NULL);
CREATE TABLE batches (
  id INTEGER PRIMARY KEY, run_id INTEGER NOT NULL, kind TEXT NOT NULL CHECK (kind IN ('titles', 'jobs', 'second')),
  items TEXT NOT NULL, made TEXT NOT NULL, done TEXT, accepted INTEGER, refused INTEGER, missing INTEGER);
CREATE TABLE published (id INTEGER PRIMARY KEY, run_id INTEGER NOT NULL, at TEXT NOT NULL, keys TEXT NOT NULL);
""", """
-- the place as the board's own list last gave it; the posting's page often says more ("or remote")
ALTER TABLE jobs ADD COLUMN list_loc TEXT;
""", """
-- every posting the title and place rules turned away, so what they lose can be measured. body: the text, when the board sent it
CREATE TABLE dropped (
  key TEXT PRIMARY KEY, company TEXT NOT NULL, tier INTEGER NOT NULL, spec TEXT NOT NULL, title TEXT NOT NULL, loc TEXT NOT NULL,
  url TEXT NOT NULL, label TEXT NOT NULL, posted TEXT NOT NULL, why TEXT NOT NULL, first_seen TEXT NOT NULL, last_seen TEXT NOT NULL, body BLOB);
CREATE INDEX dropped_posted ON dropped(posted);
""", """
-- why a dropped posting has no text: 'closed', or the error of the last try
ALTER TABLE dropped ADD COLUMN note TEXT;
""", """
-- where each distinct location text is, as an agent sorted it
CREATE TABLE places (loc TEXT PRIMARY KEY, place TEXT NOT NULL CHECK (place IN ('in', 'out', 'unknown')), areas TEXT NOT NULL,
  reader TEXT NOT NULL, at TEXT NOT NULL);
CREATE TABLE batches_new (
  id INTEGER PRIMARY KEY, run_id INTEGER NOT NULL, kind TEXT NOT NULL CHECK (kind IN ('titles', 'jobs', 'second', 'places')),
  items TEXT NOT NULL, made TEXT NOT NULL, done TEXT, accepted INTEGER, refused INTEGER, missing INTEGER);
INSERT INTO batches_new SELECT id, run_id, kind, items, made, done, accepted, refused, missing FROM batches;
DROP TABLE batches;
ALTER TABLE batches_new RENAME TO batches;
-- what the fixed rules say about the same facts, kept beside the agent's own judgment so the two can be compared or switched
ALTER TABLE decisions ADD COLUMN rules_verdict TEXT;
ALTER TABLE decisions ADD COLUMN rules_why TEXT;
""", """
-- {source: signature}: the same posting reads differently in the board's list and on its page, so each is compared only with itself
ALTER TABLE jobs ADD COLUMN desc_sigs TEXT NOT NULL DEFAULT '{}';
""", """
-- an agent's answer to whether a job is one he applied to under another link. same: 1, 0, or NULL when it couldn't tell
CREATE TABLE compared (job_key TEXT NOT NULL, application TEXT NOT NULL, same INTEGER, why TEXT NOT NULL, at TEXT NOT NULL, PRIMARY KEY (job_key, application));
""", """
-- postings whose answer was refused: not handed out again while the description is the one the agent read
CREATE TABLE held (job_key TEXT PRIMARY KEY REFERENCES jobs(key), desc_hash TEXT NOT NULL, why TEXT NOT NULL, at TEXT NOT NULL);
INSERT INTO held SELECT j.key, j.desc_hash, json_extract(e.data, '$.why'), e.ts
  FROM jobs j JOIN descriptions d ON d.hash = j.desc_hash
  JOIN events e ON e.id = (SELECT MAX(id) FROM events WHERE subject = j.key AND kind = 'answer.refused')
  WHERE j.closed IS NULL AND e.ts >= d.added AND json_extract(e.data, '$.why') NOT LIKE 'the posting changed%';
"""]


class Busy(Exception):
    """Another run holds the lock."""


def now():
    return dt.datetime.now().replace(microsecond=0).isoformat(sep=' ')


def later(hours, base=None):
    t = dt.datetime.fromisoformat(base) if base else dt.datetime.now()
    return (t + dt.timedelta(hours=hours)).replace(microsecond=0).isoformat(sep=' ')


def pack(text):
    return zlib.compress(text.encode())


def unpack(blob):
    return zlib.decompress(blob).decode()


NETWORK = ('collect', 'describe', 'describe-dropped')  # these visit job boards, so only one of them runs at a time
ALONE = ('handshake',)  # takes hours the first time and visits only its own site, so it runs beside everything else
WAIT = 900  # seconds a short command waits for the one before it


def lane(command):
    """Commands with the same lock never overlap."""
    return f'.{command}.lock' if command in ALONE else '.lock' if command in NETWORK else '.save.lock'


class Store:
    def __init__(self, path=None):
        self.path = path or paths.DB
        os.makedirs(os.path.dirname(self.path), exist_ok=True)
        self.db = sqlite3.connect(self.path, isolation_level=None, timeout=600)  # another command may be saving at the same time
        self.db.row_factory = sqlite3.Row
        self.db.execute('PRAGMA journal_mode = WAL')
        self.db.execute('PRAGMA foreign_keys = ON')
        self.run_id = None
        self.stats = {}
        self.places = None  # places.py fills it
        self.titles = {}  # collect.job_list fills it
        self._migrate()

    def _migrate(self):
        at = self.one('PRAGMA user_version')[0]
        for n, sql in enumerate(MIGRATIONS[at:], at + 1):
            self.db.executescript(f'BEGIN IMMEDIATE; {sql} PRAGMA user_version = {n}; COMMIT;')

    def close(self):
        self.db.close()

    # ---- queries ----
    def all(self, sql, *args):
        return self.db.execute(sql, args).fetchall()

    def one(self, sql, *args):
        return self.db.execute(sql, args).fetchone()

    def do(self, sql, *args):
        return self.db.execute(sql, args)

    @contextlib.contextmanager
    def tx(self):
        """All or nothing, so a crash can't leave half a board saved."""
        self.db.execute('BEGIN IMMEDIATE')
        try:
            yield
        except BaseException:
            self.db.execute('ROLLBACK')
            raise
        self.db.execute('COMMIT')

    # ---- history ----
    def event(self, kind, subject, **data):
        self.do('INSERT INTO events (ts, run_id, kind, subject, data) VALUES (?, ?, ?, ?, ?)',
                now(), self.run_id, kind, subject, json.dumps(data, ensure_ascii=False))

    def count(self, name, by=1):
        self.stats[name] = self.stats.get(name, 0) + by

    # ---- runs ----
    @contextlib.contextmanager
    def run(self, command, **args):
        """One recorded run. Two that visit job boards never overlap, except Handshake's, which has a lane of its own. The short ones
        that hand out and save work can run beside them, one after another: each waits for the last."""
        with open(self.path + lane(command), 'w') as lock:
            give_up = time.monotonic() + (WAIT if lane(command) == '.save.lock' else 0)
            while True:
                try:
                    fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
                    break
                except BlockingIOError:
                    if time.monotonic() >= give_up:
                        raise Busy('another run is in progress') from None
                    time.sleep(0.2)
            # holding the lock proves that any run of the same sort still marked running is dead
            for r in self.all("SELECT id, command FROM runs WHERE outcome = 'running'"):
                if lane(r['command']) != lane(command):
                    continue
                self.do("UPDATE runs SET outcome = 'crashed', ended = ? WHERE id = ?", now(), r['id'])
            self.backup()
            self.stats = {}
            self.run_id = self.do('INSERT INTO runs (command, args, pid, started) VALUES (?, ?, ?, ?)',
                                  command, json.dumps(args), os.getpid(), now()).lastrowid
            outcome, error = 'ok', None
            try:
                yield self
            except KeyboardInterrupt:
                outcome = 'stopped'
                raise
            except BaseException:
                outcome, error = 'failed', traceback.format_exc()[-4000:]
                raise
            finally:
                self.do('UPDATE runs SET ended = ?, outcome = ?, error = ?, stats = ? WHERE id = ?',
                        now(), outcome, error, json.dumps(self.stats), self.run_id)
                self.run_id = None

    def busy(self, command):
        """Is this command running now, here or in another process?"""
        with open(self.path + lane(command), 'a') as lock:
            try:
                fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
            except BlockingIOError:
                return True
        return False

    def backup(self, keep=7):
        """One copy a day, taken before that day's first run."""
        folder = os.path.join(os.path.dirname(self.path), 'backups')
        target = os.path.join(folder, f'jobs-{dt.date.today()}.db')
        if os.path.exists(target) or not self.one('SELECT 1 FROM runs LIMIT 1'):
            return
        os.makedirs(folder, exist_ok=True)
        half = f'{target}.{os.getpid()}.tmp'  # two commands may start at the same moment
        copy = sqlite3.connect(half)
        try:
            self.db.backup(copy)
        finally:
            copy.close()
        os.replace(half, target)
        for old in sorted(glob.glob(os.path.join(folder, 'jobs-*.db')))[:-keep]:
            os.remove(old)
