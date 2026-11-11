---
name: answers
description: >-
  Writes answers to written application questions and preps behavioral
  interviews from the story bank in answers/. Use when the user pastes an
  application question ("why this company", "tell us about a time..."), asks
  for interview prep, or wants a story written up or rehearsed.
---

# Answers

If an answer needs a fact that is not in `inventory/`, add it there first.

Every written answer follows `writing-rules.md` (in this skill's folder). Read it before drafting, and run its self-check on every answer before giving it to him. `references/ai-tells.md` is for that check only, not for drafting.

## How interviews use this

Behavioral interviews ask many questions but reuse the same handful of stories. The interviewer picks a question type (a hard bug, a failure, a conflict), hears one story, then spends most of the time on follow-ups: what exactly *you* did, the numbers, what you tried first, what you would do differently.

So the unit of prep is the **story**, not the answer:

- Know 8–10 stories cold as bullets, not scripts. Scripts sound recited and fall apart on the first follow-up.
- Each story should answer several question types, told from a different angle.
- Prepare the follow-ups. A gap in a story is exactly where an interviewer will push.
- Spoken answers run ~1.5–2 minutes: situation and task in two sentences, most of the time on what you did, a result with a number, one line on what you took from it. Say "I", not "we", for your own part.
- Do not tell the same story twice to one company, across rounds. Check `used with` before an interview loop.

Written application questions are different: the exact wording matters, and they get saved as finished prose.

## Layout

- `answers/stories.md` — the story bank. One section per story: STAR bullets, which question types it answers, likely follow-ups, gaps, and where it has been used.
- `answers/coverage.md` — question type → best stories. Shows which types are strong and which have no story yet.
- `answers/questions/<type>.md` — written answers, one file per question type. Each answer keeps the exact question wording, the company, the date, and who wrote it (his rule, 2026-11-11):
  - `author: him`: his text, unchanged.
  - `author: him, edited by Claude (<what changed>)`: his draft with Claude's fixes.
  - `author: Claude`: written by Claude.

  When you model his voice, use only `author: him` answers. Edited ones are acceptable if the edits were small.

## Workflow

1. **Written question comes in:** find its type in `coverage.md`, check `questions/<type>.md` for an answer to adapt, write it from the story in `stories.md` following `writing-rules.md`, save it under that type, and add the company to the story's `used with`.
2. **Interview coming up:** check `coverage.md` against the role, pick stories per type, rehearse from the STAR bullets, and drill the follow-ups and gaps.
