---
name: job-search
description: >-
  Runs the new job search from start to finish: reads every company's job board by script, has agents sort locations and
  titles, fetches descriptions, has agents read and judge each new posting, and updates jobsearch/LIST.md. Use when he says
  "run the job search", "job search", or asks for new jobs from the new search. "Full search" is a different skill (full-search).
---

# Job search

One run does every step below, in order, and isn't done until the list is updated (step 6). The program is `jobsearch/`
(`jobsearch/DESIGN.md` explains it). Run every command from the repository's folder as `python3 -W ignore -m jobsearch <command>`.

He never opens pages, fixes links or finishes a step himself. What a script can't do goes to an agent; what an agent can't do is
reported as not done.

## Options

- **"Top tier only"** or "tiers 1-3": add `--tier 1-3` to `collect` in step 1. The other steps are the same.
- **"How much is waiting?"**: run `queue` and answer. Don't start anything.
- **Which judging:** `judging` in `jobsearch/settings.json`. `fit`: the agent answers good, stretch or no
  (`prompts/jobs-fit.md`). `rules`: the older fixed rules (`prompts/jobs.md`). Every job judged under `fit` keeps both answers, so
  switching back costs nothing. Change it only when he asks.
- **Older postings:** agents read postings from `since` in the same file onward. Go further back only when he asks, after telling him the size.

## Cost

Agents cost him tokens; scripts don't. After step 3, `queue` shows how many postings are waiting and the estimate. Up to
**500 postings** in a run: go on. More than that: tell him the number and the estimate and ask first. If nobody can answer
(a scheduled run), read the first 500, which are the best companies and newest postings, and say how many are left.

## Agents

Steps 2 and 4 hand work out the same way:

1. `export <kind> --limit <n>`. It prints `workflow args: {...}`. An empty `batches` list means nothing is waiting: skip to the next step.
2. Call the Workflow tool with `scriptPath: <repo>/.claude/workflows/read-jobs.js` and those args plus
   `approval` (his request, quoted) and `repo`. Leave `model` out: it uses Sonnet.
3. `import --reader sonnet`. It checks every answer, stores the good ones and puts the rest back in the queue.
4. If anything was refused or not returned, export, run and import once more. After that, leave it and report it. A batch that was
   never returned can be handed out again only after 12 hours.

Never write or fix an answer yourself to make it pass.

## Steps

1. **Read the boards.** `collect --seconds 7200`, in the background (up to 90 minutes; the Mac must stay awake). It marks jobs new,
   still open or closed; a job closes only after two full reads without it. Run nothing else that calls job boards meanwhile.
2. **Sort.** Kind `places` (`--limit 6000`), then kind `titles` (`--limit 4000`). Locations first: a title is sorted only when the place could suit him.
3. **Get the descriptions.** `describe --seconds 3600`, in the background. It opens every listed job's page to see that it is still
   open, then fetches new descriptions. Then `to-open --limit 80`: if it prints files, give each to one Sonnet agent (at most 3 at a time) with
   `jobsearch/prompts/pages.md`, and save what they opened with `pages <their logs>`. At most one agent per site, about one page
   a minute, and stop that site at its first refusal or CAPTCHA. IBM and Tesla have blocked us: leave them out unless he asks.
4. **Read and judge.** `queue`, check the cost rule above, then kind `jobs`.
5. **Sort the places the postings gave.** Kind `places` again: postings with a vague location now have the place their text names. Usually a few.
6. **Update the list.** `publish`. If it says `Held`, too many jobs would vanish at once: find out why with `report` and tell him. Don't use `--force` on your own.
7. **Check.** `summary`, then `health`. A command that failed is fixed or reported, never left out of the reply.

If a run is interrupted, start again at the step that didn't finish. Every step picks up what is left, and nothing is read twice.

## Reply

Short and plain:
- how many new jobs are on the list, and the new good fits as the table from `jobsearch/LIST.md` (Posted, Discovered, Company, Role, Tier,
  Location, Deadline, Why), at most 20 rows, with a link to the list for the rest;
- how many jobs closed;
- what failed or is left: boards not read (name tier 1-3), postings not read, any `FAIL` in `health`.

Don't commit.
