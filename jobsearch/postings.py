"""What a posting's title, place, link and words say, and which boards there are. No network but `text_of`."""
import csv
import hashlib
import json
import os
import re

from . import boardread as B, jobpage, paths
from .common import HOME, is_us, norm, norm_url, url_id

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


ELIG = re.compile(r'citizen|clearance|u\.?s\.? person|\bitar\b|green card|permanent resident|export control', re.I)


def req_hash(title, t):
    y = sorted({(n, p) for n, p, _ in years_asked(t)})
    return hashlib.sha1(json.dumps([title.lower(), y, bool(LABEL.search(t)), bool(eligibility(title, t)), bool(re.search(r'ph\.?d', t, re.I))]).encode()).hexdigest()[:12]


def text_of(e):
    """(text, extra facts) for a posting, from its board's API or its public page. None if it couldn't be read."""
    p = jobpage.posting(e['url']) if e['spec'].split(':')[0] in ('wd', 'oracle', 'sr', 'gh', 'lever', 'levereu', 'ashby') else 'noapi'
    if isinstance(p, dict):
        m = re.search(r'(?:endDate|ends)=(\d{4}-\d{2}-\d{2})', p['dates'])
        s = re.search(r'(?:startDate|posted|releasedDate)=(\d{4}-\d{2}-\d{2})', p['dates'])
        return p['text'], {'loc': '; '.join(p['locations']), 'ends': m[1] if m else '', 'posted': s[1] if s else ''}
    if p in ('closed', 'missing'):
        return p, {}
    if p == 'failed':
        return None, {}
    sub = e['spec'].partition(':')[2]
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


def specs():
    """{spec: [company, ...]} for every company with a reader, second boards included."""
    out = {}
    with open(os.path.join(paths.COMPANIES, 'sources.csv')) as f:
        for r in csv.DictReader(f):
            sp = r['jobs.py spec']
            if sp and sp.split(':')[0] in B.READERS:
                out.setdefault(sp, []).append(r['Company'])
    with open(os.path.join(paths.COMPANIES, 'extra_boards.json')) as f:
        for sp, cs in json.load(f).items():
            out.setdefault(sp, cs)
    return out


def owner(spec, cs):
    """Which company a shared board's postings belong to (Salesforce's board also carries Slack and Tableau)."""
    key = re.sub(r'[^a-z0-9]', '', spec.partition(':')[2].lower())
    hit = [c for c in cs if re.sub(r'[^a-z0-9]', '', norm(re.sub(r'\(.*?\)|/.*', '', c)))[:9] in key]
    return min(hit or cs, key=lambda c: (cs.index(c)))
