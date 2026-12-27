"""Facts and preferences in, a decision out. No network, no database, no agents."""
import json
import re

from . import paths, titles

# judging: 'rules' applies the fixed rules to the facts; 'fit' takes the agent's own judgment, except for three hard rules
DEFAULTS = {'max_required_years': 2, 'roles': ['software', 'adjacent'], 'class_year': 2027, 'judging': 'rules', 'since': '', 'undated_since': ''}
LISTED = ('yes', 'stretch')


def preferences(path=None):
    """The settings block of inventory/job-rules.md, the only place his rules live, and this program's own settings."""
    with open(path or paths.RULES) as f:
        block = re.search(r'```json\n(.*?)```', f.read(), re.S)
    return {**DEFAULTS, **json.loads(block[1]), **paths.settings()}


def quoted(facts, name):
    q = (facts.get('quotes') or {}).get(name)
    return f': "{q[:140]}"' if q else ''


def decide(job, facts, prefs, in_range=None):
    """(verdict, why, basis). Verdict is yes, stretch, no, unclear (read, but no sign of the level) or unread.
    in_range: whether he can work there, as an agent sorted the place; without it the script's patterns decide."""
    if job['title_ok'] == 0:
        return 'no', 'the title rules it out', 'title'
    if not (titles.in_range(job['loc']) if in_range is None else in_range):
        return 'no', 'outside the places he can work', 'place'
    if facts is None:
        # verdicts carried over from the old search stand until a reader saves the facts, except the keyword script's "no"
        if job['old_verdict'] == 'yes':
            return 'yes', job['old_why'] or 'counted by the old search', 'old search'
        if job['old_verdict'] == 'no':
            return 'no', job['old_why'] or 'ruled out by the old search', 'old search'
        return 'unread', 'an agent has to sort the title' if job['title_ok'] is None else 'no reader has seen it yet', 'none'
    if prefs['judging'] == 'fit' and 'fit' in facts:
        return by_judgment(facts)
    return by_rules(facts, prefs)


def barred(f):
    """What rules a job out whoever judges it: job-rules.md, section 4."""
    for name, what in (('citizenship', 'requires citizenship or U.S. person status'), ('clearance', 'requires a clearance')):
        if f[name] == 'required':
            return what + quoted(f, name)
    return ''


def by_judgment(f):
    why = 'PhD only' if f['phd_only'] else barred(f)
    return ('no', why, 'facts') if why else ({'good': 'yes'}.get(f['fit'], f['fit']), f['fit_why'], 'facts')


def by_rules(f, prefs):
    if f['internship'] or f['phd_only']:
        return 'no', 'an internship or co-op' if f['internship'] else 'PhD only', 'facts'
    if f['role'] not in prefs['roles']:
        return 'no', f'the work is {f["role"]}' + quoted(f, 'role'), 'facts'
    if barred(f):
        return 'no', barred(f), 'facts'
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
