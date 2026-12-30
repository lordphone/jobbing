import json, re, os, datetime as dt

S = os.path.dirname(os.path.abspath(__file__))  # this scripts/ folder
REPO = os.path.abspath(os.path.join(S, '..', '..', '..', '..'))
TIMELINE = os.path.join(REPO, 'timeline')
DATA = os.path.join(TIMELINE, 'data')  # intermediate files: trackers.json, boards.json, worklist.json, ...
CACHE = os.path.join(os.environ.get('TMPDIR', '/tmp'), 'newgrad-trackers')  # tracker repo clones (re-downloadable)
TODAY = dt.date.fromisoformat(os.environ['NEWGRAD_TODAY']) if os.environ.get('NEWGRAD_TODAY') else dt.date.today()
# Hiring cycle being tracked. For the 2028 cycle, move each date forward one year.
CYCLE_START = dt.date(2026, 7, 1)  # 2027 new-grad cycle
LAST_START, LAST_END = dt.date(2025, 7, 1), dt.date(2026, 1, 31)  # last cycle (2026 grads)
PREV_START, PREV_END = dt.date(2024, 7, 1), dt.date(2025, 1, 31)  # two cycles ago

STOP = {'inc', 'llc', 'ltd', 'corp', 'corporation', 'co', 'company', 'the', 'holdings', 'group',
        'plc', 'lp', 'llp', 'sa', 'ag', 'nv', 'us', 'usa', 'america', 'americas', 'north'}


def slug(name):
    """timeline/research/<slug>.json for a list name."""
    s = re.sub(r'\s*\(.*?\)', '', name.lower().replace('&', ' and '))
    return re.sub(r'-+', '-', re.sub(r'[^a-z0-9]+', '-', s)).strip('-')


def url_id(u):
    """The posting's own ID: the last ID in the URL path (earlier ones are often a site or board ID)."""
    ids = [m.group(0) for m in re.finditer(r'[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}|'
                                           r'(?<![\w-])(?:[A-Z]{1,3}-?)?\d{5,}(?:-\d+)?', re.sub(r'[?#].*', '', u or ''), re.I)]
    return {ids[-1]} if ids else set()


def norm_url(u):
    return re.sub(r'^https?://(www\.)?|[?#].*$|/+$', '', (u or '').strip().lower())


def same_posting(a, b):
    """Two links to one posting: the same URL up to case, query and trailing slash, or the same host and posting ID
    (BAE's /job/128864BR and /job/128864BR/2027-Entry-Level-Software-Engineer)."""
    if norm_url(a) == norm_url(b):
        return True
    host = lambda u: norm_url(u).split('/')[0]
    return host(a) == host(b) and bool(url_id(a) & url_id(b))


def norm(s):
    s = s.lower().replace('&', ' and ')
    s = re.sub(r'\.(com|ai|io|dev|co)\b', r' \1', s)
    s = re.sub(r'[^a-z0-9 ]+', ' ', s)
    toks = [t for t in s.split() if t not in STOP]
    return ' '.join(toks)


def load_companies():
    out, tier, tiername, industry = [], None, None, None
    for line in open(f'{REPO}/timeline/COMPANY_LIST.md'):
        m = re.match(r'## (\d+)\. (.*) \(\d+\)', line)
        if m:
            tier, tiername = int(m.group(1)), m.group(2)
            continue
        if line.startswith('### '):
            industry = line[4:].strip()
            continue
        if not line.startswith('- '):
            continue
        name = line[2:].strip()
        aliases = set()
        base = re.sub(r'\s*\(.*?\)', '', name).strip()
        for part in re.split(r'\s*/\s*', base):
            aliases.add(part)
        for inner in re.findall(r'\((.*?)\)', name):
            inner = re.sub(r'^(formerly|incl\.|a division of)\s*', '', inner, flags=re.I)
            if 'subsidiary' in inner or 'division' in inner:
                continue
            for part in re.split(r'\s*[/,]\s*', inner):
                aliases.add(part)
        aliases.add(base)
        keys = {norm(a) for a in aliases if norm(a)}
        out.append({'id': len(out), 'tier': tier, 'tier_name': tiername, 'industry': industry, 'name': name,
                    'aliases': sorted(aliases), 'keys': sorted(keys)})
    return out


NS = {}


def build_index(companies):
    idx = {}
    for c in companies:
        for k in c['keys']:
            idx.setdefault(k, c['id'])
    NS[id(idx)] = {k.replace(' ', ''): v for k, v in idx.items()}
    by_name = {c['name']: c['id'] for c in companies}
    OVR.clear()
    OVR.update({k: by_name[v] for k, v in OVR_NAMES.items() if v in by_name})
    return idx


# overrides.json: normalized tracker company name -> exact name in COMPANY_LIST.md (for names matching can't guess)
OVR_NAMES = json.load(open(os.path.join(S, 'overrides.json'))) if os.path.exists(os.path.join(S, 'overrides.json')) else {}
OVR = {}


def match(idx, name):
    k = norm(name)
    if k in OVR:
        return OVR[k]
    if k.replace(' ', '') in NS.get(id(idx), {}):
        return NS[id(idx)][k.replace(' ', '')]
    if k in idx:
        return idx[k]
    # try dropping trailing generic words
    for suf in (' technologies', ' technology', ' labs', ' ai', ' systems', ' software', ' financial',
                ' bank', ' inc', ' international', ' global', ' services', ' solutions'):
        if k.endswith(suf) and k[: -len(suf)] in idx:
            return idx[k[: -len(suf)]]
    return None


ROLE = re.compile(r'software|embedded|robotic|\bqa\b|quality assurance|\btest(?:ing)?\b|\bsdet\b|(?:sales|solutions?|support|customer|implementation|applications?) (?:\w+ )?engineer|\bswe\b|\bsde\b|back.?end|full.?stack|front.?end|machine learning|\bml\b|\bai\b|'
                  r'developer|platform|infrastructure|forward.?deployed|applied|cloud|devops|site reliab|'
                  r'\bsre\b|mobile|ios|android|web|data engineer|systems engineer|programmer|quant(itative)? dev|'
                  r'research engineer|member of technical|\ba?mts\b', re.I)
ENG = re.compile(r'engineer|\bsdet\b|developer|\bsde\b|\bswe\b|programmer|technical staff|\ba?mts\b|technologist', re.I)
SENIOR = re.compile(r'\b(senior|sr\.?|[slp]mts|(?<!technical )staff|principal|lead|manager|director|head of|intern|internship|co-?op|'
                    r'iii|iv|3)\b', re.I)
def norm_title(t):
    """A title for comparing: two postings with the same one are the same job."""
    return re.sub(r'[^a-z0-9]+', ' ', (t or '').lower()).strip()


def short_day(v):
    """'≤ Dec 3' for 'on or before 2026-12-03'."""
    if not v:
        return '—'
    d = dt.date.fromisoformat(v[-10:])
    return ('≤ ' if v.startswith('on or') else '') + f'{d:%b} {d.day}'


# the words agents write when the shared browser pane had no free tab (the workflow prompt asks for the first form)
NO_PANE = re.compile(r'tab cap|no free tab|(browser pane|browser|pane) (was |is |were )?(unavailable|not available)', re.I)
EXCL_ROLE = re.compile(r'hardware|electrical|mechanical|analog|asic|fpga|rtl|verification|manufactur|'
                       r'civil|chemical|process engineer|field service|'
                       r'test technician|physical design|circuit|firmware|rf ', re.I)
NEWGRAD = re.compile(r'new grad|new college|university|graduate|early career|entry|campus|2026|2027|'
                     r'associate|junior|\bi\b|\b1\b|rotational|residency|fellow|emerging talent|class of|'
                     r'college grad|\bamts\b', re.I)
CLEAR = re.compile(r'clearance|cleared|\bts/sci\b|top secret|\bsecret\b|polygraph|\bsci\b|u\.?s\.? citizen', re.I)

def is_us(locs):
    if not locs:
        return True
    for l in locs:
        if re.search(r'\b(USA|US|United States|U\.S\.)\b', l) or re.search(r'remote', l, re.I) and not re.search(
                r'canada|uk|india|europe|mexico', l, re.I):
            return True
        m = re.search(r',\s*([A-Z]{2})\b', l)
        if m and m.group(1) in CODES:
            return True
        if re.search(r'alabama|alaska|arizona|arkansas|california|colorado|connecticut|delaware|florida|georgia|hawaii|idaho|illinois|indiana|iowa|kansas|kentucky|louisiana|maine|maryland|massachusetts|michigan|minnesota|mississippi|missouri|montana|nebraska|nevada|new hampshire|new jersey|new mexico|north carolina|north dakota|ohio|oklahoma|oregon|pennsylvania|rhode island|south carolina|south dakota|tennessee|texas|utah|vermont|virginia|washington|wisconsin|wyoming', l, re.I):
            return True
        if re.search(r'new york|san francisco|seattle|boston|chicago|austin|nyc|bay area|los angeles|toronto|vancouver', l, re.I):
            return True
    return False


# The rules he sets live in inventory/job-rules.md; its json block holds the ones scripts read.
def read_rules(path=os.path.join(REPO, 'inventory', 'job-rules.md')):
    with open(path) as f:
        return json.loads(re.search(r'```json\n(.*?)```', f.read(), re.S)[1])


RULES = read_rules()

# Metro areas, not just the city: the New York area takes in New Jersey, Long Island, Westchester and Fairfield County
# CT; Seattle the Puget Sound (Bellevue, Redmond, Bothell...); LA the whole region (Orange County, Ventura County, the
# Inland Empire); Austin its suburbs (Round Rock, Cedar Park...). Vancouver is BC, not Vancouver, WA; Quebec is the
# whole province. Any remote role counts, US or Canada or anywhere. Names other states share need the state code.
AREAS = {
    'New York': (r'new york|\bnyc\b|brooklyn|manhattan|queens|bronx|staten island|long island|westchester|white plains|'
           r'new jersey|\bnj\b|stamford|greenwich|norwalk|rowayton|westport|darien|danbury|bridgeport|'
           r'(melville|hauppauge|garden city|purchase|armonk|yonkers|tarrytown),? ny\b'),
    'Bay Area': (r'san francisco|\bsf\b|bay area|silicon valley|san mateo|mountain view|sunnyvale|cupertino|san jose|'
                 r'palo alto|menlo park|redwood city|redwood shores|santa clara|oakland|fremont|milpitas|foster city|'
                 r'berkeley|emeryville|burlingame|san carlos|los gatos|pleasanton|san bruno|san ramon|walnut creek|'
                 r'livermore|hayward|(belmont|campbell|newark|dublin|union city|alameda|richmond|concord),? ca\b'),
    'Seattle': (r'seattle|bellevue|redmond|kirkland|bothell|issaquah|renton|tukwila|lynnwood|sammamish|woodinville|'
                r'mercer island|tacoma|bremerton|puyallup|federal way|(everett|kent|auburn|kenmore|shoreline),? wa\b'),
    'LA': (r'los angeles|(?<!, )\bla\b|santa monica|culver city|playa vista|el segundo|burbank|pasadena|glendale|hawthorne|'
           r'torrance|long beach|venice|marina del rey|west hollywood|beverly hills|manhattan beach|redondo beach|'
           r'inglewood|calabasas|woodland hills|van nuys|northridge|santa clarita|valencia|thousand oaks|'
           r'westlake village|simi valley|camarillo|oxnard|ventura|irvine|costa mesa|santa ana|anaheim|newport beach|'
           r'huntington beach|aliso viejo|mission viejo|lake forest|tustin|fullerton|riverside|san bernardino|'
           r'rancho cucamonga|redlands|(carson|downey|cerritos|orange|brea|ontario|lakewood|san pedro|el monte|torrance),? ca\b'),
    'Austin': (r'austin|round rock|cedar park|pflugerville|san marcos|bee cave|lakeway|'
               r'(georgetown|leander|kyle|buda|hutto|manor|dripping springs),? tx\b'),
    'Boston': (r'boston|somerville|waltham|woburn|needham|framingham|natick|westford|chelmsford|billerica|'
               r'(cambridge|burlington|lexington|bedford|quincy|andover|marlborough|newton|watertown|medford|lowell),? ma\b'),
    'Chicago': (r'chicago|evanston|naperville|oak brook|schaumburg|northbrook|rosemont|itasca|downers grove|skokie|'
                r'(aurora|deerfield|lake forest|lincolnshire|lisle|lombard),? il\b'),
    'Toronto': r'toronto|mississauga|markham|vaughan|richmond hill|oakville|brampton',
    'Vancouver': r'vancouver(?!,? wa)|burnaby|(richmond|surrey),? (?:bc|british columbia)',
    'Quebec': r'qu[eé]bec|\bqc\b|montr[eé]al|\blaval\b',
    'Remote': r'remote|virtual|work from home|anywhere',
}
# A city name is only that area's city in the right state: "Brooklyn Park, MN" (Target) is not New York and
# "Lafayette, LA" is Louisiana, not Los Angeles. Each '; '-separated place is judged on its own, and one that names
# a US state outside the area's is not a match. A place with no state ("San Francisco", "Toronto") still matches.
IN = {'New York': {'NY', 'NJ', 'CT'}, 'Bay Area': {'CA'}, 'Seattle': {'WA'}, 'LA': {'CA'}, 'Austin': {'TX'},
      'Boston': {'MA'}, 'Chicago': {'IL'}, 'Toronto': set(), 'Vancouver': set(), 'Quebec': set(),
      'Remote': None}
STATE_CODE = {'alabama': 'AL', 'alaska': 'AK', 'arizona': 'AZ', 'arkansas': 'AR', 'california': 'CA', 'colorado': 'CO',
          'connecticut': 'CT', 'delaware': 'DE', 'florida': 'FL', 'georgia': 'GA', 'hawaii': 'HI', 'idaho': 'ID',
          'illinois': 'IL', 'indiana': 'IN', 'iowa': 'IA', 'kansas': 'KS', 'kentucky': 'KY', 'louisiana': 'LA',
          'maine': 'ME', 'maryland': 'MD', 'massachusetts': 'MA', 'michigan': 'MI', 'minnesota': 'MN',
          'mississippi': 'MS', 'missouri': 'MO', 'montana': 'MT', 'nebraska': 'NE', 'nevada': 'NV',
          'new hampshire': 'NH', 'new jersey': 'NJ', 'new mexico': 'NM', 'new york': 'NY', 'north carolina': 'NC',
          'north dakota': 'ND', 'ohio': 'OH', 'oklahoma': 'OK', 'oregon': 'OR', 'pennsylvania': 'PA',
          'rhode island': 'RI', 'south carolina': 'SC', 'south dakota': 'SD', 'tennessee': 'TN', 'texas': 'TX',
          'utah': 'UT', 'vermont': 'VT', 'virginia': 'VA', 'washington': 'WA', 'west virginia': 'WV',
          'wisconsin': 'WI', 'wyoming': 'WY', 'district of columbia': 'DC'}
CODES = set(STATE_CODE.values())
STATE_NAME = re.compile(r'\b(' + '|'.join(sorted(STATE_CODE, key=len, reverse=True)) + r')\b', re.I)


# "Toronto, ON, CA" ends in Canada's country code, not California's
CANADIAN = re.compile(r'canada|, ?can\b|\b(?:on|bc|qc|ab|mb|sk|ns|nb),? ?ca\b|toronto|vancouver(?!,? wa)|montr[eé]al|qu[eé]bec|mississauga|markham|burnaby', re.I)
FOREIGN_REMOTE = re.compile(r'\bapac\b|europe|\bemea\b|\bindia\b|\blatam\b|\buk\b|(?<!new )mexico|brazil', re.I)
HOME = re.compile(r'\bu\.?s\.?a?\b|united states|canada', re.I)


def states(part):
    """US states a place names: codes after a comma or at the start ("Irving, TX", "US, CA, Santa Clara"), and full
    names after a comma ("Austin, Texas"), so the city of New York or Washington isn't read as its state."""
    found = {c for c in re.findall(r'(?:^|,)\s*([A-Z]{2})\b', part) if c in CODES}
    if CANADIAN.search(part):
        found.discard('CA')
    return found | {STATE_CODE[m.lower()] for m in re.findall(r',\s*' + STATE_NAME.pattern, part, re.I)}


def areas_of(location):
    """The shown areas (show_areas in inventory/job-rules.md) a posting's location falls in, e.g. ['Bay Area', 'Remote']."""
    out = []
    for part in re.split(r'\s*;\s*|\s/\s|\bor\b', location or ''):
        st = states(part)
        for area in RULES['show_areas']:
            if re.search(AREAS[area], part, re.I) and (IN[area] is None or not st or st & IN[area]) \
                    and not (area == 'Remote' and FOREIGN_REMOTE.search(part) and not HOME.search(part)):
                out.append(area)
    return list(dict.fromkeys(out))


def is_role(title):
    return bool(ROLE.search(title) and ENG.search(title) and not SENIOR.search(title)
                and not EXCL_ROLE.search(title))


def d(ts):
    return dt.date.fromtimestamp(ts)


# Per link: the first day a run saw it ("discovered") and every opened value a run recorded for it ("opened").
# merge.py writes it; validate.py reads it.
SEEN_PATH = os.path.join(DATA, 'first_seen.json')
# An earlier date counts only from this long before discovery: older ones are a reused link's last-cycle date
# that a later run corrected (Palantir's 2025-06-13), not this posting's.
REPOST_WINDOW = dt.timedelta(days=60)


def opened_value(s):
    """'YYYY-MM-DD', 'on or before YYYY-MM-DD', or '' for anything else."""
    m = re.search(r'\d{4}-\d{2}-\d{2}', str(s or ''))
    return (('on or before ' if 'before' in str(s) else '') + m.group(0)) if m else ''


def earliest_opened(current, history, discovered):
    """The posting's opened date: the earliest of this run's value and the earlier runs' values in the window.
    A later run's agent may write a later date for the same link (a Workday repost, or 'on or before' its own run
    day); the earlier one stands. On the same day an exact date beats an 'on or before' bound."""
    floor = (dt.date.fromisoformat(discovered) - REPOST_WINDOW).isoformat() if discovered else ''
    cands = [v for v in history if v[-10:] >= floor] + ([current] if current else [])
    return min(cands, key=lambda v: (v[-10:], v.startswith('on or')), default='')
