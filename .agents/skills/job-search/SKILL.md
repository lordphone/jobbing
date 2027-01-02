---
name: job-search
description: >-
  Runs the new job search from start to finish: reads every company's job board by script, has agents sort locations and
  titles, fetches descriptions, has agents read and judge each new posting, and updates jobsearch/LIST.md. Use when he says
  "run the job search", "job search", or asks for new jobs from the new search. "Full search" is a different skill (full-search), an older search kept as a backup.
---

# Job search

One run does every step below and isn't done until the list is updated for the last time (step 6). **The steps overlap:** reading, sorting and
judging go on side by side, and a normal run should give him his list within the hour. The program is `jobsearch/`
(`jobsearch/DESIGN.md` explains it). Run every command from the repository's folder as `python3 -W ignore -m jobsearch <command>`.

**If a script can't read something, an agent reads it in the browser.** This holds for any site, job list or posting, whatever the
reason: it refuses scripts, it is down, or there is no script for it. Only what the browser can't read either (a CAPTCHA, a block
page, a sign-in, a site that is down) is reported as not done. He never opens pages, fixes links or finishes a step himself.

## Options

- **Tiers don't matter to a run:** every company is read, opened and judged the same way.
- **"How much is waiting?"**: run `queue` and answer. Don't start anything.
- **Which judging:** `judging` in `jobsearch/settings.json`. `fit`: the agent answers good, stretch or no
  (`prompts/jobs-fit.md`). `rules`: the older fixed rules (`prompts/jobs.md`). Every job judged under `fit` keeps both answers, so
  switching back costs nothing. Change it only when he asks.
- **Older postings:** there is no date cutoff. Every open posting in his areas gets read, however old. Don't add a cutoff unless he asks.

## Public job lists

`collect` also reads three lists that cover many companies, and `handshake` reads a fourth (`jobsearch/lists.py`). **Only jobs posted in the last 7 days are taken from them** (his rule; companies' own
boards have no cutoff). A repost counts by the day it was reposted; a job without a date is left out, and the board's note counts those. Their jobs are marked "via ..." in the list.
- **Built In**: its entry-level engineering and data jobs.
- **Handshake**: its public postings, without signing in. Each new one is opened once: about 3,000 a day, half an hour. The first run, or one after a week's gap,
  opens the whole week: about 24,000, some 4 hours. It saves every 200 pages (about 2 minutes), so step 2's rounds can take what is there, and if it stops, running
  `handshake` again goes on from there. It gives up after 15 pages in a row that don't load. Jobs shown only to his school aren't there.
- **Handshake, signed in as him** (`school`): an agent pages through its newest full-time jobs, whatever the title, in the built-in browser, where he signed in, with
  normal clicks only (his rule), back to the last read and at most a week. It stops at the first bot check, and his account is never used in another way.
- **newgrad-jobs.com**: the newest 50 jobs per field. These are only leads: step 5 finds the employer's own posting.
- **GitHub new-grad lists**: Simplify, speedyapply and vanshb03.

A company's own board always wins: what it covers is left out, and `summary` counts how many. A job missing from a list is never closed for that; its own page decides.
If a list refuses the script, report it. Don't give it to a browser agent.

## Agents

Sorting and judging hand work out the same way, one **round** at a time per kind:

1. `export <kind> --limit <n>`. It prints `workflow args: {...}`. An empty `batches` list means nothing is waiting: skip to the next step.
2. Call the Workflow tool with `scriptPath: <repo>/.claude/workflows/read-jobs.js` and those args plus
   `approval` (his request, quoted) and `repo`. Leave `model` out: it uses Sonnet.
3. `import --reader sonnet`. It checks every answer and stores the good ones. What an agent skipped goes back in the queue. A posting whose answer was
   refused is held: no agent gets it again until its description changes. `queue` and `summary` count those, and `undescribed` lists them with why.
4. If anything was not returned, export, run and import once more. After that, leave it and report it. A batch that was
   never returned can be handed out again only after 12 hours.

Never write or fix an answer yourself to make it pass.

## Helper sessions

A session's browser holds 9 tabs, and every session has its own browser. So the browser sites are read by this session and `browser_helpers` more
(`jobsearch/settings.json`; he chose 3). With 8 lists or fewer, `sites-to-open` gives them all to this session.

- **Start** one per `helper` line with `start_session`: `user_asked` (this is his standing request), `fresh`, `use_worktree: false`, a Sonnet model, named `sites-1`, `sites-2`...
  Its brief: his request, quoted; the repo and its lists; open `https://example.com` with `preview_start` and leave that tab open; call the Workflow tool with
  `read-sites.js` and `approval`, `repo` and `lists`; if the result names lists in `not_finished`, call it once more with those; then report the result. It runs no `jobsearch` command, edits
  no file, commits nothing and starts no session.
- **Its agents only write files.** This session alone runs `save-sites`, which picks up every session's files, so the database has one writer.
- **Don't run `sites-to-open` again while a helper works:** it rewrites the lists. A helper's first note may only say that its agents have started; it is done when it reports the workflow's result.
- **If one can't start or stops early,** leave its sites for step 5. Nothing is lost: what its agents finished is saved.
- **Archive** each one when it is done and its sites are saved (he asked for that). Handshake signed in is never read by a helper.

## Steps

1. **Start both readers at once.**
   - Scripts: `collect`, in the background, started with `caffeinate -i`. It marks jobs new, still open or closed; a job closes only after two
     full reads without it. Most boards take about 20 minutes together; a few slow systems go on longer in their own lanes. Nothing
     waits for them. Run nothing else that calls job boards meanwhile (`describe` refuses to start until `collect` ends).
   - Handshake: `handshake`, in the background too, a few seconds after `collect` (which must have started), also with `caffeinate -i`. **Nothing waits for it**, `describe` included.
   - Browser: then, `sites-to-open`. It prints the lists for this session and for each helper session ("Helper sessions" below): start the helpers first.
     For this session's lists, open the pane with `preview_start` on `https://example.com` and leave
     that tab open. Then call the Workflow tool with `scriptPath: <repo>/.claude/workflows/read-sites.js` and `approval`, `repo` and `lists` (the
     files printed for this session). It keeps 8 agents going, which is all the tabs a session's browser has. A site gets 30 minutes: then what was read is kept,
     nothing is closed, and `summary` names it. An agent that hangs is given up after 75 minutes and another takes over its list without the site it was stuck on. The script can't
     stop a hung agent, which keeps its tab: if the result names any in `hung`, stop that workflow's task before the next one. Lists in `not_finished` were left for lack of tabs: run them again.
2. **Sort and judge while they read.** Every 10 minutes or so until the boards and the browser are done (and every half hour while only Handshake is left), and once more after: `save-sites`, then a round of `places`
   (`--limit 500000`), a round of `titles` (`--limit 500000`) and a round of `jobs` (a limit that covers everything waiting). Places first: a title is
   sorted only when the place could suit him. Agents sort every title; keywords turn none down. Don't stop to ask about cost.
   `save-sites` prints any file it couldn't use: have an agent redo that site.
3. **When `collect` ends:** `sites-to-open --failed` lists the boards a script just couldn't read. Give them to `read-sites.js` once the first call is done
   (two at once would run out of tabs). Start `describe` in the background: it opens every listed job's page to see that it is still open, and
   fetches new descriptions. Another round of `jobs` follows it.
4. **Give him the list** with `publish` as soon as the quick boards, the browser sites and their jobs are through, or after an hour, whichever is first. Tell him
   in a line what is still being read. If it says `Held`, too many jobs would vanish at once: find out why with `report` and tell him. Don't
   use `--force` on your own.
5. **Finish the rest.** When the browser agents are done, here and in every helper, `save-sites --unfinished` and archive the helpers. `sites-to-open` then
   lists the sites a helper never got to, if any: read those here. Then Handshake signed in: `school` prints where to stop; one Sonnet
   agent with `jobsearch/prompts/school.md` and that; then `school <that agent's log>` copies the jobs, with `--problem blocked --why "..."` if it was stopped. If it met a sign-in page, ask him to
   sign in again. A bot check goes in the reply with the companies that blocked us, and nothing else of Handshake is opened signed in this run. `to-open` lists postings only a browser can open: one Sonnet agent per
   file (at most 3 at a time) with `jobsearch/prompts/pages.md`, then `pages <their logs>`. At most one agent per site, about one page a minute, and stop
   that site at its first refusal or CAPTCHA; the next run tries it again. `leads` lists newgrad-jobs.com jobs that passed the title and place
   checks: one Sonnet agent per file (at most 3 at a time) with `jobsearch/prompts/leads.md`, then `found <their files>` and `describe`. Then a last round of `places`, `titles` and `jobs`.
6. **Compare with his applications, then update the list again.** `applied-to-check` lists the jobs that look like ones in his tracker under another
   link: one Sonnet agent per file with `jobsearch/prompts/applied.md`, then `compared <their files>`. Each pair is asked about once. Then `publish`. If Handshake is still going, tell him it is, and when it ends do one more `describe` (it skips Handshake's pages while `handshake`
   runs), a round of `places`, `titles` and `jobs`, and `publish`.
7. **Check.** `summary`, then `health`. A command that failed is fixed or reported, never left out of the reply.

If a run is interrupted, start again at the step that didn't finish. Every step picks up what is left, and nothing is read twice.
For the browser sites, that is `sites-to-open` again, without a new `collect`.

## Reply

Short and plain:
- how many new jobs are on the list, and the new good fits as the table from `jobsearch/LIST.md` (Posted, Discovered, Company, Role, Tier,
  Location, Deadline, Why), at most 20 rows, with a link to the list for the rest;
- how many jobs closed;
- the jobs left out because an agent found he had applied under another link, each with the application it matched;
- **every company that blocked us, always, by name**, with the reason and a link to its careers page, so he can search it himself.
  `summary` lists them. Then, separately, the companies whose site was down, those read only partly, and those whose list was read but not some job pages;
- what else failed or is left: postings not read, any `FAIL` in `health`.

Don't commit.
