"""Where things live. Set JOBSEARCH_VAR to use another data folder (tests do)."""
import functools
import json
import os
import sys

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VAR = os.environ.get('JOBSEARCH_VAR') or os.path.join(REPO, 'jobsearch', 'var')
DB = os.path.join(VAR, 'jobs.db')
# a test folder gets its own list, so a trial can't overwrite the real one
LIST = os.path.join(VAR if os.environ.get('JOBSEARCH_VAR') else os.path.join(REPO, 'jobsearch'), 'LIST.md')
RULES = os.path.join(REPO, 'inventory', 'job-rules.md')
SETTINGS = os.path.join(REPO, 'jobsearch', 'settings.json')
TRACKER = os.path.join(REPO, 'applications', 'TRACKER.md')
TIMELINE = os.path.join(REPO, 'timeline')
OLD_SCRIPTS = os.path.join(REPO, '.agents', 'skills', 'new-grad-timeline', 'scripts')


@functools.lru_cache(1)
def settings():
    """How this program works: which judging it uses and from which day it reads postings. His rules are in RULES, not here."""
    with open(SETTINGS) as f:
        return json.load(f)


if OLD_SCRIPTS not in sys.path:  # the board readers and area patterns are shared with the old search until the switch
    sys.path.append(OLD_SCRIPTS)
