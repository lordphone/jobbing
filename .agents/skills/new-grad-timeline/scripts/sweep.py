#!/usr/bin/env python3
"""Read every scriptable job board in full and keep one permanent record of each possible job and its verdict.

  sweep.py boards                             collect companies' second boards from every known posting link
  sweep.py campus                             look for Workday campus sites by their usual names (monthly)
  sweep.py read [--only "A|B"] [--tier 1-3]   read the boards, add new candidates to the ledger, mark gone ones
  sweep.py read --cached                      apply changed title rules to today's saved listings, without the network
  sweep.py texts                              open candidates that have no description yet and apply the clear rules
  sweep.py texts --rejudge                    the same after a rule change: redo every rule verdict, keep the agents'
  sweep.py batches [--size 90]                write what is left for agents to judge: timeline/data/judge/in/NNN.json
  sweep.py verdicts                           store the agents' answers from timeline/data/judge/out/NNN.json
  sweep.py apply                              rewrite timeline/research/<slug>.json from the ledger
  sweep.py report                             coverage and ledger counts

Why: agents used to read whole boards and judge every posting again on each run, saving only what they counted. One
run missed what the next one found (2026-12-22: 109 of 154 "new" postings had been up for days or months). Now a
posting is judged once. It is judged again only when its title or its requirement lines change.

timeline/data/ledger.json    {key: record}; see `new_record`. Verdict `v`: yes, no, or ask (waiting for an agent).
timeline/data/coverage.json  {spec: how much of the board the last read got}. A board counts as read only when full.
"""
import csv, glob, hashlib, json, os, re, sys, threading, time, concurrent.futures as cf
from common import *
import boardread as B

LEDGER, COVER, JUDGE, EXTRA = f'{DATA}/ledger.json', f'{DATA}/coverage.json', f'{DATA}/judge', f'{DATA}/extra_boards.json'
CACHE_DIR = os.path.join(os.environ.get('TMPDIR', '/tmp'), 'newgrad-sweep')  # descriptions; re-downloadable
os.makedirs(CACHE_DIR, exist_ok=True)
DAY = TODAY.isoformat()
MAXY = RULES['max_required_years']

WORKERS = {'gh': 4, 'ashby': 4, 'lever': 4, 'sr': 3, 'wk': 1, 'rip': 2, 'gem': 2, 'eightfold': 1, 'avt': 1, 'wd': 10, 'wd, giant': 3, 'oracle': 14}  # boards read at once, per job system

# The rules are inventory/job-rules.md. This file applies the clear cases; agents judge the rest.
# ---- titles ----
SOFT = re.compile(r'software|\bs/?w\b|\bfde\b|computer scien|product engineer|performance engineer|robot learning|reinforcement|research engineer|\bbuilder\b|\bdeveloper\b|\bsde\b|\bswe\b|programmer|full.?stack|back.?end|front.?end|\bweb\b|mobile|\bios\b|android|machine learning|\bml\b|\bai\b|\bgen ?ai\b|'
                  r'artificial intell|agentic|\bllm|data (?:platform |infrastructure |warehouse |& ai |and ai )?engineer|platform|infrastructure|cloud|dev ?(?:sec)?ops|site reliab|\bsre\b|'
                  r'forward.?deployed|technical staff|\ba?mts\b|applied scien|research (?:engineer|scien)|deep learning|computer vision|\bnlp\b|robotic|autonomy|compiler|'
                  r'quant\w* (?:dev|eng)|kernel|distributed|database|\bapi\b|java\b|python|\.net\b|c\+\+|c#|react|golang|salesforce dev|servicenow dev|sap dev|application|'
                  r'cyber|security engineer|\bqa\b|quality (?:eng|assur|auto)|\btest(?:ing)?\b|sdet|(?:sales|solutions?|support|customer|success|implementation|applications?) (?:\w+ )?engineer|integration|automation|algorithm|embedded|simulation|graphics|game(?:play)? (?:eng|dev)|blockchain|trading (?:system|tech)|etl\b|sql', re.I)
ENGW = re.compile(r'engineer|\bsdet\b|\bfde\b|computer scien|(?:\bai\b|product|software|agent) builder|developer|programmer|\bsde\b|\bswe\b|\bsre\b|technical staff|\ba?mts\b|scientist|technologist|\bdev\b|'
                  r'(?:technology|software|engineering|\bit\b|digital|\bai\b|technical)\b.*\b(?:program|analyst|associate|rotation\w*|academy|residen\w*|graduate|fellow\w*|consultant)|'
                  r'(?:program|analyst|associate|rotation\w*|academy|residen\w*|graduate|fellow\w*)\b.*\b(?:technology|software|engineering|\bai\b)', re.I)
ENTRY = re.compile(r'new.?grad|\bncg\b|college grad|university grad|\bgraduate\b|early.?(?:in.?)?career|entry.?level|junior|\bjr\b|\bcampus\b|class of|\b20(?:27|28)\b|'
                   r'(?:engineer|developer|programmer|\bsde|\bswe|scientist|analyst|staff|\bdev|level|architect|specialist)[ ,(-]*(?:i|1)\b(?![-–/]?\d)|\bamts\b|'
                   r'associate (?:[\w./&+-]+ ){0,4}(?:engineer|developer|programmer|scientist|consultant)|(?:engineer|developer)[ ,(-]+associate|residen(?:t|cy)|apprentice|'
                   r'rotation|development program|emerging talent|launch program|entry\b', re.I)
SENIOR_T = re.compile(r'\b(?:senior|sr|lead|principal|manager|mgr|director|head|vp|vice president|chief|distinguished|fellow(?!ship)|architect|expert|[slp]mts|'
                      r'iii|iv|v|vi|(?<!level )3|4|5|l[4-9]|e[4-9]|ic[3-9]|supervisor|president|experienced|mid|tl|intermediate|seasoned)\b(?![-–/]?\d)|(?<!technical )(?<!technical-)\bstaff\b(?!/analyst)|\b(?:mid|sr)[-/. ]', re.I)
INTERN = re.compile(r'\bintern(?:s|ship|ships)?\b|\bstagiaire|\bstage\b|alternan|ausbildung|auszubild|praktik|aprendiz|estagi|duales studium|\bco-?op\b|student|working student|werkstudent|thesis|summer (?:analyst|associate|20\d\d(?! (?:start|grad)))|\bph\.?d\b(?!.*(?:\bms\b|master|\bbs\b))', re.I)
NOTSOFT = re.compile(r'hardware|electrical|mechanical|\bcivil\b|structural|chemical|manufactur|process engineer|industrial engineer|field service engineer|\basic\b'
                     r'|\bfpga\b|\brtl\b|analog|firmware|physical design|circuit|\brf\b|optical|photonic|silicon|semiconductor process|'
                     r'facilit|maintenance|quality (?!eng|assur|auto)|\bqc\b|validation|verification|technician|business develop|real estate|land dev|curriculum|instructional|training dev|'
                     r'learning (?:experience|and dev|& dev)|sales (?!eng)|account|marketing|recruit|talent|legal|counsel|nurse|clinical|pharma|biolog|chemist|\bhvac\b|plumb|electrician|project engineer|geotech|environmental|'
                     r'water|highway|bridge|traffic|power systems|substation|nuclear|materials|packaging|tooling|estimator|(?<!ai )(?:audio|acoustic|safety) (?:engineer|tech|spec|manag)|warranty|drilling|petroleum|reservoir|tax\b|audit|'
                     r'product (?:manager|owner|designer|market)|designer|trainer|annotat|tutor|writer|sourc|procure|supply|buyer|economist|statistician|content', re.I)
SOFT_STRONG = re.compile(r'software|\bs/?w (?:eng|dev)|\bsde\b|\bswe\b|full.?stack|back.?end|front.?end|programmer|web dev|(?:machine learning|\bml\b|\bai\b|data|platform|java|python|\.net|cloud|application) (?:engineer|developer)|'
                         r'developer|technical staff|\ba?mts\b|forward.?deployed|research engineer|\bsdet\b', re.I)
CLEARED = re.compile(r'\bts/?sci\b|top secret|\bpoly(?:graph)?\b|\bctj\b|\b(?:secret|active|security)\b.{0,15}\bclearance\b|\bcleared\b', re.I)


def title_verdict(t):
    """'' when the title could be an entry-level software job, else why it can't be."""
    t = re.sub(r'https?://\S+', ' ', t)  # some boards put a link in the title
    if INTERN.search(re.sub(r'summer 20\d\d', '', t, flags=re.I) if re.search(r'new.?grad|entry|graduat|early.?career|full.?time', t, re.I) else t):
        return 'intern, co-op or PhD-only title'
    if re.search(r'(?<!/)\b202[0-6]\b(?!-\d)', t) and not re.search(r'(?:dec\w*|fall|winter) 2026', t, re.I) and not re.search(r'\b202[78]\b', t):
        return 'a past class year'
    entry = ENTRY.search(t)
    if SENIOR_T.search(re.sub(r'member of (?:the )?technical staff|associate(?: vice)? president', 'mts', t, flags=re.I)) and \
            not re.search(r'new.?grad|junior|\bjr\b|entry|early.?career|graduate|campus|^(?!.*\b(?:senior|sr|staff|lead|principal)\b).*\bi\s*(?:/|or|-|,|&|and|to)\s*ii\b|\b1\s*(?:/|or|-|,|&|and|to)\s*2\b', t, re.I):
        return 'title names a higher level'
    if CLEARED.search(t):
        return 'title asks for a clearance'
    program = re.search(r'new.?grad|college grad|university grad|early.?career|\bresident\b|\b202[78]\b', t, re.I)  # "APX (New Grad 2027)"
    if re.search(r'\bai ?ml resident|\bai resident|emerging talent', t, re.I):
        return ''
    if program and not NOTSOFT.search(t) and not re.search(r'finance|bank|consult(?!ant.*tech)|operations|\bhr\b|human res|risk|invest|\brns?\b|nurs|fire|architect|construction|survey|assurance|mechan|wealth|commercial|supply|accounting|media|design(?!.*(?:software|web))', t, re.I) and \
            (SOFT.search(t) or len(t.split()) <= 6 or re.search(r'tech|engineer|\bit\b|digital|develop', t, re.I)):
        return ''
    if not ENGW.search(t):
        return 'not an engineering title'
    if NOTSOFT.search(t) and not SOFT_STRONG.search(NOTSOFT.sub(' ', t)):
        return 'not a software title'
    # "Engineer - Guest Feedback" may be software: its description decides (rule())
    if not SOFT.search(t) and not re.search(r'engineer|developer|programmer', t, re.I) and not (entry and re.search(r'engineer|technolog|program', t, re.I)) and not re.fullmatch(r'\W*(?:systems? )?engineer\W*', t, re.I):
        return 'not a software title'
    return ''


# ---- places ----
FOREIGN = re.compile(r'\bindia\b|haifa|herzliya|petah|petach|yokneam|yoqneam|raanana|ra.anana|jerusalem|netanya|rehovot|beer.?sheva|bengaluru|bangalore|hyderabad|pune|chennai|mumbai|gurgaon|gurugram|noida|israel|tel aviv|london|united kingdom|\buk\b|england|scotland|ireland|dublin(?!,? (?:ca|oh))|germany|berlin|munich|'
                     r'france|paris(?!,? tx)|spain|madrid|barcelona|portugal|lisbon|poland|warsaw|krakow|romania|bucharest|hungary|budapest|czech|prague|netherlands|amsterdam|belgium|sweden|stockholm|norway|denmark|'
                     r'finland|switzerland|zurich|austria|italy|milan(?!,? (?:mi|tn))|greece|turkey|istanbul|ukraine|serbia|bulgaria|sofia|estonia|lithuania|latvia|china|beijing|shanghai|shenzhen|hong kong|taiwan|taipei|japan|tokyo|'
                     r'korea|seoul|singapore|malaysia|penang|vietnam|thailand|philippines|manila|indonesia|australia|sydney|melbourne(?!,? fl)|new zealand|brazil|s[aã]o paulo|(?<!new )mexico(?! city, mo)|argentina|colombia|bogot|chile|costa rica|'
                     r'egypt|cairo|saudi|riyadh|dubai|\buae\b|emirates|qatar|pakistan|bangladesh|sri lanka|nigeria|kenya|south africa|emea|apac|latam|europe|morocco|slovak|croatia|cyprus|luxembourg|armenia|georgia, tbilisi|uruguay|peru|'
                     r'(?:^|[,;] ?)(?:gb|fr|es|pt|pl|ro|cn|jp|kr|sg|au|br|mx|nl|se|ch|ie|ph|my|tw|cz|hu|it|dk|fi|no|at|be)$', re.I)
FOREIGN_CODE = re.compile(r', ?(?:in|de|il|id|ar|co)$')  # lower case only: "Pune, MH, in" is India, "Gary, IN" is Indiana
US_CITY = re.compile(r'new york(?! mills)|san francisco|chicago|seattle|boston|austin|los angeles|palo alto|san jose, ca|mountain view|sunnyvale|menlo park|san mateo|redmond|bellevue|atlanta|dallas|denver|\bnyc\b', re.I)
CANADA_OTHER = re.compile(r'ottawa|calgary|edmonton|waterloo|kitchener|winnipeg|halifax|saskat|regina|victoria, bc|alberta|manitoba|nova scotia|new brunswick, canada|london, on|kanata|hamilton, on|guelph', re.I)
CANADA_OK = re.compile(r'toronto|montr|qu[eé]bec|\bqc\b|laval|vancouver(?!,? wa)|mississauga|markham|burnaby|richmond hill|vaughan|oakville|brampton|richmond, b|surrey, b', re.I)


def place(loc):
    """'yes' (US, the Toronto, Vancouver and Quebec areas, or remote), 'no', or 'maybe' ("3 Locations", blank)."""
    if not (loc or '').strip() or re.search(r'\d+ locations|multiple|various|several', loc, re.I):
        return 'maybe'
    some = False
    for p in re.split(r';|\s\|\s|\s/\s|\bor\b', loc):
        p = p.strip()
        if not p:
            continue
        if CANADA_OK.search(p) or US_CITY.search(p) or re.search(r'\bremote\b', p, re.I) and HOME.search(p) and not CANADA_OTHER.search(p):
            return 'yes'
        if FOREIGN.search(p) or FOREIGN_CODE.search(p) or CANADA_OTHER.search(p):
            continue
        if re.search(r'canada|\bon\b,? ?ca\b|ontario|british columbia', p, re.I) and not re.search(r'remote|ontario, ca\b(?!n)', p, re.I):
            some = True
            continue
        if is_us([p]) or re.search(r'\bremote\b|united states|\bus\b|\busa\b', p, re.I):
            return 'yes'
        some = True
    return 'maybe' if some else 'no'


# ---- keys ----
def pkey(url):
    """One key per posting, whichever link shows it: Greenhouse ids work on company domains too, and a Workday req
    keeps its number when the title in its link changes."""
    u = url or ''
    m = re.search(r'gh_jid=(\d+)', u) or re.search(r'greenhouse\.io/(?:embed/)?[\w-]+/jobs/(\d+)', u)
    if m:
        return 'gh:' + m[1]
    m = re.search(r'(?:ashbyhq\.com|lever\.co)/[^/]+/([0-9a-f-]{36})', u)
    if m:
        return m[1]
    m = re.search(r'//([^/]+)/.*?([0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12})', u)
    if m:
        return m[2]
    m = re.search(r'//([\w-]+)\.wd\d+\.myworkdayjobs\.com/.*_([^/_?]*\d[^/_?]*)', u)
    if m:
        return f'wd:{m[1]}:{m[2].upper()}'
    m = re.search(r'//([^/]+)/.*?(?:/job/|JobDetail\?jobId=|/jobs/|/details/|/search/|/postings?/|/results/|/j/|JobDetail/[^/]*/)([\w-]*\d[\w-]*)', u)
    host = norm_url(u).split('/')[0]
    if m:
        ids = re.findall(r'\d{5,}(?:-\d+)?|[0-9a-f-]{36}', re.sub(r'[?#](?!jobId).*', '', u))
        return f'{host}:{ids[-1] if ids else m[2]}'
    return f'{host}:{(url_id(u) or {norm_url(u)}).copy().pop()}'


def load(p, default):
    try:
        return json.load(open(p))
    except (OSError, ValueError):
        return default


def save(p, o):
    t = p + '.tmp'
    with open(t, 'w') as f:  # one record per line, so a git diff shows which postings changed
        if isinstance(o, dict):
            f.write('{\n' + ',\n'.join(json.dumps(k) + ': ' + json.dumps(o[k], ensure_ascii=False) for k in sorted(o)) + '\n}\n')
        else:
            json.dump(o, f, ensure_ascii=False)
    os.replace(t, p)


def new_record(c, spec, j):
    return {'c': c, 'spec': spec, 't': j['title'], 'loc': j['loc'], 'url': j['url'], 'posted': j['date'], 'first': DAY, 'last': DAY,
            'gone': '', 'v': 'ask', 'why': '', 'by': '', 'h': ''}


def listing(spec):
    return os.path.join(CACHE_DIR, 'board-' + hashlib.sha1(spec.encode()).hexdigest() + '.json')


def tcache(k):
    return os.path.join(CACHE_DIR, hashlib.sha1(k.encode()).hexdigest() + '.json')


def board_of(u):
    """The board a posting link belongs to, as a spec, for the job systems whose links name it; else ''."""
    for pat, fmt in ((r'(?:boards|job-boards)(?:\.eu)?\.greenhouse\.io/(?:embed/job_(?:board|app)\?for=)?(?!embed)([\w-]+)', 'gh:{}'),
                     (r'jobs\.eu\.lever\.co/([\w.-]+)', 'levereu:{}'), (r'jobs\.lever\.co/([\w.-]+)', 'lever:{}'),
                     (r'jobs\.ashbyhq\.com/([\w.%-]+)', 'ashby:{}'), (r'(?:jobs|careers)\.smartrecruiters\.com/([\w-]+)/', 'sr:{}'),
                     (r'//([\w-]+)\.(wd\d+)\.myworkdayjobs\.com/(?:wday/cxs/[\w-]+/)?(?:[a-z]{2}-[A-Z]{2}/)?([\w-]+)', 'wd:{}/{}/{}'),
                     (r'//([\w.-]+\.oraclecloud\.com)/hcmUI/CandidateExperience/[\w-]+/sites/([\w-]+)', 'oracle:{}/{}'),
                     (r'ats\.rippling\.com/(?:[a-z]{2}-[A-Z]{2}/)?([\w-]+)/jobs', 'rip:{}'), (r'jobs\.gem\.com/([\w-]+)', 'gem:{}'),
                     (r'apply\.workable\.com/(?!j/|api/)([\w-]+)/', 'wk:{}'), (r'//([\w-]+)\.applytojob\.com', 'atj:{}'),
                     (r'//([\w-]+)\.bamboohr\.com', 'bamboo:{}'), (r'//([\w-]+)\.breezy\.hr', 'breezy:{}')):
        m = re.search(pat, u or '')
        if m:
            return fmt.format(*m.groups())
    return ''


def cmd_boards():
    """Companies often have a second board, and it tends to be the campus one (Cadence Univ_Careers, DraftKings
    Campus_Career_Portal, DoorDash Canada). Collect every board any known posting link points at."""
    main = {}
    for r in csv.DictReader(open(f'{TIMELINE}/sources.csv')):
        if r['jobs.py spec']:
            main.setdefault(r['jobs.py spec'].lower(), r['Company'])
    out = load(EXTRA, {})
    names = {c['name'] for c in load_companies()}

    def add(c, u):
        sp = board_of(u)
        if sp and sp.lower() not in main and c in names and sp.lower() not in {x.lower() for x in out}:
            out[sp] = [c]
    for f in glob.glob(f'{TIMELINE}/research/*.json') + glob.glob(f'{DATA}/prev/research/*.json'):
        d = load(f, {})
        for p in (d.get('postings') or []) + (d.get('dropped') or []):
            if isinstance(p, dict):
                add(d.get('company'), p.get('url'))
    for c in load(f'{DATA}/trackers.json', []):
        for v in c.values():
            for p in v if isinstance(v, list) else []:
                if isinstance(p, dict):
                    add(c['name'], p.get('url'))
    cov = load(COVER, {})
    for sp in list(out):
        if sp.lower() in main or 'no such board' in cov.get(sp, {}).get('note', ''):
            del out[sp]
    save(EXTRA, out)
    print(f'{len(out)} second boards -> timeline/data/extra_boards.json')


CAMPUS = ('Campus', 'University', 'EarlyCareers', 'Early_Careers', 'Univ_Careers', 'University_Careers', 'Campus_Careers', 'CampusCareers', 'UR', 'Students')
GENERAL = ('External', 'Careers', 'External_Careers', 'ExternalCareers', 'External_Career_Site', 'ExternalCareerSite')
CAMPUS_SITE = re.compile(r'univ|campus|early.?career|grad|student|college', re.I)


def cmd_campus():
    """Look for a campus site next to every company's Workday board (or a main site next to a campus one), by the
    names companies commonly use. About 10
    minutes; run it once a month or so, since the sites it finds are kept."""
    out = load(EXTRA, {})
    done_ = {s.lower() for s in specs()}
    jobs_ = {}
    for s, cs in specs().items():
        if s.startswith('wd:'):
            jobs_.setdefault(tuple(s[3:].split('/')[:2]), (cs[0], set()))[1].add(s.split('/')[-1])
    t0, budget, n = time.time(), float(os.environ.get('SWEEP_SECONDS', 1500)), 0

    def one(x):
        (t, pod), name = x
        if f'wd:{t}/{pod}/{name}'.lower() in done_ or time.time() - t0 > budget:
            return x, 0
        try:
            d = B.jget(f'https://{t}.{pod}.myworkdayjobs.com/wday/cxs/{t}/{name}/jobs', {'appliedFacets': {}, 'limit': 1, 'offset': 0, 'searchText': ''}, tries=3)
            return x, (d or {}).get('total') or 0
        except B.Failed:
            return x, 0
    # where the only board we know is the campus one, look for the main one instead
    todo = [(k, name) for k, (_, have) in jobs_.items() if all(CAMPUS_SITE.search(h) for h in have) for name in GENERAL]
    todo += [(k, name) for name in CAMPUS for k in jobs_]
    with cf.ThreadPoolExecutor(12) as ex:
        for ((t, pod), name), total in ex.map(one, todo):
            if total:
                out[f'wd:{t}/{pod}/{name}'] = [jobs_[(t, pod)][0]]
                n += 1
                print(f'  {jobs_[(t, pod)][0]}: {name} ({total} postings)', flush=True)
                save(EXTRA, out)
    print(f'{n} campus sites found in {time.time() - t0:.0f}s -> timeline/data/extra_boards.json')


def specs():
    """{spec: [company, ...]} for every company with a reader, second boards included."""
    out = {}
    for r in csv.DictReader(open(f'{TIMELINE}/sources.csv')):
        sp = r['jobs.py spec']
        if sp and sp.split(':')[0] in B.READERS:
            out.setdefault(sp, []).append(r['Company'])
    for sp, cs in load(EXTRA, {}).items():
        out.setdefault(sp, cs)
    return out


# ---- requirement lines ----
YEARS = re.compile(r'(?<![\w$.,-])(\d{1,2}|one|two|three|four|five|six|seven|eight|ten)\s*(?:\(\d+\)\s*)?(\+|plus|or more)?\s*(?:(?:-|–|—|to)\s*(\d{1,2}|two|three|four|five|six|seven|eight|ten)\s*\+?)?\s*(?:or more |\+ ?)?(?:years?|yrs?)\b', re.I)
NUM = dict(one=1, two=2, three=3, four=4, five=5, six=6, seven=7, eight=8, ten=10)
SOFTREQ = re.compile(r'prefer|nice to have|bonus|\bplus\b|desired|ideal', re.I)
LABEL = re.compile(r'new.?grad|recent.{0,12}grad|entry.?level|early.?(?:in.?(?:your.?)?)?career|junior(?!,? (?:and \w+ )?(?:engineer|developer|team|staff|member|colleague|scientist|peer|level)\w*)|university grad|college grad|graduating|class of 202|0\s*(?:-|–|to)\s*\d\+? ?(?:years|yrs)|no (?:prior )?experience|'
                   r'graduat(?:ed|ion) (?:date|between|by|in)|rotational', re.I)
CITIZEN = re.compile(r'(?:must be|requires?|required to be|only)\s+(?:an? |to be an? )?(?:u\.?s\.?|united states) citizen|(?:u\.?s\.?|united states) citizenship (?:is |status )?(?:required|and(?! immigration))|(?:u\.?s\.?|united states) citizenship\s*(?:\(?required|[.;•*]|$)|citizenship required|'
                     r'(?:active|current|obtain|maintain|possess|hold|eligib\w+ for)[^.;]{0,60}(?:security|secret|government|dod|doe|ts/?sci|top secret|public trust|q)[^.;]{0,20}clearance|clearance (?:is )?required|\bts/sci\b', re.I)
# "Must be a U.S. person", and the label style: "Eligibility Requirements: U.S. Citizen", "Clearance Requirement: Top Secret"
CITIZEN2 = re.compile(r'(?:must (?:be|qualify as)|requires?|only|limited to)[^.;]{0,30}\bu\.?s\.? persons?\b|u\.?s\.? person(?: status)? (?:is )?required|eligibility requirements?:?\s*(?:u\.?s\.?|us)\W{0,4}citizen|clearance requirements?:\s*(?!none|n/a)\w|(?:u\.?s\.?|united states) citizens? only|'
                      r'(?:u\.?s\.?|united states) citizenship:|(?:proof|verification) of (?:u\.?s\.?|united states) citizenship', re.I)
HEADING = re.compile(r"(?P<soft>[Ww]hat [Ww]e [Vv]alue ?:|(?:Preferred|PREFERRED|Desired|DESIRED|Bonus|BONUS)(?: [A-Za-z&]+){0,3} ?:|(?:Preferred|PREFERRED|Desired|DESIRED) (?:Qualif|QUALIF|Skill|SKILL|Exper|EXPER)\w*|Nice[- ][Tt]o[- ][Hh]aves?\b|(?:Bonus|Extra) [Pp]oints)|"
                     r"(?P<hard>[Ww]hat [Ww]e [Rr]equire ?:|What [Yy]ou.ll [Nn]eed|(?:Required|REQUIRED|Minimum|MINIMUM|Basic|BASIC) (?:Qualif|QUALIF|Skill|SKILL|Exper|EXPER)\w*|(?:Requirements|REQUIREMENTS|Qualifications|QUALIFICATIONS|Must[- ][Hh]aves?) ?:|ADDITIONAL REQUIREMENTS)")
KEEP = re.compile(r'years?\b|yrs\b|grad|entry|junior|early.career|degree|bachelor|master|ph\.?d|mentor|\blead\b|leading|senior|own(?:ing|ership)|architect|citizen|clearance|u\.?s\.? person|itar|green card|permanent resident|'
                  r'sponsor|work authori|\$\s?\d{2,3}[,k\d]|deadline|apply by|applications? (?:close|due)|level|experience', re.I)
SENIOR_X = re.compile(r'(?:extensive|significant|substantial|seasoned)\s+(?:[\w/,&-]+\s+){0,3}?experience|proven (?:[\w-]+\s+){0,2}(?:track record|work experience|professional experience)|track record (?:of |in )?(?:owning|building|shipping|leading|delivering|scaling|designing)\b|'
                      r'(?:looking for|seeking|hiring|as) (?:an? |our )?(?:[\w-]+ ){0,2}(?:senior|staff|seasoned|veteran|experienced) (?:[\w/-]+ ){0,4}(?:engineer|developer|scientist)\b|'
                      r'(?:several|many|multiple) years of', re.I)
CODE = re.compile(r'software|programming|\bcod(?:e|ing)\b|python|\bjava\b|javascript|typescript|c\+\+|c#|golang|\brust\b|\bapis?\b|kubernetes|\baws\b|azure|\bsql\b|machine learning|\bllms?\b|backend|back-end|frontend|front-end|full.?stack|\bgit\b|ci/cd|microservice', re.I)
DUTIES = re.compile(r'mentor|coach|(?:lead|leading|manage|managing) (?:a |the |our |an )?(?:[\w-]+ ){0,2}(?:team|engineers)|own(?:ing)? the (?:[\w-]+ ){0,3}architecture|(?:senior|staff|principal|lead) (?:[\w-]+ ){0,2}(?:engineer|developer|scientist)|engineer (?:ii|iii|2|3)\b|level (?:ii|iii|2|3|4)\b', re.I)
NOSPONSOR = re.compile(r'(?:not|unable to|cannot|can\'t|won\'t|no)\b[^.;]{0,50}\bsponsor|without[^.;]{0,30}sponsorship|sponsorship (?:is )?(?:not|un)|authorized to work[^.;]{0,60}permanent', re.I)
DEADLINE = re.compile(r'(?:deadline|apply by|applications? (?:close|due|will be accepted (?:until|through))|accept(?:ing|ed)? applications (?:until|through)|closing date)[^.;]{0,70}', re.I)


def sentences(t):
    return [s.strip() for s in re.split(r'(?<=[.;!?])\s+(?=[A-Z•*\-\d])|\s[•·●▪◦*]\s|\s-\s(?=[A-Z])|(?<=[a-z\)])\s(?=(?:Bachelor|Master|Experience|Minimum|Required|Preferred|Strong|Proficien|At least|You |Knowledge|Familiar|Ability)\b)', t) if s.strip()]


def years_asked(t):
    """Smallest number of years each experience line asks for, outside preferred / nice-to-have lines."""
    out, soft = [], False
    for s in sentences(t):
        if re.search(r'^\W*(?:preferred|nice.to.have|bonus|desired|what would be)\b|preferred (?:qualif|skill|experience)|nice to have', s, re.I):
            soft = True
        elif re.search(r'(?:minimum|required|basic|must.have) (?:qualif|skill|req|experience)|^\W*(?:requirements|qualifications|responsibilities)\b', s, re.I):
            soft = False
        for m in YEARS.finditer(s):
            n = int(m[1]) if m[1].isdigit() else NUM[m[1].lower()]
            if re.search(r'(?:up to|less than|fewer than|under|maximum(?: of)?|no more than|at most)\W*$', s[max(0, m.start() - 16):m.start()], re.I):
                n = 0
            near = s[max(0, m.start() - 70):m.end() + 90]
            if n > 15 or not re.search(r'experience|background|working|industry|professional|hands|develop|program|engineer|\bin\b', near, re.I) or \
                    re.search(r'(?:for|over|than|past|last|next|within|every|founded|history|vest\w*|old)\W+(?:the )?(?:past |last )?$', s[max(0, m.start() - 22):m.start()], re.I) or 'years old' in near or '401' in near:
                continue
            out.append((n, soft or bool(SOFTREQ.search(near)), s[max(0, m.start() - 60):m.end() + 80].strip()))
    return out


def preferred_at(t, i, j):
    """True when the words at t[i:j] are only a preference: a "What we value" / "Preferred" section, or "is a plus" beside them."""
    lo, hi = max(t.rfind('. ', 0, i), t.rfind(' • ', 0, i), i - 160) + 1, t.find('. ', j)
    if re.search(r'\bprefer|\ba plus\b|nice to have|\bdesired\b|not required', t[max(lo, 0):min(hi if hi > 0 else j + 80, j + 80)], re.I):
        return True
    last = ''
    for m in HEADING.finditer(t, 0, i):
        last = 'soft' if m['soft'] else 'hard'
    return last == 'soft'


def stated_at(t, i, j):
    """True when the sentence holding t[i:j] itself says it is required, whatever section it sits in. Words in the next
    sentence or in a section heading ("Requirements:") don't count."""
    lo = max(i - 60, 0)
    for m in re.finditer(r'(?<!U\.S)[.;] | • | - ', t[lo:i]):  # "U.S. " doesn't end a sentence
        lo = max(i - 60, 0) + m.end()
    for m in HEADING.finditer(t, lo, i):
        lo = m.end()
    own = t[lo:j]
    after = re.match(r'[^.;•]{0,30}?(?<!as )(?<!not )\brequired\b(?! (?:qual|skill|exper))', t[j:j + 45], re.I)
    return bool(re.search(r'\bmust\b|(?<!not )\brequire[sd]?\b|clearance ?:', own, re.I) or after)


def eligibility(title, t):
    """The words that rule him out (citizenship, U.S. person, clearance), or ''. One that is only preferred doesn't."""
    m = CLEARED.search(title)
    if m:
        return title
    for rx in (CITIZEN, CITIZEN2):
        for m in rx.finditer(t):
            if re.search(r'not required|or (?:permanent|lawful)|regardless|: ?none\b|polygraph protection', t[max(0, m.start() - 40):m.end() + 60], re.I) and rx is CITIZEN:
                continue
            if rx is CITIZEN2 and re.search(r'export licen[sc]e|regardless|e-verify', t[max(0, m.start() - 60):m.end() + 200], re.I):
                continue
            if stated_at(t, m.start(), m.end()) or not preferred_at(t, m.start(), m.end()):
                return t[max(0, m.start() - 20):m.end() + 40].strip()
    return ''


def soft_clearance(t):
    """A clearance or citizenship line that reads as a preference: never a script's yes, an agent reads it."""
    return any(preferred_at(t, m.start(), m.end()) for m in CITIZEN.finditer(t))


ELIG = re.compile(r'citizen|clearance|u\.?s\.? person|\bitar\b|green card|permanent resident|export control', re.I)


def excerpt(t, cap=1500):
    """The lines a verdict turns on, in their order."""
    out, n = [], 0
    for s in dict.fromkeys(sentences(t)):
        vital = ELIG.search(s)  # never cut: the rule that matters most often sits at the end of a posting
        if n > cap and not vital:
            continue
        if KEEP.search(s) and not re.search(r'equal opportunity|regardless of|discriminat|accommodation|protected veteran|401\(?k|dental|parental leave', s, re.I):
            i = t.find(s)
            cut = max(0, vital.start() - 130) if vital and len(s) > 260 else 0
            s = ('[preferred] ' if re.search(r'clearance|citizen|years?\b', s, re.I) and i >= 0 and preferred_at(t, i, i + len(s)) else '') + s[cut:cut + 260]
            out.append(s)
            n += 0 if vital else len(s)
    return ' | '.join(out)


def req_hash(title, t):
    y = sorted({(n, p) for n, p, _ in years_asked(t)})
    return hashlib.sha1(json.dumps([title.lower(), y, bool(LABEL.search(t)), bool(eligibility(title, t)), bool(re.search(r'ph\.?d', t, re.I))]).encode()).hexdigest()[:12]


def rule(title, t, label='', loc='yes'):
    """(verdict, reason) when the text settles it by the skill's own rules, else ('ask', '')."""
    m = eligibility(title, t)
    if m:
        return 'no', f'needs US citizenship or a clearance: "{m}"'
    ys = years_asked(t)
    hard = [(n, q) for n, soft, q in ys if not soft]
    entry = bool(ENTRY.search(title)) or bool(re.search(r'entry|college|grad|early', label, re.I))
    either = hard and re.search(r'(?:degree|diploma|bachelor\S*|\bbs\b|master\S*)[^.;]{0,40}\bor\b[^.;]{0,25}$', min(hard)[1][:max(0, YEARS.search(min(hard)[1]).start())] if YEARS.search(min(hard)[1]) else '', re.I)
    if either:
        return 'ask', ''
    if hard and min(hard)[0] > MAXY and not entry and not LABEL.search(t):
        return 'no', f'asks {min(hard)[0]}+ years: "{min(hard)[1]}"'
    if not hard and not entry and not LABEL.search(t):  # no years stated, nothing entry-level: senior wording settles it
        m = SENIOR_X.search(t)
        if m:
            return 'no', 'senior wording, no years stated: "' + t[max(0, m.start() - 30):m.end() + 40].strip() + '"'
        soft = [n for n, s_, _ in ys if s_]
        if soft and min(soft) >= 5:
            return 'no', f'no required years, prefers {min(soft)}+'
    if not SOFT_STRONG.search(title) and not re.search(r'machine learning|\bml\b|\bai\b|research engineer|data|infrastructure|reliab|devops|cloud|2027|new.?grad', title, re.I) and len(set(m.lower() for m in CODE.findall(t))) < (3 if SOFT.search(title) else 4):
        return 'no', 'the description is not about building software'
    clean = not soft_clearance(t) and not re.search(r'ph\.?d', t, re.I) and not re.search(r'\b(?:grad\w*|class)[^.;]{0,50}\b202[456]\b', t, re.I) and not re.search(r'u\.?s\.? person|\bitar\b|green card|permanent resident', t, re.I)
    strong = re.search(r'new.?grad|college grad|university grad|early.?career|entry.?level|junior|\bjr\b|software (?:development )?engineer,? (?:i|1)\b|associate software|software developer (?:i|1)\b', title, re.I)
    if strong and not re.search(r'support|specialist|coordinator|licens|asset', title, re.I) and loc == 'yes' and SOFT_STRONG.search(title) and not NOTSOFT.search(title) and clean and (not hard or min(hard)[0] <= 3) and len(t) > 300:
        return 'yes', 'entry-level title'
    if hard and max(hard)[0] <= MAXY and not re.search(r'support|specialist|coordinator|licens|asset', title, re.I) and loc == 'yes' and clean and SOFT_STRONG.search(title) and not NOTSOFT.search(title) and not DUTIES.search(t) and not SENIOR_X.search(t) and len(t) > 600:
        return 'yes', f'requires {max(hard)[0]}+ years at most: "{max(hard)[1][:120]}"'
    return 'ask', ''


def cmd_read():
    only = set(sys.argv[sys.argv.index('--only') + 1].split('|')) if '--only' in sys.argv else None
    lo, hi = 1, 9
    if '--tier' in sys.argv:
        lo, hi = (map(int, (sys.argv[sys.argv.index('--tier') + 1] + '-' + sys.argv[sys.argv.index('--tier') + 1]).split('-')[:2]))
    tier = {c['name']: c['tier'] for c in load_companies()}
    todo = {s: cs for s, cs in specs().items() if any((not only or c in only) and lo <= tier.get(c, 9) <= hi for c in cs)}
    led, cov = load(LEDGER, {}), load(COVER, {})
    t0, budget = time.time(), float(os.environ.get('SWEEP_SECONDS', 540))
    if '--resume' in sys.argv:
        todo = {s: cs for s, cs in todo.items() if not (cov.get(s, {}).get('date') == DAY and (os.path.exists(listing(s)) and (cov[s].get('full') or 'searched only' in cov[s]['note']) or 'refuses' in cov[s]['note'] or '406' in cov[s]['note']))}
    # big and slow boards first, so none is left running alone at the end
    order = sorted(todo, key=lambda s: -(cov.get(s, {}).get('secs') or (60 if s.split(':')[0] in ('apple', 'tiktok', 'amazon', 'eightfold', 'oracle', 'hd', 'ph') else 5)))

    extra = load(EXTRA, {})
    order.sort(key=lambda s: s not in extra)  # campus boards are small and matter most

    def one(s):
        if time.time() - t0 > budget:
            return s, 'time'
        t, kind = time.time(), s.split(':')[0]
        if kind in refused:
            return s, B.Blocked(f'not tried: {kind} refused {refused[kind]} earlier in this run'), 0
        try:
            if '--cached' in sys.argv:
                if not os.path.exists(listing(s)):
                    return s, 'time'
                c0 = cov.get(s) or {}
                return s, B.Read(json.load(open(listing(s))), c0.get('total'), bool(c0.get('full')), c0.get('note', '')), c0.get('secs', 0)
            r = B.read(s)
            return s, r, round(time.time() - t, 1)
        except B.Failed as e:
            # Eightfold and Avature run every customer's board on one system: reading several at once on 2026-12-22 got
            # all 28 refused. One refusal ends that system's reading for the run.
            if kind in ('eightfold', 'avt') and (isinstance(e, B.Blocked) or '406' in str(e)):
                refused[kind] = s
            return s, e, round(time.time() - t, 1)
    refused = {}
    new = seen = skipped = 0
    # one queue per job system, so boards waiting on a busy host's limit don't hold up everyone else's
    pools, futs = {}, []
    for s in order:
        kind = s.split(':')[0]
        if kind == 'wd' and (cov.get(s, {}).get('secs') or 0) > 60:
            kind = 'wd, giant'  # their own small queue, so 12 of them can't hold up 600 ordinary boards
        ex = pools.setdefault(kind, cf.ThreadPoolExecutor(WORKERS.get(kind, 6)))
        futs.append(ex.submit(one, s))
    of_spec = {}
    for k, e in led.items():
        of_spec.setdefault(e['spec'], set()).add(k)
    saved = time.time()
    if True:
        for fut in cf.as_completed(futs):
            if time.time() - saved > 60:  # a stopped run keeps what it read
                save(LEDGER, led)
                save(COVER, cov)
                saved = time.time()
            s, r, *sec = fut.result()
            if r == 'time':
                skipped += 1
                continue
            if isinstance(r, Exception):
                cov[s] = {**{k: v for k, v in cov.get(s, {}).items() if k == 'last_full'}, 'date': DAY, 'full': False, 'read': 0, 'total': None,
                          'note': ('refuses automated reading: ' if isinstance(r, B.Blocked) else 'failed: ') + str(r)[:120], 'secs': sec[0]}
                continue
            if '--cached' in sys.argv:  # an old listing under new title rules: it only adds candidates and says nothing about today
                for j in r.jobs:
                    k = pkey(j['url'])
                    if k in led:
                        seen += 1
                    elif not title_verdict(j['title']) and place(j['loc']) != 'no':
                        led[k] = {**new_record(todo[s][0], s, j), 'last': cov.get(s, {}).get('date', '')} | ({'label': j['label']} if j.get('label') else {})
                        new += 1
                continue
            # an empty answer from a board that had jobs is more often an error than a hiring freeze
            empty = not r.jobs and (cov.get(s, {}).get('read') or 0) > 3
            cov[s] = {'date': DAY, 'full': r.full and not empty, 'read': len(r.jobs), 'total': r.total, 'note': 'empty, but it had jobs before' if empty else r.note,
                      'secs': sec[0], 'last_full': DAY if r.full and not empty else cov.get(s, {}).get('last_full', '')}
            # the listing itself, so a change to the title rules can be applied with `read --cached`
            json.dump([{k: v for k, v in j.items() if k in ('title', 'loc', 'date', 'url', 'label')} for j in r.jobs], open(listing(s), 'w'))
            live = set()
            for j in r.jobs:
                k = pkey(j['url'])
                live.add(k)
                e = led.get(k)
                if e is None:
                    if title_verdict(j['title']) or place(j['loc']) == 'no':
                        continue
                    e = led[k] = new_record(todo[s][0], s, j)
                    new += 1
                elif e['t'] != j['title'] and e['by'] != 'prior':
                    e.update(v='ask', why='', by='', h='')
                e.update(last=DAY, gone='', spec=s, t=j['title'], url=j['url'], c=todo[s][0], loc=j['loc'] if place(j['loc']) != 'maybe' or not e['loc'] else e['loc'])
                e['posted'] = e['posted'] or j['date']
                if j.get('label'):
                    e['label'] = j['label']
                seen += 1
                if j.get('about') and len(j['about']) > 1500:
                    j['text'] = j['about']
                if j.get('text'):
                    json.dump({'text': j['text'], 'day': DAY}, open(tcache(k), 'w'))
            json.dump(sorted(live), open(os.path.join(CACHE_DIR, 'live-' + hashlib.sha1(s.encode()).hexdigest() + '.json'), 'w'))
            if cov[s]['full']:
                for k in of_spec.get(s, ()):
                    if k not in live and not led[k]['gone'] and board_of(led[k]['url']).lower() in ('', s.lower()):
                        led[k]['gone'] = DAY
    save(LEDGER, led)
    save(COVER, cov)
    print(f'{len(order) - skipped} boards read in {time.time() - t0:.0f}s ({skipped} left: run again with --resume); {new} new candidates, {seen} seen live, {len(led)} in the ledger')
    cmd_report()


def cmd_report():
    cov, led, sp = load(COVER, {}), load(LEDGER, {}), specs()
    full = [s for s in sp if cov.get(s, {}).get('full')]
    bad = {s: cov.get(s, {}).get('note', 'not read yet') for s in sp if s not in full}
    n = lambda f: sum(1 for e in led.values() if not e['gone'] and f(e))
    print(f'coverage: {len(full)} of {len(sp)} boards read in full ({sum(cov[s]["read"] for s in full)} postings); {len(bad)} not')
    print(f'live candidates: {n(lambda e: True)}; yes {n(lambda e: e["v"] == "yes")}, no {n(lambda e: e["v"] == "no")}, waiting {n(lambda e: e["v"] == "ask")}')
    for s, w in list(sorted(bad.items()))[:int(os.environ.get('SHOW', 25))]:
        print(f'  {", ".join(sp[s])[:50]} | {s} | {w[:110]}')


def text_of(e):
    """(text, extra facts) for a posting, from its board's API or its public page. None if it couldn't be read."""
    import jobs
    p = jobs.posting(e['url']) if e['spec'].split(':')[0] in ('wd', 'oracle', 'sr', 'gh', 'lever', 'levereu', 'ashby') else 'noapi'
    if isinstance(p, dict):
        m = re.search(r'(?:endDate|ends)=(\d{4}-\d{2}-\d{2})', p['dates'])
        s = re.search(r'(?:startDate|posted|releasedDate)=(\d{4}-\d{2}-\d{2})', p['dates'])
        return p['text'], {'loc': '; '.join(p['locations']), 'ends': m[1] if m else '', 'posted': s[1] if s else ''}
    if p in ('closed', 'missing'):
        return p, {}
    if p == 'failed':
        return None, {}
    host, sub = norm_url(e['url']).split('/')[0], e['spec'].partition(':')[2]
    kind = e['spec'].split(':')[0]
    try:
        if kind == 'eightfold':
            h, dom = sub.split('/')
            i = re.search(r'/job/(\d+)', e['url'])[1]
            B.pace('eightfold')
            try:
                d = (B.jget(f'https://{h}/api/pcsx/position_details?position_id={i}&domain={dom}&hl=en', tries=3) or {}).get('data') or {}
            except B.Failed:
                d = B.jget(f'https://{h}/api/apply/v2/jobs/{i}?domain={dom}', tries=3) or {}
            t = B.text(d.get('jobDescription') or d.get('job_description') or '')
            return (t, {'loc': '; '.join(d.get('locations') or [])}) if t else (None, {})
        if kind == 'wk':
            d = B.jget(f'https://apply.workable.com/api/v2/accounts/{sub}/jobs/{e["url"].rstrip("/").split("/")[-1]}', tries=3)
            return (B.text(' '.join(d.get(k) or '' for k in ('description', 'requirements'))), {}) if d else ('missing', {})
        if kind == 'bamboo':
            d = ((B.jget(f'https://{sub}.bamboohr.com/careers/{e["url"].split("/")[-1]}/detail', tries=3) or {}).get('result') or {}).get('jobOpening') or {}
            return (B.text(d.get('description')), {'posted': B.day(d.get('datePosted'))}) if d else ('missing', {})
        if kind == 'rip':
            d = B.jget(f'https://api.rippling.com/platform/api/ats/v1/board/{sub}/jobs/{pkey(e["url"])}', tries=3)
            x = (d or {}).get('description')
            return (B.text(' '.join(map(str, x.values())) if isinstance(x, dict) else x), {'loc': '; '.join(d.get('workLocations') or []), 'posted': B.day(d.get('createdOn'))}) if d else ('missing', {})
        p = B.page_posting(e['url'])
    except B.Failed:
        return None, {}
    if p == 'missing':
        return 'missing', {}
    return (p['text'], {'loc': '; '.join(p['locations']), 'ends': p['ends'], 'posted': p['date']}) if p else (None, {})


def settle(e, k, t):
    if e['h'] in ('title', 'eligibility') and e['v'] == 'no':  # settled by its title, place or label; read() reopens it if the title changes
        return
    h = req_hash(e['t'], t)
    if e['h'] == h and e['v'] != 'ask':
        return
    old = (e['v'], e['by'])
    v, why = rule(e['t'], t, e.get('label', ''), place(e['loc']))
    if old == ('yes', 'prior') and v == 'yes':
        e.update(h=h)
        return
    if e.get('prior') and v == 'no' and not re.match(r'asks [4-9]|asks 1\d|needs US', why):
        v, why = 'ask', ''  # an earlier run read it and counted it, so wording alone doesn't overturn that
    e.update(v=v, why=why, by='rule' if v != 'ask' else '', h=h)
    if NOSPONSOR.search(t):
        e['nospon'] = True
    m = DEADLINE.search(t)
    if m and not e.get('ends'):
        e['dl_text'] = m[0][:140]


def answered(spec, cov={}):
    """False for a board that refused or failed today: its posting pages would refuse too."""
    cov = cov or cov.update(load(COVER, {})) or cov
    return bool((cov.get(spec) or {'read': 1}).get('read'))


REFRESH = {'yes': 7, 'ask': 7, 'no': 30}  # days before a saved description is fetched again, so an edited posting is noticed


def stale(k, e):
    """True when a posting's description isn't saved, or was saved too long ago for its verdict."""
    try:
        return time.time() - os.path.getmtime(tcache(k)) > REFRESH[e['v']] * 86400
    except OSError:
        return True


def cmd_texts():
    led = load(LEDGER, {})
    if '--rejudge' in sys.argv:  # the rules changed: decide again everything a rule decided, and leave the agents' verdicts
        for k, e in led.items():
            if e['by'] == 'rule':
                if e['h'] in ('title', 'eligibility') or os.path.exists(tcache(k)):
                    e.update(v='ask', why='', by='', h='')
                else:
                    e['h'] = ''  # nothing to judge from yet: the verdict stands until its description is read again
        for k, e in led.items():  # no verdict, an agent's or an earlier run's, outranks the eligibility rule
            if e['v'] == 'yes' and not e['gone']:
                m = eligibility(e['t'], (load(tcache(k), None) or {}).get('text', ''))
                if m:
                    e.update(v='no', why=f'needs US citizenship or a clearance: "{m}"', by='rule', h='eligibility')
    t0, budget = time.time(), float(os.environ.get('SWEEP_SECONDS', 540))
    live = {k: e for k, e in led.items() if not e['gone']}
    need = [k for k, e in live.items() if stale(k, e) and e['h'] not in ('title', 'eligibility') and (os.path.exists(tcache(k)) or not e['h'] or e['v'] == 'ask') and place(e['loc']) != 'no'
            and e['spec'] and not (e['spec'] == 'ibm:') and e.get('unread') != DAY and answered(e['spec'])]
    # these boards give every description in one answer, so read the board once instead of posting by posting
    bulk = {}
    for k in need:
        if led[k]['spec'].split(':')[0] in ('gh', 'lever', 'levereu', 'ashby', 'gem', 'pinpoint', 'recruitee', 'comeet', 'amazon', 'google', 'tiktok'):
            bulk.setdefault(led[k]['spec'], set()).add(k)

    def whole(s):
        try:
            for j in B.read(s).jobs:
                k = pkey(j['url'])
                if k in bulk[s] and j.get('text'):
                    json.dump({'text': j['text'], 'day': DAY}, open(tcache(k), 'w'))
        except B.Failed:
            pass
    with cf.ThreadPoolExecutor(10) as ex:
        list(ex.map(whole, bulk))
    need = [k for k in need if stale(k, led[k])]
    need.sort(key=lambda k: hashlib.sha1(k.encode()).hexdigest())  # mixed hosts, so no one site gets a burst

    def one(k):
        if time.time() - t0 > budget:
            return k, 'time', {}
        try:
            return (k, *text_of(led[k]))
        except Exception as err:
            return k, None, {}
    c = {'read': 0, 'gone': 0, 'unreadable': 0, 'left': 0}
    pools, futs, saved = {}, [], time.time()  # one queue per job system, as in cmd_read
    for k in need:
        kind = led[k]['spec'].split(':')[0]
        futs.append(pools.setdefault(kind, cf.ThreadPoolExecutor({'wd': 5, 'oracle': 5, 'sr': 4, 'gh': 4, 'apple': 4, 'wk': 1}.get(kind, 6))).submit(one, k))
    if True:
        for f in cf.as_completed(futs):
            k, t, x = f.result()
            e = led[k]
            if time.time() - saved > 60:
                save(LEDGER, led)
                saved = time.time()
            if t == 'time':
                c['left'] += 1
            elif t in ('closed', 'missing'):
                e['gone'] = DAY
                c['gone'] += 1
            elif not t or len(t) < 80:
                if not os.path.exists(tcache(k)):  # an older copy still stands
                    e['unread'] = DAY
                c['unreadable'] += 1
            else:
                json.dump({'text': t, 'day': DAY}, open(tcache(k), 'w'))
                e.pop('unread', None)
                if x.get('loc'):
                    e['loc'] = x['loc']
                if x.get('ends'):
                    e['ends'] = x['ends']
                if x.get('posted') and (not e['posted'] or e['posted'].startswith('on or')):
                    e['posted'] = x['posted']
                c['read'] += 1
    for k, e in led.items():
        if e['gone']:
            continue
        tv = title_verdict(e['t']) if e['v'] == 'ask' and not e.get('prior') else ''
        if tv:
            e.update(v='no', why=tv, by='rule', h='title')
            continue
        if place(e['loc']) == 'no':
            e.update(v='no', why='outside the US and the Toronto, Vancouver and Quebec areas', by='rule', h='title')
            continue
        if e['spec'] == 'ibm:' and e.get('label') == 'Professional' and not ENTRY.search(e['t']):
            e.update(v='no', why="IBM's own level label is Professional, not Entry Level", by='rule', h='title')
            continue
        d = load(tcache(k), None)
        if d:
            settle(e, k, d['text'])
    save(LEDGER, led)
    print(f'{len(need)} descriptions needed: {c}; {time.time() - t0:.0f}s')
    cmd_report()


def cmd_batches():
    size = int(sys.argv[sys.argv.index('--size') + 1]) if '--size' in sys.argv else 90
    led = load(LEDGER, {})
    tier = {c['name']: c['tier'] for c in load_companies()}
    for d in ('in', 'out'):
        os.makedirs(f'{JUDGE}/{d}', exist_ok=True)
        for f in glob.glob(f'{JUDGE}/{d}/*.json'):
            os.remove(f)
    groups = {}  # the same job posted for several cities is judged once
    for k, e in led.items():
        # a board that refuses scripts would refuse the agents too; its postings wait for a run it answers
        if e['gone'] or e['v'] != 'ask' or not os.path.exists(tcache(k)) and not answered(e['spec']):
            continue
        t = (load(tcache(k), None) or {}).get('text', '')
        ex = excerpt(t) if t else ''
        groups.setdefault((e['c'], e['t'].lower(), hashlib.sha1(ex.encode()).hexdigest() if ex else k), []).append((k, e, ex))
    items = []
    for g in groups.values():
        k, e, ex = g[0]
        items.append({'id': k, 'same': [x[0] for x in g[1:]], 'company': e['c'], 'tier': tier.get(e['c'], 5), 'title': e['t'], 'location': e['loc'][:160], 'url': e['url'],
                      **({'board_label': e['label']} if e.get('label') else {}), **({'lines': ex} if ex else {'lines': None, 'note': 'description not read: open the url'})})
    items.sort(key=lambda x: (x['lines'] is None, x['tier'], x['company'], x['title']))
    n = 0
    for part in ([x for x in items if x['lines']], [x for x in items if not x['lines']]):
        sz = size if part and part[0]['lines'] else 15
        for i in range(0, len(part), sz):
            json.dump(part[i:i + sz], open(f'{JUDGE}/in/{n:03d}.json', 'w'), indent=1, ensure_ascii=False)
            n += 1
    print(f'{sum(len(g) for g in groups.values())} postings waiting, {len(items)} different jobs ({sum(1 for x in items if not x["lines"])} to open) -> {n} batches in timeline/data/judge/in/')


def cmd_verdicts():
    led, n, bad = load(LEDGER, {}), {'yes': 0, 'no': 0}, []
    for f in sorted(glob.glob(f'{JUDGE}/in/*.json')):
        name = os.path.basename(f)
        ans = load(f'{JUDGE}/out/{name}', None)
        got = {a.get('id'): a for a in ans if isinstance(a, dict)} if isinstance(ans, list) else {}
        miss = 0
        for x in json.load(open(f)):
            a = got.get(x['id'])
            if not a or a.get('v') not in ('yes', 'no', 'gone', 'unread') or (a['v'] in ('yes', 'no') and not str(a.get('why') or '').strip()):
                miss += 1
                continue
            for k in [x['id']] + x['same']:
                e = led.get(k)
                if not e:
                    continue
                if a['v'] == 'gone':
                    e['gone'] = DAY
                elif a['v'] == 'unread':
                    e['unread'] = DAY
                else:
                    e.update(v=a['v'], why=str(a['why'])[:240], by=f'agent {DAY}')
                    e.pop('unread', None)
                    if a.get('no_sponsorship'):
                        e['nospon'] = True
                    if re.fullmatch(r'\d{4}-\d{2}-\d{2}', str(a.get('deadline'))):
                        e['ends'] = a['deadline']
                    n[a['v']] += 1
        if miss:
            bad.append(f'{name} ({miss} unanswered)')
    save(LEDGER, led)
    print(f'stored {n}' + (f'; batches to run again: {", ".join(bad)}' if bad else '; every batch answered'))


def cmd_seed():
    """First run only: what earlier runs counted starts as yes and what they ruled out with a quote starts as no."""
    led, n = load(LEDGER, {}), 0
    src = {r['Company']: r['jobs.py spec'] for r in csv.DictReader(open(f'{TIMELINE}/sources.csv'))}
    for f in glob.glob(f'{TIMELINE}/research/*.json'):
        d = load(f, {})
        if d.get('status') != 'open':
            continue
        for p in d.get('postings') or []:
            k = pkey(p.get('url'))
            m = re.search(r'/(\d{7,10})/?$', p.get('url') or '')
            if m and src.get(d['company'], '').startswith('gh:') and not k.startswith('gh:'):
                k = 'gh:' + m[1]
            if p.get('url') and k not in led:
                r = new_record(d['company'], src.get(d['company'], ''), {'title': p['title'], 'loc': p.get('location') or '', 'url': p['url'], 'date': opened_value(p.get('opened'))})
                r.update(v='yes', by='prior', prior=True, why=p.get('level_basis') or p.get('level') or '', level=p.get('level') or '')
                if p.get('no_sponsorship'):
                    r['nospon'] = True
                led[k] = r
                n += 1
    save(LEDGER, led)
    print(f'{n} postings from earlier runs added to the ledger')


if __name__ == '__main__':
    a = sys.argv[1] if len(sys.argv) > 1 else ''
    if a in ('boards', 'campus', 'read', 'texts', 'batches', 'verdicts', 'report', 'seed'):
        globals()['cmd_' + a]()
    elif a == 'apply':
        import sweep_apply
        sweep_apply.main()
    else:
        print(__doc__)
