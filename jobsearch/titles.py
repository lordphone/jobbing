"""The first cut, by title and place only. Three answers, because a keyword can't settle a title it doesn't know:

  drop    looks like no match: a nurse, a director. Under the `fit` judging this only decides where the posting waits: an agent
          sorts these titles too, and no title is turned down by keywords
  pass    names a software job
  unsure  anything else, such as "Member of Data Staff": an agent sorts it (once per distinct title)
"""
import functools
import re

from . import paths  # also puts the shared scripts on the path
import sweep as old

PLAIN_SENIOR = re.compile(r'\b(?:senior|sr|principal|director|manager|mgr|vp|vice president|head of|chief|supervisor|president|distinguished)\b', re.I)
JUNIOR = re.compile(r'new.?grad|junior|\bjr\b|entry|early.?career|graduate|campus|associate|\bi\b|\b1\b', re.I)
TECHNICAL = re.compile(r'engineer|(?:systems?|linux|unix|database|network|cloud) admin|develop|software|programm|scien|technical|technolog|\bdata\b|\bai\b|\bml\b|machine learning|computer|cloud|'
                       r'platform|\bqa\b|\btest(?:ing|er)?\b|devops|\bsre\b|security|\bcyber|\bit\b|quant|robot|\bstaff\b|architect|'
                       r'new.?grad|early.?career|\bmts\b|builder|hacker|solutions|automation|\bllms?\b|application|compiler|\bsde\d?\b', re.I)
# says outright that it hires graduates: worth a look unless the field is plainly another one
GRADS = re.compile(r'new.?(?:college.?)?grad|\bncg\b|college grad|university grad|graduate program|(?<!\d)202[78](?!\d)', re.I)
# "verification" in a systems job can mean testing software, so an agent looks
SOFT_TOOLS = re.compile(r'(?:development|software|design|cad|eda) tools|tooling engineer|(?:systems?|software|simulation|autonomy|platform) (?:engineer|test).{0,60}(?:verification|validation)|(?:software|systems?|autonomy|simulation) (?:verification|validation)', re.I)
# fields whose titles share words with ours: "Radiologic Technologist", "Security Officer", "Test Center Administrator"
OTHER_FIELD = re.compile(r'\b(?:rn|lpn|lvn|cna|nurs\w*|medical|physician|surg\w*|patient|clinic\w*|radiolog\w*|mammogra\w*|sonogra\w*|ultrasound|x-?ray|mri|ct|cath|'
                         r'imaging tech\w*|oncolog\w*|cardio\w*|dental|dentist|therap\w*|pharmac\w*|hospital\w*|histo\w*|cyto\w*|phlebotom\w*|laborator\w*|lab tech\w*|sterile|dialysis|'
                         r'veterinar\w*|behavior(?:al|ist)?\b(?! (?:verif|valid|plan|predict|model|simul|engine))|caregiver|health (?:aide|coach)|security (?:officer|guard|patrol)|guard|police|loss prevention|operator|driver|warehouse|cook|chef|server|'
                         r'barista|cashier|store|retail|teller|banker|teacher|teaching|professor|faculty|postdoc\w*|post-doc\w*|construction|welder|machinist|mechanic|assembler|janitor\w*|'
                         r'custodian|installer|landscap\w*|automotive|aircraft|avionics|lube|tire|geolog\w*|agronom\w*|lawyer|paralegal|attorney|underwrit\w*|claims|payroll|receptionist|'
                         r'executive|coordinator|liaison|administrative|secretary|human resources|public relations|strategist|representative|intern(?:e|ado)?)\b', re.I)
OTHER_STAFF = re.compile(r'staff (?:nurse|accountant|pharmac|attorney|physician|therap|assistant|writer|auditor)|\bstaffing\b', re.I)


@functools.lru_cache(maxsize=None)  # one title is asked about several times per run
def clean(title):
    """The title without links, dates and req numbers, so one job posted 50 times is sorted once."""
    t = re.sub(r'https?://\S+', ' ', title or '')
    t = re.sub(r'\b\d{1,2}/\d{1,2}/(?:\d{2,4})?|[(\[#]*\b(?:[A-Z]{1,4}-?)?\d{5,}\b[)\]]*', ' ', t)
    return re.sub(r'\s+', ' ', t).strip(' -–—,|').lower()


STUDENT = re.compile(r'\b(?:(?:under)?graduate |phd |summer |fall |winter |spring |student )*(?:intern(?:s|ship|ships)?|co-?op|stagiaire|stage|student|summer (?:analyst|associate))\b', re.I)
YEAR = re.compile(r'\b(?:summer|fall|winter|spring)?\s*20[12]\d\b', re.I)


def without_student(title):
    """The title without the words that make it an internship or tie it to a class year: what kind of work is left?"""
    return re.sub(r'\s+', ' ', YEAR.sub(' ', STUDENT.sub(' ', title))).strip(' -–—,|/():')


@functools.lru_cache(maxsize=None)
def first_cut(title, label='', students=False):
    """(answer, why). students: internships and past class years are judged by the kind of work, like any other title."""
    t = clean(title)
    why = old.title_verdict(re.sub(r'\b(?:early|late|growth)[- ]stage\b', ' ', title, flags=re.I))  # "stage" alone is a French internship
    if not why:
        return 'pass', 'names a software job'
    if students and why.startswith(('intern', 'a past class')):
        rest = without_student(title)
        if re.search(r'\bph\.?d\b', t):
            if not re.search(r'\bms\b|\bbs\b|\bma?sc?\b|master|bachelor|graduate', t):
                return 'drop', 'PhD-only title'
            rest = re.sub(r'(?:\bms|master\S*)?\W*\bph\.?d\b', ' ', rest, flags=re.I)  # "MS/PhD": a master's is enough
        if not re.search(r'[a-z]{3}', re.sub(r'\b(?:program|programme|university|campus|early careers?|the|and|for)\b', ' ', rest.lower())):
            return 'unsure', 'a program that does not name the work'
        cut, why = first_cut(rest, label)
        # internship titles are vague and few: an agent sorts the ones a keyword would drop for their field
        return ('unsure', why) if why in ('no technical word in the title', 'title names another field') else (cut, why)
    if why.startswith(('intern', 'a past class', 'title asks for a clearance')):
        return 'drop', why
    if GRADS.search(t) and not OTHER_FIELD.search(t):
        return 'unsure', why
    if PLAIN_SENIOR.search(t) and not re.search(r'new.?grad|junior|\bjr\b|entry|early.?career|assoc(?:iate)? (?:software )?engineer', t, re.I):
        return 'drop', 'title names a higher level'
    if not TECHNICAL.search(t) or OTHER_STAFF.search(t):
        return 'drop', 'no technical word in the title'
    if OTHER_FIELD.search(t) or old.NOTSOFT.search(t) and not SOFT_TOOLS.search(t):
        return 'drop', 'title names another field'
    if re.search(r'\b(?:iii|iv|v|[3-9]|l[4-9])\b(?!-)|\b(?:lead|architect)\b', t, re.I) and not JUNIOR.search(t):
        return 'drop', 'title names a higher level'
    if re.search(r'(?<!technical )(?<!data )(?<!research )\bstaff\b[ ,-]+(?:[\w/&+.-]+ ){0,4}(?:engineer|scientist|developer)', t, re.I):
        return 'drop', 'title names a higher level'
    return 'unsure', why


def state(store, title, label=''):
    """(1 read it / 0 no / None an agent has to sort it, why)"""
    agents = paths.settings()['judging'] == 'fit'
    cut, why = first_cut(title, label, agents)
    if cut == 'pass' or cut == 'drop' and not agents:
        return int(cut == 'pass'), why
    known = store.one('SELECT ok, why FROM titles WHERE title = ?', clean(title))
    return (known['ok'], known['why']) if known else (None, why)


def parked(title, label=''):
    """True for a title keywords would turn down. There are half a million, so they wait in `dropped` until an agent says yes."""
    return first_cut(title, label, True)[0] == 'drop'


def refilter(store):
    """Apply today's filter to every open job, so a better filter reaches the ones already saved."""
    read = {r['job_key'] for r in store.all('SELECT DISTINCT job_key FROM facts')}
    with store.tx():
        for r in store.all('SELECT key, title, label, title_ok, old_verdict FROM jobs WHERE closed IS NULL'):
            ok, why = state(store, r['title'], r['label'])
            if r['old_verdict'] == 'yes' or ok is None and r['key'] in read:
                ok = 1  # someone already looked past the title
            if ok != r['title_ok']:
                store.do('UPDATE jobs SET title_ok = ? WHERE key = ?', ok, r['key'])
                store.event('title.sorted', r['key'], ok=ok, why=why, reader='filter')
                store.count('titles the filter now sees differently')


# countries the shared pattern doesn't know. Only a whole name after the last comma counts: Lebanon, NH and Jamaica, NY are in the US
COUNTRIES = {c.lower() for c in ('Afghanistan|Albania|Algeria|Angola|Azerbaijan|Bahrain|Belarus|Bolivia|Bosnia|Bosnia and Herzegovina|Botswana|Cambodia|Cameroon|Cuba|'
    'Dominican Republic|Ecuador|El Salvador|Ethiopia|Ghana|Guatemala|Honduras|Iceland|Iraq|Ivory Coast|Jamaica|Jordan|Kazakhstan|Kosovo|Kuwait|Laos|Lebanon|Macau|'
    'Malta|Mauritius|Moldova|Mongolia|Montenegro|Mozambique|Myanmar|Namibia|Nepal|Nicaragua|North Macedonia|Oman|Panama|Paraguay|Russia|Rwanda|Senegal|Slovenia|'
    'Tanzania|Trinidad and Tobago|Tunisia|Uganda|Uzbekistan|Venezuela|Zambia|Zimbabwe').split('|')}


def in_range(loc):
    """False only when every place named is clearly somewhere he can't work."""
    here = [p for p in (loc or '').split(';') if p.strip().rpartition(',')[2].strip().lower() not in COUNTRIES]
    return old.place(';'.join(here)) != 'no' if here else False
