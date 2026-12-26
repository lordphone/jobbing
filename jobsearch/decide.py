"""Facts and preferences in, a decision out. No network, no database, no agents."""
import json
import re

from . import paths, titles

DEFAULTS = {'max_required_years': 2, 'roles': ['software', 'adjacent'], 'class_year': 2027}


def preferences(path=None):
    """The settings block of inventory/job-rules.md, the only place his rules live."""
    with open(path or paths.RULES) as f:
        block = re.search(r'```json\n(.*?)```', f.read(), re.S)
    return {**DEFAULTS, **json.loads(block[1])}


def quoted(facts, name):
    q = (facts.get('quotes') or {}).get(name)
    return f': "{q[:140]}"' if q else ''


def decide(job, facts, prefs):
    """(verdict, why, basis). Verdict is yes, no, unclear (read, but no sign of the level) or unread."""
    if job['title_ok'] == 0:
        return 'no', 'the title rules it out', 'title'
    if not titles.in_range(job['loc']):
        return 'no', 'outside the places he can work', 'place'
    if facts is None:
        # verdicts carried over from the old search stand until a reader saves the facts, except the keyword script's "no"
        if job['old_verdict'] == 'yes':
            return 'yes', job['old_why'] or 'counted by the old search', 'old search'
        if job['old_verdict'] == 'no':
            return 'no', job['old_why'] or 'ruled out by the old search', 'old search'
        return 'unread', 'an agent has to sort the title' if job['title_ok'] is None else 'no reader has seen it yet', 'none'
    f = facts
    if f['internship'] or f['phd_only']:
        return 'no', 'an internship or co-op' if f['internship'] else 'PhD only', 'facts'
    if f['role'] not in prefs['roles']:
        return 'no', f'the work is {f["role"]}' + quoted(f, 'role'), 'facts'
    for name, what in (('citizenship', 'requires citizenship or U.S. person status'), ('clearance', 'requires a clearance')):
        if f[name] == 'required':
            return 'no', what + quoted(f, name), 'facts'
    years = f['class_years']
    if years and not min(years) <= prefs['class_year'] <= max(years):
        return 'no', 'for the class of ' + ', '.join(map(str, sorted(years))), 'facts'
    if f['level'] == 'senior':  # rules a job out before anything can count it: job-rules.md, section 2
        return 'no', 'a senior role' + quoted(f, 'level'), 'facts'
    if f['new_grad']:
        return 'yes', 'welcomes new grads' + quoted(f, 'new_grad'), 'facts'
    if f['min_years'] is not None and f['min_years'] > prefs['max_required_years']:
        return 'no', f'asks {f["min_years"]}+ years' + quoted(f, 'min_years'), 'facts'
    if f['min_years'] is not None:
        return 'yes', f'asks {f["min_years"]} years at least' + quoted(f, 'min_years'), 'facts'
    if f['level'] == 'junior':
        return 'yes', 'open to juniors' + quoted(f, 'level'), 'facts'
    return 'unclear', 'no years and no sign of the level', 'facts'
