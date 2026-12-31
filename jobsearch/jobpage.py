"""One posting, read through its job system's API."""
import datetime as dt
import html
import json
import re
import urllib.error
import urllib.parse
import urllib.request


def get(url, data=None, timeout=25):
    req = urllib.request.Request(url, data=json.dumps(data).encode() if data is not None else None,
                                 headers={'User-Agent': 'Mozilla/5.0', 'Content-Type': 'application/json',
                                          'Accept': 'application/json'})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return json.loads(r.read())
    except urllib.error.HTTPError as e:
        return {} if e.code in (404, 410) else None  # {} = the board answered "no such posting"
    except Exception:
        return None  # network error, timeout, rate limit, blocked


def text(h):
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', html.unescape(h or ''))))


def ms(t):
    return dt.date.fromtimestamp(t / 1000).isoformat() if t else ''


def wd_unposted(api):
    """True when Workday answers 403 "permission denied" (errorCode S22) for a posting. That is its answer for a req
    that exists but was taken down; an unknown req gets 404 and a live one 200. Without this, 56 of 172 postings
    dropped as gone read as LOOKUP FAILED and could not be confirmed."""
    try:
        urllib.request.urlopen(urllib.request.Request(api, headers={'User-Agent': 'Mozilla/5.0',
                                                                    'Accept': 'application/json'}), timeout=25)
    except urllib.error.HTTPError as e:
        return e.code == 403 and b'S22' in e.read(400)
    except Exception:
        pass
    return False


def posting(url):
    """One posting via its job-board API: dict(title, text, dates, locations); 'closed' if the board returned it
    marked as no longer taking applications (SmartRecruiters active=false, Workday canApply/posted false); 'missing'
    if the board answered without it; 'failed' if the lookup itself failed (says nothing about open/closed); 'noapi'
    if unsupported."""
    u = urllib.parse.urlparse(url)
    t, title, dates, locs, resp, closed = '', '', '', [], {}, False
    m = re.search(r'greenhouse\.io/(?:embed/job_app\?for=)?([\w-]+)/jobs/(\d+)', url)
    if m:
        j = resp = get(f'https://boards-api.greenhouse.io/v1/boards/{m.group(1)}/jobs/{m.group(2)}?content=true')
        j = j or {}
        title, t = j.get('title', ''), text(j.get('content'))
        dates = f"first_published={j.get('first_published')} updated={j.get('updated_at')}"
        locs = [(j.get('location') or {}).get('name', '')] + [o.get('name', '') for o in j.get('offices') or []]
    elif 'myworkdayjobs.com' in u.netloc:
        tenant = u.netloc.split('.')[0].replace('-', '_')  # osv-rubicon's API name is osv_rubicon
        parts = [p for p in u.path.split('/') if p]
        if re.match(r'[a-z]{2}-[A-Z]{2}$', parts[0]):
            parts = parts[1:]
        site, path = parts[0], '/'.join(parts[1:])
        api = f'https://{u.netloc}/wday/cxs/{tenant}/{site}/{path}'
        resp = get(api)
        if resp is None and wd_unposted(api):
            return 'closed'
        j = (resp or {}).get('jobPostingInfo', {})
        title, t = j.get('title', ''), text(j.get('jobDescription'))
        closed = j.get('canApply') is False or j.get('posted') is False
        dates = f"postedOn={j.get('postedOn')} startDate={j.get('startDate')} endDate={j.get('endDate')} timeType={j.get('timeType')}"
        locs = [j.get('location', '')] + list(j.get('additionalLocations') or [])
    elif 'lever.co' in u.netloc:
        slug, jid = [p for p in u.path.split('/') if p][:2]
        api = 'api.eu.lever.co' if '.eu.' in u.netloc else 'api.lever.co'
        j = resp = get(f'https://{api}/v0/postings/{slug}/{jid}')
        j = j or {}
        title = j.get('text', '')
        t = text(j.get('description', '') + ' '.join(x.get('content', '') for x in j.get('lists', [])) + j.get('additional', ''))
        dates = f"createdAt={ms(j.get('createdAt'))}"
        c = j.get('categories') or {}
        locs = list(c.get('allLocations') or []) or [c.get('location', '')]
    elif 'ashbyhq.com' in u.netloc:
        slug, jid = [p for p in u.path.split('/') if p][:2]
        resp = get(f'https://api.ashbyhq.com/posting-api/job-board/{slug}')
        for j in (resp or {}).get('jobs', []):
            if jid in (j.get('jobUrl') or '') or j.get('id') == jid:
                title, t, dates = j['title'], j.get('descriptionPlain', ''), f"publishedAt={j.get('publishedAt')}"
                locs = [j.get('location', '')] + [x.get('location', '') for x in j.get('secondaryLocations') or []]
                if j.get('workplaceType') == 'Remote':  # isRemote is also true for hybrid jobs
                    locs.append('Remote')
    elif 'smartrecruiters.com' in u.netloc:
        cid, jid = [p for p in u.path.split('/') if p][:2]
        jid = jid.split('-')[0]
        j = resp = get(f'https://api.smartrecruiters.com/v1/companies/{cid}/postings/{jid}')
        j = j or {}
        title = j.get('name', '')
        closed = j.get('active') is False
        t = text(' '.join(s.get('text', '') for s in ((j.get('jobAd') or {}).get('sections') or {}).values()))
        dates = f"releasedDate={j.get('releasedDate')}"
        lo = j.get('location') or {}
        locs = [lo.get('fullLocation') or ', '.join(x for x in (lo.get('city'), lo.get('region'), lo.get('country')) if x)]
        if lo.get('remote'):
            locs.append('Remote')
    elif '/hcmUI/CandidateExperience' in url:
        m = re.search(r'/sites/([^/]+)/job/(\d+)', url)
        if not m:  # a job-list link (.../sites/CX_1/jobs), not a posting
            return 'noapi'
        site, jid = m.groups()
        d = resp = get(f'https://{u.netloc}/hcmRestApi/resources/latest/recruitingCEJobRequisitionDetails?expand=all'
                       f'&onlyData=true&finder=ById;Id=%22{jid}%22,siteNumber={site}')
        j = ((d or {}).get('items') or [{}])[0]
        title = j.get('Title', '')
        t = text(''.join(j.get(k) or '' for k in ('ExternalDescriptionStr', 'ExternalQualificationsStr',
                                                  'ExternalResponsibilitiesStr')))
        dates = f"posted={j.get('ExternalPostedStartDate')} ends={j.get('ExternalPostedEndDate')}"
        locs = [j.get('PrimaryLocation', '')] + [x.get('Name', '') for x in j.get('secondaryLocations') or []]
    else:
        return 'noapi'
    if not title:
        return 'failed' if resp is None else 'missing'
    if closed:
        return 'closed'
    return {'title': title, 'text': t, 'dates': dates, 'locations': list(dict.fromkeys(x.strip() for x in locs if x and x.strip()))}
