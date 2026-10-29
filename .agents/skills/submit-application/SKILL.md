---
name: submit-application
description: >-
  Fills in and submits an online job application (Ashby, Greenhouse, Lever,
  Workday and similar) in the built-in browser, using the application's
  tailored resume, inventory/profile.md, and the answers/ bank. Use when he
  says "apply to X", "submit this application", or pastes an application-form
  URL and wants it filled.
---

# Submit an application

The resume is built first. This skill only fills the form, gets his yes, and submits.

## Before opening the form

1. Find the application in `applications/TRACKER.md` (match as in `update-application`). If there is no folder with a `Lordphone_Wen_Resume.pdf`, run `new-application` first.
2. Read `inventory/profile.md` (contact details, work authorization, the "Application forms" section) and the folder's `jd.md`.

## Fill the form

1. Use Claude in Chrome (load the chrome-browser skill; its `file_upload` tool can attach the resume). Fall back to the built-in browser only if Chrome is not connected. Open the application URL in a new tab. Ashby loads the form a second or two after the page; wait, then `find` / `read_page` to list every field and its options.
2. Fill what the inventory answers, with `form_input`:
   - name, email, phone, LinkedIn, GitHub, location from `profile.md`
   - school, degree, GPA, dates from `inventory/education.md`
   - EEO (gender, race, veteran, disability) from the "Application forms" section of `profile.md`
3. Resume upload: call Chrome's `file_upload` on the Resume file input with the absolute path to `applications/<folder>/Lordphone_Wen_Resume.pdf`. Never click the upload button (it opens a native picker). Pick the Resume field's input, not the "autofill from resume" one, which overwrites fields already filled. In the built-in browser there is no upload tool: ask him to drag the file in.
4. Verify by script before review: read back every text value, the checked radios (via their `label[for=id]`), and the uploaded file name.
5. Written questions: follow `.agents/skills/answers/SKILL.md`. Reuse a saved answer when the wording matches; otherwise write a new one from `answers/stories.md` and inventory. Copy-paste rules from AGENTS.md apply (no semicolons). Never invent a fact; if a story is missing what the question asks (a link, how he checked the work), ask him for it.
6. Anything `profile.md` lists as "not given yet", or any question the inventory does not answer (sponsorship, start date, salary, relocation, "how did you hear"): ask him. Put all open questions in one message. Record each answer in `profile.md` so the next form does not ask again.
7. Never create an account, type a password, or solve a CAPTCHA. If the site needs a sign-in (Workday, Oracle, Avature) or shows a CAPTCHA, ask him to do that step in the browser pane, then continue.

## Submit

1. Before clicking submit, show him every filled field and every written answer in one review message (written answers in `text` blocks). Submit only after he says yes to this form; a yes for an earlier form does not carry over.
2. Click submit, then read the page and confirm the "application submitted" message. If a field errors, fix it and show him what changed before submitting again.
3. Save any new written answer under `answers/questions/<type>.md` and add the company to the story's `used with`.
4. Update the tracker row to `applied` with today's date, as in `update-application`.
