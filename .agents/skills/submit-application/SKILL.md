---
name: submit-application
description: >-
  Fills in and submits an online job application (Ashby, Greenhouse, Lever,
  Workday and similar) in Claude in Chrome, using the application's
  tailored resume, inventory/profile.md, and the answers/ bank. Use when he
  says "apply to X", "submit this application", or pastes an application-form
  URL and wants it filled.
---

# Submit an application

The resume is built first. This skill fills the form and submits it. His "apply to X" is the approval to submit; do not stop for a review (his rule, 2026-11-04).

## Before opening the form

1. Find the application in `applications/TRACKER.md` (match as in `update-application`). If there is no folder with a `Lordphone_Wen_Resume.pdf`, run `new-application` first.
   - Already applied to this role? If the posting has a different job ID (a repost under a new req), apply without asking. If it is the same job ID he already applied to, skip it and tell him.
2. Read `inventory/profile.md` (contact details, work authorization, the "Application forms" section) and the folder's `jd.md`.

## Fill the form

1. Use Claude in Chrome (load the chrome-browser skill; its `file_upload` tool can attach the resume). Always use Chrome, never the built-in browser (his rule, 2026-11-05). If Chrome is not connected, stop and ask him to connect the extension, then continue once it is. Open the application URL in a new tab. Ashby loads the form a second or two after the page; wait, then `find` / `read_page` to list every field and its options. On Workday, always choose **Apply Manually**, never "Use My Last Application" or "Autofill with Resume".
2. Fill what the inventory answers, with `form_input`:
   - name, email, phone, LinkedIn, GitHub, location from `profile.md`
   - school, degree, GPA, dates from `inventory/education.md`
   - work history: the roles on that application's resume. Leave China Unicom (`inventory/china-unicom.md`) off unless the form already lists it; then keep it
   - EEO (gender, race, veteran, disability) from the "Application forms" section of `profile.md`
3. Resume upload: call Chrome's `file_upload` on the Resume file input with the absolute path to `applications/<folder>/Lordphone_Wen_Resume.pdf`. Never click the upload button (it opens a native picker). Pick the Resume field's input, not the "autofill from resume" one, which overwrites fields already filled.
4. Verify by script before review: read back every text value, the checked radios (via their `label[for=id]`), and the uploaded file name.
5. Written questions: follow `.agents/skills/answers/SKILL.md`. Reuse a saved answer when the wording matches; otherwise write a new one from `answers/stories.md` and inventory. Copy-paste rules from AGENTS.md apply (no semicolons). Never invent a fact; if a story is missing what the question asks (a link, how he checked the work), ask him for it.
6. Anything `profile.md` lists as "not given yet", or any question the inventory does not answer: ask him. This is the only reason to stop before submitting. Put all open questions in one message. Record each answer in `profile.md` so the next form does not ask again.
7. Never create an account, type a password, or solve a CAPTCHA. If the site needs a sign-in (Workday, Oracle, Avature) or shows a CAPTCHA, ask him to do that step in the browser pane, then continue.

## Submit

1. Once every field is filled and verified, click submit. Do not ask first: his request to apply is the approval. Each form needs its own request; "apply to X" does not cover a different company's form.
2. Read the page and confirm the "application submitted" message. If a field errors, fix it and submit again.
3. Then send him one summary of what was submitted: every filled field and every written answer (written answers in `text` blocks).
4. Save any new written answer under `answers/questions/<type>.md` and add the company to the story's `used with`.
5. Update the tracker row to `applied` with today's date, as in `update-application`.
