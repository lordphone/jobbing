# Job search: design

Finds software jobs Lordphone can apply to, says why each one is or isn't on the list, and measures whether it works.
It is built beside the old search (`.agents/skills/new-grad-timeline`, `full-search`) and replaces nothing until he says so.

## Principles

1. **Two ways of judging, one reading.** An agent reads a description once, saves facts with quotes, and says whether he could
   realistically get the job. `judging` in `settings.json` picks what decides: `fit` (the agent's answer, except that a required
   clearance, citizenship or PhD always rules a job out) or `rules` (the fixed rules in `inventory/job-rules.md` applied to the same facts).
   Every job keeps both answers, so switching costs no agents. A changed `fit` prompt applies only to postings read after it.
2. **A failure never changes what is known.** Not reading something is recorded as not reading it: never as "closed" or "no".
3. **Nothing is rejected silently.** Every verdict has a reason, and dropped titles are sampled so misses can be counted.
4. **History is only added to.** The `events` table refuses updates and deletes.
5. **"Working" is a number.** `health` compares each measure with a target; no data is reported as no data, never as a pass.

## Flow

| Step | Command | Who | Uses Claude |
|---|---|---|---|
| Read boards, drop the plainly irrelevant | `collect` | script | no |
| Read public lists of many companies' jobs | `collect`, and `handshake` for that one (`lists.py`) | script | no |
| Find the employer's posting for newgrad-jobs.com jobs | `leads`, `found` | agents | yes |
| Read job lists no script can | `sites-to-open`, workflow `read-sites.js` (8 browser agents), `save-sites` | agents | yes |
| Sort locations, then titles | `export places` / `titles`, workflow `read-jobs.js`, `import` | agents | yes |
| Fetch descriptions, reopen listed jobs | `describe` | script | no |
| Read and judge postings | `export jobs`, workflow, `import` | agents | yes |
| Decide and write the list | `publish` | script | no |
| Report and measure | `summary`, `report`, `health`, `why <url>` | script | no |

The steps overlap. Commands that visit job boards (`collect`, `describe`) never run together, except `handshake`, which has a lane of its own because its first read takes hours, and saves every 200 pages; the short ones that hand out and save
work run beside them, one after another. Eightfold boards are read from their sitemap, one file with every open job, and pages are
opened only for new ones (`eightfold.py`). The skill `.agents/skills/job-search` runs all of it. Agents read every open posting, however old, in his areas or
with an unclear location. (`since` and `undated_since` in `settings.json` can set a first day; neither is set.)

## Data (`jobsearch/var/jobs.db`, SQLite, not in git; a dated copy is kept for the last 7 days with a run)

| Table | Holds |
|---|---|
| `runs` | every run: command, start, end, outcome, statistics |
| `events` | append-only history: board reads, jobs found / closed / reopened / edited, facts, labels, decisions that changed |
| `boards` | each board's last good read, failures in a row, when to try again |
| `jobs` | one row per posting |
| `descriptions` | full text, stored once per distinct text; kept so a better model can read it again |
| `facts` | what a reader found, with quotes, reader and prompt version; never overwritten |
| `titles` | verdict per distinct doubtful title |
| `places` | where each distinct location text is: in, out or unknown, and which areas. Until an agent has sorted a text, the script's patterns stand in |
| `dropped` | postings the title or place rules turned away; one comes back when a new filter or an agent's answer lets it through |
| `labels` | his own judgment of a posting: the answer key |
| `decisions` | the current decision per job, and what the fixed rules would say |

## When something fails

| What | Response |
|---|---|
| A posting's page words it differently from the board's list | each source is compared only with what it said before; a much shorter text never replaces the full one |
| Posting edited while an agent reads it | the answer is refused and the new text is read |
| Page or board doesn't load | second, slower try at the end of the run; then the browser. The next run tries it again. Known jobs stay, with the date last seen |
| A shared job system throttles | a circuit breaker stops that system for this run; other systems go on |
| The company list has the wrong careers page | the agent finds the right one and it is used from then on (`var/pages.json`) |
| A job has no link of its own | it is saved with its page's link and its name |
| Handshake's read stops partway | what it saved stays, and the next `handshake` goes on from there |
| Script can't read or is refused | an agent reads it in the browser: `sites-to-open` for job lists, `to-open` for postings |
| Browser is stopped too (CAPTCHA, block page, sign-in) | stop; it is listed under "needs you". Never worked around |
| Board suddenly far smaller | `suspicious`: nothing closes until a second read at least 6 h later agrees |
| Job missing from a board | closed only after two full reads in a row without it |
| Job missing from a public list | nothing: a list shows only part of what is open. The posting's own page closes it (`describe`) |
| A public list and a company's own board show the same job | the company's board wins; the list's copy is left out, or closed if it came first |
| Agent skips a job, or its quote isn't in the posting | the answer is refused and the job stays unread |
| Crash or sleep | every board commits on its own; the next run marks the dead run `crashed` and goes on |
| List would lose over 20% of its jobs | `publish` stops and says why; `--force` publishes |

## Is it working? (`health`)

| Measure | Target |
|---|---|
| Boards read in the last 2 days, whatever the tier | 95% |
| Jobs with a description | 100%; `undescribed` names the rest and why |
| Agent answers accepted (complete, quotes real) | 97% |
| Two readers reach the same decision | 90% |
| Found among jobs he labelled good | 95% |
| Listed jobs he agrees with | 85% |
| Open jobs on the public new-grad lists that we also have | 90% |
| Days from posting to discovery (median) | 1 |

`drops` shows sampled title drops and `judge-drop` records whether each was right; `label` and `sheet` build the answer key.

Small samples are shown with their 95% range.
