# Job rules

The one place that says which jobs count and which are shown to Lordphone. Every skill, agent and script follows this file. When he changes a rule, change it here first, then make the scripts match (see **How it is enforced**). No other file restates these rules.

## Settings

Scripts read this block. `show_areas` can use: New York, Bay Area, Seattle, LA, Austin, Boston, Chicago, Toronto, Vancouver, Quebec, Remote.

```json
{
  "max_required_years": 2,
  "show_areas": ["New York", "Bay Area", "Seattle", "LA", "Austin", "Toronto", "Vancouver", "Quebec", "Remote"]
}
```

## 1. Role

**Counts:** any software or software-adjacent engineering job.
- Software, backend, front-end, full-stack, mobile, platform, infrastructure, cloud, DevOps, SRE, security, data, ML, AI, research, robotics software, embedded software, quant developer.
- Forward-deployed, solutions, sales and implementation engineers for a software product.
- QA, test and test-automation engineers who test software.
- Support, customer and application engineers who work on a software product.
- General programs when software engineering is one of the tracks.

**Doesn't count:**
- Hardware, firmware, electrical, mechanical, chip design or verification, manufacturing and other physical engineering, including QA, test, sales or support jobs for physical products.
- Jobs that aren't engineering: account executives and other quota-only sales, IT help desk, business or data analysts who don't build software, product or project managers, designers.

## 2. Level

One test for every title. "Engineer I", "Engineer II" and plain "Engineer" all go through it. A job counts when **neither** of these rules it out:
- the title or posting names a higher level: III or above, Senior, Staff, Lead, Principal, Manager, Architect, SMTS / LMTS / PMTS. "Member of Technical Staff", MTS and AMTS are not higher levels;
- the duties are senior: leading a team, mentoring engineers, owning an architecture;

**and one** of these is true:
- the title, the posting or the job board calls it entry-level: new grad, early career, entry-level, junior, associate engineer, "Engineer I", campus, university. The years it lists then don't matter;
- the lowest **required** experience is at most `max_required_years`. "2+", "1-3", "2-7" and "master's + 1" pass. "3+" fails. Preferred years are ignored;
- it states no years, and something else shows it is open to juniors: learning or mentored duties, several levels hired including junior, or entry-level pay. With no sign either way, leave it out.

**Internships and co-ops** count when he could realistically get one. They don't when they require returning to school afterward.

**Never:** PhD-only jobs, jobs only for returning interns.

## 3. Graduation date

He finishes his master's in May 2027.
- A job counts if he can apply now as a 2027 grad: "2027" in the title, a graduation window or start date in 2027, or no class year at all.
- "2026" as the class year, or a graduation window that ends in 2026, is a last-cycle leftover and doesn't count.

## 4. Eligibility

He is a Canadian citizen on an F-1 visa, not a U.S. person.
- **Out:** the job **requires** US citizenship, a green card, "U.S. person" / ITAR status, a security clearance, or being able to get one. A title with "TS/SCI", "Poly" or "CTJ" means a clearance.
- **Stays:** a clearance or citizenship that is only preferred, valued or "a plus". So does a posting that says the employer may get an export license instead.
- **Stays:** "no sponsorship". Mark it, don't drop it.

## 5. Location

- **Saved:** every job in the US, the Toronto, Vancouver and Quebec areas, or remote from any of them.
- **Shown:** tables and reports list only the jobs in `show_areas`, unless he asks for more. Everything else stays saved in the search's own data.
- **Last week only** (his rule, 2027-01-01): a list shows only jobs posted within the last 7 days. A job with no posted date is shown only if it was discovered within the last 7 days. This also drops older-posted jobs that `recent` adds because the last run found them.

## 6. Order

Entry-level titles come before untitled roles within the same tier and date, so weaker matches don't bury them.

## 7. When it isn't clear

- A script decides only the clear cases. An agent reads the posting for the rest.
- An agent quotes the words that decided it.
- A posting that can't be read is "unread", never a guess.
- A job an earlier run counted is dropped only when it is gone or a rule here plainly rules it out.

## How it is enforced

There are two searches, and neither uses the other's code or company list. Both read this file.

**The job search** (`jobsearch/`, the one in use):

| Where | What it does |
|---|---|
| `jobsearch/common.py` | reads the settings; the area patterns |
| `jobsearch/prompts/jobs-fit.md` | how agents judge each posting. Change it when a rule here changes |
| `jobsearch/prompts/titles-fit.md`, `places.md` | how agents sort titles and locations |
| `jobsearch/decide.py` | the hard rules no judgment can override: citizenship, clearance, PhD only |
| `python3 -m jobsearch recent` | the tables: areas and order |

After changing a rule: run its tests (`python3 -W ignore -m unittest discover -s jobsearch/tests -t .`). A changed prompt applies to postings read after it.

**The full search** (`full-search`, `new-grad-timeline`, kept as a backup). Its scripts still leave out internships.

| Where | What it does |
|---|---|
| `.agents/skills/new-grad-timeline/scripts/common.py` | reads the settings; the area patterns |
| `.agents/skills/new-grad-timeline/scripts/sweep.py` | title, place, eligibility and years checks on every board |
| `.claude/workflows/judge-postings.js` | agents judge what the scripts can't settle, from this file |
| `.claude/workflows/new-grad-research.js` | agents read the boards scripts can't, from this file |
| `.agents/skills/full-search/scripts/recent.py` | the tables: areas and order |

After changing a rule: add an example to `test_sweep.py` and run it, then `sweep.py read --cached`, `sweep.py texts --rejudge`, `sweep.py batches` and the judge workflow, `sweep.py verdicts`, `sweep.py apply`, `merge.py`.

Rules about filling in and submitting applications (limits, sign-ins, written answers) are not job rules. They stay in `.agents/skills/submit-application/SKILL.md`.
