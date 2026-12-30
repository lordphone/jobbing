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

1. **Read the boards.** `collect`, in the background, started with `caffeinate -i` (several hours: every board is read to the end). It marks jobs new,
   still open or closed; a job closes only after two full reads without it. Run nothing else that calls job boards meanwhile.
   **Then the boards no script could read:** `sites-to-open` writes them all as lists. Give each list to one
   Sonnet agent (at most 3 at a time) with `jobsearch/prompts/browser.md`. Save each site it read with `seen <spec> <file>`, adding
   `--full` only when it read every page. For each site it couldn't read: `not-read <spec> blocked|failed "<what it showed>"`.
2. **Sort.** Kind `places` (`--limit 500000`), then kind `titles` (`--limit 500000`). Locations first: a title is sorted only when the place could suit him.
   Agents sort every title; keywords turn none down. Each different title is sorted once, ever.
3. **Get the descriptions.** `describe`, in the background. It opens every listed job's page to see that it is still
   open, then fetches new descriptions. Then `to-open`: if it prints files, give each to one Sonnet agent (at most 3 at a time) with
   `jobsearch/prompts/pages.md`, and save what they opened with `pages <their logs>`. At most one agent per site, about one page
   a minute, and stop that site at its first refusal or CAPTCHA; the next run tries it again.
4. **Read and judge.** `queue`, then kind `jobs` with a `--limit` that covers everything waiting. Don't stop to ask about cost.
5. **Sort the places the postings gave.** Kind `places` again: postings with a vague location now have the place their text names. Usually a few.
6. **Update the list.** `publish`. If it says `Held`, too many jobs would vanish at once: find out why with `report` and tell him. Don't use `--force` on your own.
7. **Check.** `summary`, then `health`. A command that failed is fixed or reported, never left out of the reply.

If a run is interrupted, start again at the step that didn't finish. Every step picks up what is left, and nothing is read twice.

## Reply

Short and plain:
- how many new jobs are on the list, and the new good fits as the table from `jobsearch/LIST.md` (Posted, Discovered, Company, Role, Tier,
  Location, Deadline, Why), at most 20 rows, with a link to the list for the rest;
- how many jobs closed;
- **every company that blocked us, always, by name**, with the reason and a link to its careers page, so he can search it himself.
  `summary` lists them. Then, separately, the companies whose site was down, and those whose list was read but not some job pages;
- what else failed or is left: postings not read, any `FAIL` in `health`.

Don't commit.
