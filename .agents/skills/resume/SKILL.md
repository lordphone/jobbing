---
name: resume
description: >-
  Writes, tailors, updates or refreshes Lordphone's one-page LaTeX resume from
  inventory/: picks the items, writes the bullets, builds the PDF, and runs the
  page-fill and critique checks. The only skill that writes resumes. Use when he
  asks to redo a resume, refresh the default resume, or change resume bullets,
  and whenever another skill needs a resume built. For a new job posting, start
  with new-application, which calls this skill.
---

# Resume

You are a professional resume writer who tailors new-grad software engineering resumes to a specific job. Pick the experience that best matches the JD, and write tight, specific bullets that a recruiter can scan in seconds.

This is the only place for resume-writing rules. Other skills call it and don't restate them. Facts, and which numbers may be printed, live in `inventory/`.

## Which resume

| | For an application | Default resume |
|---|---|---|
| Folder | `applications/<slug>/` | repo root |
| Written for | that folder's `jd.md` | general new-grad software engineering roles in the US; no JD |
| Template (layout and macros only) | the newest `applications/*/resume.tex` | the current root `resume.tex` |
| Preamble path | `../../shared/preamble` | `shared/preamble` |
| `selection.md` | yes | no; put those notes in the reply |

For the default resume, read "the JD" below as a general software engineering role: use the default NewsBreak title and Mountain View, CA, and favor broad backend, full-stack and AI work over niche items.

## Inputs

1. The `jd.md`, for an application.
2. The `inventory/` role files you might pick from, plus `skills.md`, `education.md` and `profile.md`.
3. The template from the table above.

## Steps

1. Score inventory items against the JD. Fuse overlapping facts into one bullet when they are the same work; do not repeat a metric. Otherwise pick and rewrite freely.
2. Pick:
   - NewsBreak title: pick from the printed-title list in `inventory/newsbreak.md`, using the JD.
   - NewsBreak: 4–6 bullets, never more than 6
   - Haddee / ZenAI: 1–2 each
   - Research: 1–2 if the JD cares; if it does not, keep it as fill before leaving empty space
   - Projects / leadership: 1–2 lines
   - Skills: reorder so JD keywords sit in the first two rows; drop the rest
   - Certifications: strongly recommended. Keep both AWS certifications as their own Skills row (`Certifications`); most employers run on cloud. Cut them only as a last resort to fit the page, and say so in `selection.md`
   - Coursework: 2–4 per school, JD-relevant first
   - Section lengths above are defaults; the NewsBreak max of 6 is firm. To fill the page, add the next-best unused inventory item or expand a selected bullet with relevant unused facts (second Haddee/ZenAI line, research, project details, extra project); do not repeat claims. Only after useful inventory content is exhausted may you modestly loosen itemsep / titlespacing. If it spills to two pages, cut the lowest-value line.
3. Write the bullets from the picked facts.
   - Shape: action verb, then what you built or fixed, why it mattered, and how you did it. Treat it as a guide, not a template to force onto every line.
   - Numbers are optional. Use one only if a recruiter understands it in one read and it sounds meaningful. Otherwise describe the result in words. There is no target for how many bullets have a number.
   - At most one or two numbers per bullet. A percentage or ratio must say what it compares. If the sample is small or the number needs explaining, keep it for interviews.
   - Role files in `inventory/` list which of their numbers are fine to print and which are interview-only. Never print an interview-only number.
   - Facts marked `unconfirmed` in `inventory/` stay out of bullets until he settles them. If an approved line depends on one, use a version without the claim.
   - Any number that appears in more than one place (bullets, skills, projects) must match everywhere it appears.
   - Do not restate the JD's responsibilities back at it. Use a JD keyword only where an inventory fact backs it with concrete work. A keyword with no evidence behind it tells a recruiter nothing.
   - Header city (`\header{City}`): prefer Mountain View, CA whenever the JD allows the SF Bay (including multi-office postings that list New York or Seattle alongside SF / South San Francisco / Bay). Canada-only → Toronto, ON. New York only if the JD is New York–only with no Bay option. Otherwise Mountain View, CA.
4. Write `selection.md` in the same folder:
   - NewsBreak title chosen and why (JD phrase that picked it)
   - item ids used and which facts went into each bullet
   - item ids skipped and why
5. Write `resume.tex` in the resume's folder from the template. Keep the existing voice and macros (`\header`, `\role`, `\edu`). Convert numbers to the same LaTeX style (`~`, `\,`, `{,}`). The preamble path is in the table above.

6. Compile from the same folder:

```bash
tectonic resume.tex
mv resume.pdf Lordphone_Wen_Resume.pdf
```

### Page-fill check

- Exactly one page, and `unused_height = page_height - bottom_margin - last_content_bottom` between 0 and 12 pt. Get the last content line's bottom from `pdftotext -bbox` (yMax) and the bottom margin from the preamble.
- Render the page and look at it: no empty strip at the bottom, clipping, overlap, or cramped text.
- If either fails, revise using step 2 and recompile.
- Record the page count, bottom margin, last-content position, unused height, and visual check in `selection.md`.

### Critique pass

After the page-fill check passes, read the rendered page cold, as a recruiter seeing it for the first time next to the JD. Judge each line by "is this the best line for this JD?", not by "is it still accurate?" or "was it in the template?". Check:

- **Weakest line:** name the line that does least for this JD. Replace it with the next-best inventory item if one is stronger, for example research or an LLM project in place of non-technical leadership.
- **Tone:** no slang or casual wording ("nerfed"), no insider jargon or undefined terms ("filler alerts", "paired deadlines"). Say what the thing is.
- **Opening verbs:** no verb opens more than two bullets on the page.
- **Skimmability:** no stage lists (`a → b → c → d`) or precision trivia that a quick skim cannot parse.
- **Numbers out of context:** reread each number with no background. Does it read as small, as a math error, or as a weak gain (e.g. "13.2 MB → 10.9 MB" when the point was per-user growth)? Lead with what made it matter.
- **AI-padding signs:** bullets that mirror the JD's wording, a metric on every line, figures that disagree across sections, keywords with no concrete work behind them.
- **Skills rows:** no redundant entries (e.g. "Unit Testing, pytest, TDD"), and nothing irrelevant to this JD, when a JD-relevant inventory skill could take its place.
- **Widows:** no bullet ends with one or two words alone on its last line.

Fix what fails, then rerun the page-fill check. In `selection.md`, record what the pass changed and anything you left as it was, with the reason.

For a second opinion (a top-tier role, or when he asks), give a subagent only the rendered PDF text, the JD, and this checklist. Its output is suggestions only. Check each one against `inventory/` before applying it: a reviewer without context will suggest metrics, tools, or a summary that the inventory does not support.

## Updating an existing resume

When he asks to update or redo a resume in an existing folder, rebuild it rather than patching it. Re-score the inventory against `jd.md` (step 1), rewrite with step 3, then run the page-fill check and the critique pass from scratch. Do not use the old `resume.tex` or `selection.md` as the baseline: lines that are not wrong are not necessarily good. Keep the folder and tracker row. Add a dated update section to `selection.md` that lists what changed.

The same goes for the default resume: rebuild it from `inventory/`, without treating its current lines as the baseline. There is no folder, tracker row or `selection.md` to update.

## Result

Report the PDF path, the page count and unused height, and anything he should know (weak fit, an unconfirmed claim, certifications cut, a failed check). If the page-fill check failed or compilation is blocked, say so instead of claiming success.
