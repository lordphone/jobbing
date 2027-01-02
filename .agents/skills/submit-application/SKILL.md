---
name: submit-application
description: >-
  Fills in and submits an online job application (Ashby, Greenhouse, Lever,
  SmartRecruiters, Workday and similar) in Claude in Chrome, using the
  application's tailored resume, inventory/profile.md, and the answers/ bank.
  Use when he says "apply to X", "submit this application", or pastes an
  application-form URL and wants it filled.
---

# Submit an application

The resume is built first. This skill fills the form and submits it. His request to apply is the approval to submit. A request covers every form it names: one posting, or a list or batch of postings. Do not stop for a review (his rule, 2026-11-04). The one exception is a company that limits applications: warn him and wait for his OK (see **Application limits**).

## Before opening the form

1. Find the application in `applications/TRACKER.md` (match as in `update-application`). If there is no folder with a `Lordphone_Wen_Resume.pdf`, run `new-application` first.
   - Already applied to this role? If the posting has a different job ID (a repost under a new req), apply without asking, unless the company limits applications (see **Application limits**). If it is the same job ID he already applied to, skip it and tell him.
2. Read `inventory/profile.md` (contact details, citizenship, the "Application forms" facts), `inventory/education.md`, and the folder's `jd.md`.

## Application limits: warn him and wait for his OK

His rule, 2026-12-22. Some companies cap applications per cycle or period, or allow one role at a time, so each one uses up a slot. Before opening the form:

1. Look for a limit in the folder's `jd.md`, the live posting, the company's careers or FAQ page, the company's `TRACKER.md` notes, and `jd.md` in its other folders. Examples seen: Mercor 1 per 6 months, Robinhood 3 per 90 days, Coinbase 3 per 6 months, Salesforce 3 per 12 months, Databricks 1 per 30 days, Goldman Sachs 4 per recruiting year. A "please consider at most N" counts as a limit.
2. If there is one, or signs of one you can't pin down, stop and warn him. Give the limit in the company's words and its source, the applications already sent there with dates (from `TRACKER.md`, including rejected ones), how many slots are left, and any other open role there that may be a better use of the slot. Then ask whether to apply.
3. Submit only after he says yes to that role knowing the limit. His original request to apply, or to run a batch, is not that yes. One yes covers one role.
4. If the limit first shows up on the form, stop before submitting, leave the tab open and warn him the same way.
5. Record the limit in the tracker row's notes as `LIMIT: <limit>`.

If you find no limit, go ahead without asking.

## Fill the form

1. Use Claude in Chrome (load the chrome-browser skill). Always use Chrome, never the built-in browser (his rule, 2026-11-05). If Chrome is not connected, stop and ask him to connect the extension. Open the application in a new tab, and touch only tabs you created. Report that tab's ID and title. Close it once the submission is confirmed, unless other agents are working in Chrome at the same time. In that case leave closing to the coordinator, because closing a tab can dissolve the shared tab group (2026-11-11).
   - If a form offers apply-as-guest, use it instead of signing in (his rule, 2026-11-05).
   - On Workday, always choose **Apply Manually**, never "Use My Last Application" or "Autofill with Resume".
   - Wait for the form to load, then `find` / `read_page` to list every field and its options.
2. Fill what the inventory answers, with `form_input`:
   - name, email, phone, LinkedIn, GitHub, location from `profile.md`. Use the Canadian mailing address and Toronto location for Canada-only postings.
   - school, degree, GPA, dates and college from `inventory/education.md`
   - work history: the roles on that application's resume, plus China Unicom (`inventory/china-unicom.md`) unless the work is sensitive. It never goes on the resume (his rules, 2026-11-05 / 11).
     - **Sensitive** means the employer or the role is in defense, military, aerospace or space, intelligence, government (agencies, contractors, national labs), national-security or government-facing cybersecurity, telecom, or critical infrastructure (energy, utilities, water). It also means any posting that mentions export control (ITAR / EAR), "U.S. person", a security clearance, or ties to foreign governments or countries of concern. When it is a close call, treat it as sensitive and leave China Unicom off.
     - Leaving it off is never a false answer.
     - **Government-employment questions** (his rule, 2026-11-12): answer **No** to questions about past work for a government, government agency, government entity or quasi-governmental entity, in the US or abroad. On a form that asks one, leave China Unicom out of the work history.
     - **Required file you don't have** (references list, writing sample and similar; his rule, 2026-11-12): try submitting without it. If the form refuses, skip the posting (report it as skipped with the field's wording) instead of blocking on him.
     - Questions that name **state-owned companies / enterprises**, or ask whether he or his immediate family work for a government, regulator or state-owned company: answer **No** (his rule, 2026-12-20: "always answer no for these questions"; replaces the earlier rule to stop and ask).
   - EEO from the "Application forms" section of `profile.md`
3. Resume upload: call Chrome's `file_upload` on the Resume file input with the absolute path to `applications/<folder>/Lordphone_Wen_Resume.pdf`. Never click the upload button, because it opens a native picker. Pick the Resume field's input, not the "autofill from resume" one, which overwrites fields already filled. A transcript field takes the file `profile.md` names.
4. Answer every other question by the rules in "Answering questions" below.
5. Verify by script before submitting: read back every text value, the checked radios and checkboxes (via their `label[for=id]`), every dropdown, and the uploaded file names.

## Answering questions

Answer every question yourself with your best judgment. Never stop to ask him how to answer (his rule, 2026-11-11). This covers every question, including ones no rule below mentions. Written answers are drafted and submitted too (see **Written questions**).

- **Facts:** take them from `profile.md`, `education.md` and inventory. Work authorization and citizenship are always answered truthfully, never as a US citizen or permanent resident.
- **Screening questions:** answer so he is not disqualified (his rule, 2026-10-29). Can perform essential functions, able to work overtime, legal working age, legally authorized to work without restrictions (TN lets him work any SWE job): Yes.
- **Experience and skill questions:** pick the answer that fits the job's requirements whenever inventory supports it on a fair reading. Coursework, projects and internships count unless the question says "professional" or "full-time". "Years with X" counts from when he started using X, including coursework since Sep 2019 (Python 2+ years: Yes). Never claim experience inventory contradicts (for example Unity or game development, or professional computer vision). In that case answer truthfully and still submit.
- **Agreements and consents:** accept them. This covers arbitration agreements, AI interview note-taker or recording consent, accuracy affirmations, privacy notices, data-processing, biometric and terms checkboxes (his rules, 2026-11-04 / 05 / 11).
- **Being considered for other or future jobs:** always answer No, and leave optional talent-community, job-alert and marketing-email boxes unticked (his rule, 2027-01-01: they fill his inbox). If the form can't be submitted without one, accept it and tell him.
- **Salary:** use the rule in `profile.md`.
  - Hourly range: the 75th percentile rounded to the nearest $1/hr. Annualize at 2,080 hours if the form wants a yearly figure.
  - Total compensation with only a base range posted: the base figure, and say he is open on bonus and equity if the field is free text.
  - No range posted: leave it blank if optional. If free text, write "Open to discussion based on the full compensation package". If numeric-only, use your best market estimate for a new-grad role at that company and location.
- **Written questions: draft them and submit, no stopping (his rule, 2026-12-20, replacing the 2026-11-11 rule that he writes them himself).** This covers every behavioral or free-text answer, required or optional: "why us", "tell us about a project", "describe a time", opinion questions, short essays and required cover letters. Fields that only take a link, and generic "anything else?" or cover-letter boxes left optional, stay blank.
  1. Write each answer following the `answers` skill and its `writing-rules.md`: facts from `inventory/` only, plain prose, no semicolons, a length that fits the limit. Check `answers/questions/<type>.md` for an answer to adapt.
  2. Paste it, verify it, and submit with the rest of the form.
  3. Save it under `answers/questions/<type>.md` with `author: Claude`, and add the company to the story's `used with`. Saved answers record who wrote them: `author: him` (his text, unchanged), `author: him, edited by Claude (<what changed>)`, or `author: Claude`.
  4. Put every answer word for word in a `text` block in the summary to him, so he can see what went out.
- **Optional fields** no rule covers: leave them blank.

## Things only he can do

Stop and tell him only for:
- an application limit he hasn't OK'd for this role (see **Application limits**)
- sign-in or account creation, including any form step that creates an account. Never type a password.
- a CAPTCHA challenge
- a security or verification code (see **Security codes**)
- a take-home or assessment he must complete
- a required file that doesn't exist yet
- a submit or consent click the permission system blocks

Notify him as soon as a blocker appears; don't wait until the end of a batch (his rule, 2026-11-11). Each message has to stand on its own, because he won't scroll back. Restate every pending question and action in full, and have its tab open and ready before asking. Leave the tab open with everything else filled, and name the company, the tab and the exact action.

**Always check, never ask whether he did it** (his rule, 2026-12-22). He often finishes a step (sign-in, code, submit) without saying so. At the start of every turn, and before any message that mentions a waiting step, look at the tab and search Gmail for a confirmation yourself. If it is done, carry on right away. Never ask "have you signed in?".

## Security codes

Some forms email him a code to confirm he's human. Greenhouse sends an 8-character one. As soon as the form asks for it:
1. Search his Gmail for the newest code for that company. For Greenhouse, the subject is "Security code for your application to <company>".
2. Paste the code to him in a `text` block, with the tab title.
3. After he enters it and submits, check the tab and confirm the result.

Never type the code into the form yourself. It is a human-verification check (his rule for fetching, 2026-11-11).

## Submit

1. Once every field is filled and verified, click submit. Always submit (his rule, 2026-11-11). Do not ask first, unless the company limits applications and he hasn't OK'd this role (see **Application limits**).
2. If the permission system blocks the submit or a consent click, do not try another route. Leave the form filled and the tab open, and notify him right away with the tab and the action. The coordinator, or he, clicks it.
3. Read the page and confirm the "application submitted" message. If a field errors, fix it and submit again.
4. Then send him one summary of what was submitted: every filled field and every written answer (written answers in `text` blocks).
5. Update the tracker row to `applied` with today's date, as in `update-application`. When several applications run in parallel, write the row to the folder's `tracker_row.md` instead and let the coordinator sync `TRACKER.md`.

## Site notes

- **Ashby:** the form is the posting URL plus `/application`. The page has an invisible reCAPTCHA that usually never shows a challenge.
- **Greenhouse behind a company page** (careerpuck, esri.com, sofi.com, fanduel.careers, newrocket.com and similar): the company page often embeds the form in a cross-origin iframe. Open `https://job-boards.greenhouse.io/embed/job_app?for=<board>&token=<job id>` directly.
- **SmartRecruiters:** use guest Easy Apply. Typeahead fields (title, company, location, institution) only keep a value after you click a suggestion. Month pickers open on the current year.
- **Shadow-DOM file inputs** (SmartRecruiters and others), where `file_upload` can't reach the input:
  1. add a temporary light-DOM `<input type=file>` with JavaScript
  2. `file_upload` to it
  3. copy its `files` into the real input with a DataTransfer and dispatch `change` / `input`
  4. remove the temporary input and confirm the form shows the file

  Never start a local web server for this.
- **Sign-in portals** need his account first: Workday, iCIMS (including AMD, Planview and Schwab), Oracle Cloud (Fortinet), Avature (Intuit, Synopsys) and SAP SuccessFactors (Scotiabank). Each company is a separate account.
