---
name: full-search
description: >-
  Runs the job posting search on every company in one pass: tidies timeline/COMPANY_LIST.md,
  reads every company's whole job board by script, has Sonnet agents judge the postings no earlier run judged,
  researches the companies whose boards no script can read, and writes timeline/CHANGES.md. Use for the
  full search, the job posting search on all companies, or a refresh of all companies,
  whether he asks in chat or a scheduled task runs it.
---

# Full search

Every company, every run, no tiering. Scripts read the boards, and agents judge postings. `sweep.py` reads every board it can in full and records each possible job once, with its verdict and reason, in `timeline/data/ledger.json`. A posting is judged again only when its title or requirements change, so runs agree with each other and nothing is lost because one agent skipped it. `timeline/data/coverage.json` says how much of each board was read; only a board read in full can remove a posting.

It may run unattended (scheduled), so don't ask questions or wait for replies. Where the steps below leave a choice, make the sensible call and write it in `timeline/CHANGES.md`.

Which jobs count, and which are shown, is in `inventory/job-rules.md`. The research method, statuses and output format live in `.agents/skills/new-grad-timeline/SKILL.md`. This skill only sets the order.

`TL=.agents/skills/new-grad-timeline/scripts` and `FS=.agents/skills/full-search/scripts`, relative to the repo root.

## Steps

1. **Snapshot.** Run `python3 $FS/changes.py snapshot`. It copies `timeline/status.csv`, `timeline/postings.csv`, `timeline/COMPANY_LIST.md` and `timeline/research/` to `timeline/data/prev/` so the checks and the morning report can compare.
2. **Trackers.** Run `python3 $TL/trackers.py` (about 10 seconds).
3. **Company list.** See "Company list review" below. If you added a company or an override, run `python3 $TL/trackers.py` again (10 seconds) so the new names pick up their tracker postings.
4. **Boards.** Run `python3 $TL/merge.py`, then `python3 $TL/find_reader.py` (looks for a job system behind each company with no board spec), then `python3 $TL/merge.py` again to save what it found. Run nothing else that calls the job boards at the same time: two scripts together get rate-limited.
5. **Sweep.**
   - `python3 $TL/sweep.py boards` collects second boards from every known posting link (Cadence's `Univ_Careers`, Salesforce's `Futureforce_NewGradRoles`). About once a month also run `python3 $TL/sweep.py campus`, which looks for Workday campus sites by their usual names (about 4 minutes).
   - `python3 $TL/sweep.py read` in the background (about 10 minutes; it saves as it goes). If it says boards are left, run it again with `--resume`. A board that refuses automated reading (401/403) stays unread for this run: don't work around it.
   - `python3 $TL/sweep.py texts`, repeated until none are left. It fetches missing descriptions and settles the clear cases by rule.
   - `python3 $TL/sweep.py batches`. If it wrote any, call the Workflow tool with `scriptPath: <repo>/.claude/workflows/judge-postings.js` and `args: {"approval": "<the request that started this run, quoted>", "repo": "<repo>", "batches": [0, 1, ...]}`.
   - `python3 $TL/sweep.py verdicts`. If it names batches with unanswered postings, run the workflow once more on those numbers, then `verdicts` again. Look over a sample of about 20 yes and 20 no verdicts before going on.
   - `python3 $TL/sweep.py apply` writes the results to `timeline/research/`, then `python3 $TL/merge.py`.
6. **Research the rest.** Run `python3 $TL/check_sources.py` (about a minute; it flags doubtful saved boards for the agents), then `python3 $TL/worklist.py --redo --skip-swept`: the companies whose boards need a browser, refuse scripts or were read in part. Read `timeline/data/workflow_args.json`, set `approval` to the request that started this run, quoted, and call the Workflow tool with `scriptPath: <repo>/.claude/workflows/new-grad-research.js` and those contents as `args`.
7. **Check and rerun.** Run `python3 $TL/verify_dropped.py` (it puts back postings dropped as gone that the API shows live), then `python3 $TL/validate.py`. It prints a `worklist.py --redo --names "..."` line for every company whose file is missing, not dated today or breaks the format, including the result's `failed` and `declined` companies. Run that line and the workflow again with `"per_agent": 3` added to the args (a rerun is small; 3 per agent runs them side by side), then `verify_dropped.py` and `validate.py` once more. Do this once; `changes.py` lists any that still fail. That line includes every company whose `evidence` says the browser pane was unavailable: the pane allows fewer tabs than a full run has agents, and the small rerun gets one. The rerun's agents are given `validate.py`'s errors and the snapshot's postings for each company, so they can fix a posting the first pass left out. Then run `python3 $TL/timing.py <run dir> <rerun dir>` with the transcript dirs both Workflow results printed. It saves each company's minutes to `timeline/data/company_minutes.json` for the next run's batches.
8. **Report.** Run `python3 $TL/merge.py`, then `python3 $FS/changes.py`. It writes `timeline/CHANGES.md`: newly open companies, no longer open, postings that are new, split into newly posted, found late (posted before the last run: a miss to look into) and back again, removed (split into gone from the board, still live but no longer counted, and no reason recorded), put back by `verify_dropped.py`, changed (deadline, title, location, posted date) or reposted under a new link, other status changes, company-list edits, and `validate.py`'s remaining errors and format warnings.
9. **Finish.** Run `python3 $FS/recent.py --all --out timeline/APPLY.md`, the full list of open postings he hasn't applied to. Reply with the counts from `changes.py`, how many boards were read in full and which tier 1–3 ones weren't, the newly open companies, the new postings (say how many were newly posted and how many found late), and any removed posting he had applied to or any deadline that moved earlier. Each posting line shows its posted date (when the posting showed one) and its discovered date. End with the table `python3 $FS/recent.py` prints, as it prints it: open postings in every tier he hasn't applied to, in the areas `inventory/job-rules.md` shows, posted (or, with no posted date, discovered) in the last 7 days, plus every posting this run found whatever its posted date, newest discovered first, with the ones this run found marked **new**. If that is more than about 60 rows, show `recent.py --posted --days 3 --max-tier 3` instead and point to `timeline/APPLY.md` for the rest. A posting shared by a parent and its subsidiary is one row. Don't commit.

## Company list review

The list's rule is about how companies hire. A company gets its own entry if it hires under its own name, whoever owns it. An acquisition or merger alone is never a reason to change the list.

Look at:
- `timeline/data/unmatched_tracker_names.txt`: companies with new-grad postings in the GitHub trackers that aren't on the list. Each line is `live roles / roles this cycle / all listings`, then the name, with its newest US software roles under it (`*` live, `!` citizenship-only or cleared per the tracker). It is sorted by live roles, so judge every name with at least one, from the top, until the edit cap; the names with none rarely qualify. A `go.vansh.nyc` link hides the job board: `curl -s -o /dev/null -w '%{redirect_url}' <link>` shows it (Neon's went to Databricks' careers site, so it was an override, not an add). Names already judged are left out (`$TL/skip_tracker_names.json`).
- The last run's `timeline/research/*.json` files, for companies whose `evidence` says they now post only under another name, or have stopped hiring.

Allowed edits:
- **Add** a company that posts US new-grad or entry-level software roles under its own name, in the tier that fits (the tier rules are at the top of the list), under its industry heading. Skip:
  - staffing and IT-contracting agencies (Artech, TSMG, mthree, Jobsbridge);
  - universities;
  - defense contractors whose tracker roles are all cleared or citizenship-only (`!` on every role, or a posting that asks for a clearance: the Fort Meade / Annapolis Junction shops such as GliaCell, Peterson Technologies, Intelliforce). On the list they would only ever be `excluded`. One with an uncleared software role is a normal add;
  - employers with no roles in the places `inventory/job-rules.md` saves (Sainsbury's). A Toronto or Vancouver employer (Sun Life, Intact, Konrad Group) is in scope.
- **Rename** when the company now hires under a new name. Use the list's style: `New Name (formerly Old Name)`. Delete the old `timeline/research/<old-slug>.json`.
- **Merge** only when two entries are the same company, or when the research shows its postings now appear only under the parent's name.
- **Remove** only when the company has shut down or stopped hiring, with evidence from its own site.
- **Move tiers** only when an entry is clearly in the wrong tier.

For each name you skip for good, add its normalized name (`common.norm`) and the reason to `$TL/skip_tracker_names.json`, so the next run doesn't review it again. Leave a name out of that file when it might qualify later.

If an added company's tracker name doesn't match its list name, add the pair to `$TL/overrides.json` (normalized tracker name → exact list name).

After editing, run `python3 $FS/recount.py` to fix the counts. Write one line per edit to `timeline/data/list_notes.md`, overwriting the last run's: what changed and why. `changes.py` puts it in the report.

Keep it to about 20 edits a run. Leave the rest for the next run.

## When it runs unattended

- **Browser approval prompts stall agents.** A site that needs approval can hold an agent for over an hour when nobody answers. The agent eventually gets "denied", marks the company `unknown`, and moves on.
- **Permission prompts stall the whole run.** The scheduled session must be allowed to run Bash, write files and call the Workflow tool without asking.
