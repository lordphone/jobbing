"""Where a job is. An agent sorts each distinct location text once; the script's patterns only stand in until it has."""
import json
import re

from . import common, titles

AREAS = tuple(common.AREAS)
WHERE = ('in', 'out', 'unknown')
MORE = re.compile(r'\+ ?\d+$')  # "Chicago, IL + 21"


def clean(loc):
    return re.sub(r'\s+', ' ', loc or '').strip()


def known(store, loc):
    """(where, areas) as an agent sorted it, or None. A job with no location at all needs no agent to be unknown."""
    if not clean(loc):
        return 'unknown', ()
    if store.places is None:
        store.places = {r['loc']: (r['place'], tuple(json.loads(r['areas']))) for r in store.all('SELECT * FROM places')}
    got = store.places.get(clean(loc))
    if got and MORE.search(clean(loc)) and not set(got[1]) & set(common.RULES['show_areas']):
        return 'unknown', got[1]  # one of the places not shown may be in his areas: the posting's page names them
    return got


def areas(store, loc):
    """The areas he is shown that this location falls in."""
    got = known(store, loc)
    if got is None:
        return tuple(common.areas_of(loc))
    return tuple(a for a in got[1] if a in common.RULES['show_areas'])


def in_range(store, loc):
    """False when the job is somewhere he can't work. Unknown is not a no."""
    got = known(store, loc)
    return titles.in_range(loc) if got is None else got[0] != 'out'


def unknown(store, loc):
    got = known(store, loc)
    return got is not None and got[0] == 'unknown'


def worth_reading(store, loc):
    return in_range(store, loc) and bool(areas(store, loc) or unknown(store, loc))


def problem(a):
    if a.get('where') not in WHERE:
        return f'where is {a.get("where")!r}'
    if not isinstance(a.get('areas'), list) or not set(a['areas']) <= set(AREAS):
        return f'areas is {a.get("areas")!r}'
    if a['areas'] and a['where'] != 'in':
        return 'areas are named but where is not "in"'
    return ''


def save(store, loc, a, reader, at):
    store.do('INSERT OR REPLACE INTO places (loc, place, areas, reader, at) VALUES (?, ?, ?, ?, ?)', loc, a['where'], json.dumps(a['areas']), reader, at)
    known(store, loc)
    store.places[loc] = a['where'], tuple(a['areas'])
