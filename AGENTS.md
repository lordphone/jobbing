# Agent Instructions

This repo generates one-page LaTeX resumes from an experience bank.

## Source of truth

- `inventory/` is the only source of truth. If Lordphone adds or corrects a fact there, that is the fact.
- `inventory/job-rules.md` is the only place for rules on which jobs count and which to show him. Read it before searching, judging or listing postings, and put any rule change there first.
- Never invent a metric, tool, title, or outcome. New sentences and fusions are fine if every claim maps to inventory facts.

## Standing rules

- One page. Fill it — no obvious empty strip at the bottom. Same layout as `shared/preamble.tex`.
- Output PDF is always `Lordphone_Wen_Resume.pdf`. Keep `resume.tex` as the source.
- `approved` lines are a starting point, not a lock. Rewrite or fuse freely as long as the facts stay real.
- Do not add a skill that is not in `inventory/skills.md`.
- When he asks for a list of postings or companies, give it as the table `python3 -W ignore -m jobsearch recent` prints (Posted, Discovered, Company, Role, Tier, Location, Deadline, with each role linked to its posting), newest first. By default it covers every tier and only the areas and the last-week window `inventory/job-rules.md` shows (drop any row posted earlier, even one the last run added); widen it only when he asks (`--any-location`, `--stretches`, `--days`, `--all`). It shows good fits; tell him how many stretches it says it left out. Only when he asks for the full search's own list, use `.agents/skills/full-search/scripts/recent.py`. Add columns only when the list needs them (e.g. Applied, Outreach).
- When asked for bullet points, put them in copyable `text` code blocks with literal `•` bullets. Keep company/role headings outside the blocks, with a separate block for each role. For copy-paste resume text, also give the company, job title, and location each in its own `text` block above that role's bullets.
- Copy-paste text (for application forms) puts every field in its own `text` block, including names a heading already shows:
  - Work / research: company, job title, location (omit if the resume leaves it blank), dates, then the bullets.
  - Education: school name, degree, dates, then one description block with GPA on the first line and coursework on the second (`GPA: 4.0 / 4.0` / `Selected Coursework: A, B, C`). Do not put "Expected" in the description.
  - Coursework in copy-paste text is not limited to the resume: list every inventory course that could help for the JD, most relevant first.
  - No semicolons in copy-paste text; rewrite with commas or periods. Bullets use the same content as that application's resume.

## Skills

- He pastes a job description, a posting URL, or both → `.agents/skills/new-application/SKILL.md`
- He asks to redo a resume, refresh the default resume, or change resume bullets → `.agents/skills/resume/SKILL.md` (the only place for resume-writing rules)
- He asks to apply / submit an application, or pastes an application-form URL to fill → `.agents/skills/submit-application/SKILL.md`
- He asks to apply to several postings at once (a list, "all of them", every recent posting) → `.agents/skills/apply-batch/SKILL.md`
- He pastes an application email or reports a status or outreach → `.agents/skills/update-application/SKILL.md`
- He asks about new-grad hiring timelines ("is X hiring new grads yet", refreshing `timeline/`) → `.agents/skills/new-grad-timeline/SKILL.md`
- He pastes an application question or asks for interview prep → `.agents/skills/answers/SKILL.md`
- He asks to run the job search ("run the job search", new jobs from the new search) → `.agents/skills/job-search/SKILL.md`
- He asks for the full search (the job posting search on all companies, or refreshing all companies), or a scheduled task runs it → `.agents/skills/full-search/SKILL.md`
