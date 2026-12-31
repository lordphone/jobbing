"""Where things live. Set JOBSEARCH_VAR to use another data folder (tests do)."""
import functools
import json
import os

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VAR = os.environ.get('JOBSEARCH_VAR') or os.path.join(REPO, 'jobsearch', 'var')
DB = os.path.join(VAR, 'jobs.db')
# a test folder gets its own list, so a trial can't overwrite the real one
LIST = os.path.join(VAR if os.environ.get('JOBSEARCH_VAR') else os.path.join(REPO, 'jobsearch'), 'LIST.md')
RULES = os.path.join(REPO, 'inventory', 'job-rules.md')
SETTINGS = os.path.join(REPO, 'jobsearch', 'settings.json')
TRACKER = os.path.join(REPO, 'applications', 'TRACKER.md')
COMPANIES = os.path.join(REPO, 'jobsearch', 'companies')  # this search's own company list and board addresses


def load(name, default):
    """What `save` last wrote to this file in the data folder."""
    try:
        with open(os.path.join(VAR, name)) as f:
            return json.load(f)
    except FileNotFoundError:
        return default


def save(name, data):
    path = os.path.join(VAR, name)
    with open(path + '.tmp', 'w') as f:
        json.dump(data, f, indent=1)
    os.replace(path + '.tmp', path)


@functools.lru_cache(1)
def settings():
    """How this program works: which judging it uses and from which day it reads postings. His rules are in RULES, not here."""
    with open(SETTINGS) as f:
        return json.load(f)
