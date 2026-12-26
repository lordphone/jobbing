"""Where things live. Set JOBSEARCH_VAR to use another data folder (tests do)."""
import os
import sys

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VAR = os.environ.get('JOBSEARCH_VAR') or os.path.join(REPO, 'jobsearch', 'var')
DB = os.path.join(VAR, 'jobs.db')
# a test folder gets its own list, so a trial can't overwrite the real one
LIST = os.path.join(VAR if os.environ.get('JOBSEARCH_VAR') else os.path.join(REPO, 'jobsearch'), 'LIST.md')
RULES = os.path.join(REPO, 'inventory', 'job-rules.md')
TRACKER = os.path.join(REPO, 'applications', 'TRACKER.md')
TIMELINE = os.path.join(REPO, 'timeline')
OLD_SCRIPTS = os.path.join(REPO, '.agents', 'skills', 'new-grad-timeline', 'scripts')

if OLD_SCRIPTS not in sys.path:  # the board readers and area patterns are shared with the old search until the switch
    sys.path.append(OLD_SCRIPTS)
