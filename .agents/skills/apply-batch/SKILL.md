---
name: apply-batch
description: >-
  Applies to many postings in one run: builds the list from recent.py,
  tailors every resume in parallel, then fills and submits the forms with at
  most 5 application tabs open at once, keeping applications/QUEUE.md current and notifying him the
  moment anything needs him. Use when he asks to apply to a list, "all of
  them", every recent posting, or several postings at once.
---

# Apply in batches

This skill coordinates. `new-application` builds each resume and `submit-application` fills each form. Follow both of those skills for everything they cover. This skill only sets the order, the parallel rules and the reporting.

`AB=.agents/skills/apply-batch/scripts`, run from the repo root.

## 1. Build the queue

Run `python3 $AB/queue.py targets --exclude "<companies he ruled out>" -- <recent.py args>`.
- It reads the `recent.py` table, drops excluded companies and anything already in `TRACKER.md`, labels each posting by application system, and numbers the postings: deadline first, then tier.
- Postings he can't legally hold go to `skipped` with the reason, using `queue.py set ID skipped "<reason>"`. Examples: ITAR or US-person-only roles (he is a Canadian citizen), and clearance-required roles.
- Reply with the counts, what was excluded and why, and the "Sign in first" list from `applications/QUEUE.md`. He can sign in to those portals while the resumes build.

## 2. Build resumes in parallel

- Split the `new` entries into batches of about 5 postings, keeping the same company in one batch. Start one background agent per batch.
- Each agent follows `new-application` steps 1–7 and 9, with these changes, because other agents run at the same time:
  - **Tracker:** don't edit `TRACKER.md` and don't commit. Write the row you would have added to `applications/<slug>/tracker_row.md` (status `draft`).
  - **Fetching JDs:** don't use a browser, because the form agents own Chrome. Use `.agents/skills/new-grad-timeline/scripts/jobs.py detail <url>`, the ATS JSON APIs, then curl or WebFetch.
  - **Dead postings:** if a posting is filled, gone, a shell, or blocked by a bot check, skip it and report why.
  - **Shared files:** keep any helper scripts in your own scratch folder, not a shared one.
- As each resume agent reports back, run `queue.py built`, and mark skipped postings with `queue.py set`.
- Postings whose application system needs a sign-in (Workday, iCIMS, Oracle, Avature) land in `signin`.
- **Check before asking him to sign in** (his rule, 2026-11-12). The ATS label is only a guess: some Workday tenants (Robert Half) take guest applications, and Oracle may need only an email and a code. For each `signin` entry, open the posting in its own Chrome tab and click through Apply / Apply Manually until the page actually demands a sign-in or account. If the form opens without one, move the entry back to `built`. Ask him to sign in only for tabs that really stopped at a sign-in page, and name each by its tab title.

## 3. Fill forms, at most 5 tabs open

- At most 5 application tabs are open at once. This is a rolling limit, not fixed batches (his rule, 2026-12-20, replacing the batch rules of 2026-11-11 and 2026-11-16).
  - Start with `queue.py next 5`: one background form agent per entry, each marked `running`.
  - As soon as a form is submitted or skipped, close its tab (see **Tabs**) and start the next entry with `queue.py next 1`. Don't wait for the other forms.
  - A blocked form (code, CAPTCHA, sign-in, decision) keeps its tab open while it waits on him, so it still counts toward the 5.
- Each form agent follows `submit-application` exactly, and works only in a Chrome tab it created.
- **Always submit.** His request to run the batch is the approval to submit every form, written answers included. Form agents never stop for a review, and you never ask him to say "submit". The only stops are a sign-in, a CAPTCHA, a security code, a take-home or a missing required file.
- Give each agent the folder and form URL, plus anything already known about the form:
  - the form URL when the company page wraps a Greenhouse form
  - a stale tab from an earlier attempt
- **Blank Workday form after sign-in** (seen 2026-12-21: Gartner, Snap, Cadence). The header shows him signed in but the form body is empty. A plain reload often stays blank. Fix it yourself before anything else: open the job posting URL (without `/apply`) in the same tab, click Apply, then Apply Manually. The form then renders. Never make this his step.
- **Prefilled fields are not trusted** (his rule, 2026-12-21). Every form agent prompt says: re-check every field, including ones the portal or an old profile filled or marked "complete" (address, city, phone, LinkedIn, education, majors, dates, work history), and correct anything that differs from inventory. Replace any attached resume with the folder's PDF and report which file ended up attached. Before answering "applied here before?", check TRACKER.md and the portal's own application list.
- When a sign-in portal is ready, it takes the next free slot. That happens when he says he has signed in and left the tab open. Its agent works in that existing tab and never touches the login fields.

## 4. When an agent reports back

- **Submitted:** the agent has set its `tracker_row.md` to applied. Run `queue.py sync`.
- **Blocked:** run `queue.py set ID blocked "<exact action>"` and **notify him in chat right away**. Don't wait for other forms to finish (his rule, 2026-11-11). Name the company, the Chrome tab and the exact action.
  - **Written or behavioral answer:** not a blocker. The form agent drafts it from inventory and submits (`submit-application`, **Written questions**, his rule 2026-12-20). Show him each answer that went out.
  - **Blocked submit or consent click:** try the click yourself once from the main session. That isn't working around the block, because he asked for "always submit". If it's blocked again, ask him to click it.
  - **Sign-in, CAPTCHA, take-home or missing file:** tell him exactly what to do and where.
- After he acts on a blocker, finish that form in its open tab, or start an agent on it in the next free slot.

## 5. Along the way

- After every few submissions, and whenever no form agent is running, run `queue.py sync`, then commit the new application folders, `TRACKER.md`, `queue.json`, `QUEUE.md` and any answers files. Push only if he asks.
- Send one short report:
  - submitted since the last report
  - the full **Needs you** list, all in one place
  - what's next

  Point him to `applications/QUEUE.md` for the full state.
- Keep filling free slots.

## Messages to him (his rule, 2026-11-11)

He reads chat as it arrives and won't scroll back. Every message that needs something from him must stand on its own:
- **Repeat everything pending.** List every pending item in full, every time. Never write "see above" or "the question from earlier". A written question appears word for word in a `text` block, with its limit and guidance, in every message that mentions it. A sign-in names the portal and the tab title.
- **Have the tab ready first.** Before asking him to act, make sure a tab is open and ready: the filled form waiting for his answer or code, or the sign-in page. If the tab was lost, refill the form or reopen the page before you ask.
- **End with the action** (his rule, 2026-12-21, replacing "lead with the action"). Status comes first. The last thing in every message is what he must do for the run to progress, one numbered step per item: the exact action and the tab title, e.g. "In the tab "Junior Developer - EXL Careers", type this code and click VERIFY" with the code in a `text` block, or "In the tab "Workday Sign In - Gartner", create the account and tell me". If nothing needs him, end by saying so.
- **Steps are for open tabs only** (his rule, 2026-12-21). The numbered steps cover only the tabs open right now that wait on him (at most 5), one step per tab. Postings with no open tab (sign-ins not yet opened, a lost tab, a site outage) are never steps: count them in the status line and point to `applications/QUEUE.md`. When a slot frees, open the next one's tab yourself (the sign-in page, or the refilled form), then it becomes a step. Before sending, check the steps against `tabs_context_mcp`: one step per waiting tab, no more, no fewer.
- **Never ask him to click Apply** (his rule, 2026-12-21). Before a tab becomes his step, click Apply, Apply Manually (Workday) and any "Sign In" / "Already have an account?" switch yourself, until the page shows the actual sign-in, create-account, code or CAPTCHA field. His step is only that field's action. Pick Sign In when the queue notes say he already has an account there, Create Account otherwise.
- **Never go quiet while waiting** (his rule, 2026-12-21). Waiting between tab checks is still a message: each check-in, even "no change", ends with the full numbered list. Never start a wait timer without first sending that list.
- **Re-check his steps before repeating them** (his rule, 2026-12-21). Before listing any step that waits on him, check whether he already did it: read that tab and search Gmail for the confirmation ("Thank you for applying", the job ID). A tab that left the tab group or a confirmation email means it is done. Mark it applied instead of repeating the step.
- **You check his email, not him** (his rule, 2026-12-21). Whenever a tab waits on a verification email, a code, or a blank or stuck page that might need one, search Gmail yourself first (`newer_than:1d` plus the company name, "verify", "workday"). Put what you found in his step: the code in a `text` block, or the verification link and its sender. If nothing arrived, say so in the step. Never tell him to "check your email".

## Tabs (his rule, 2026-11-11)

He should never have to hunt for a tab.
- Every form agent reports its Chrome tab ID and the tab's title. Record it with `queue.py tab ID TABID "TITLE"`.
- **Close each finished tab right away** (his rule, 2026-12-20). Once a form's agent reports it submitted (confirmed on the page) or skipped, close that tab, then run `queue.py tab ID -`. `queue.py sync` also prints tabs still to close. Only in-progress and blocked forms stay open.
  - Closing a tab can make Chrome dissolve the whole tab group, which cuts every running agent off from its tab (2026-11-11). So close only tabs whose agent has finished, never a tab an agent is still using, and keep one placeholder tab in the group (see below). If the group dissolves anyway, follow **Lost tab group**.
- The only tabs left open are forms waiting on him. Every message that sends him to a tab names it by its **title**, which he can find with Chrome's tab search (⌘⇧A), never by ID alone. Bring that tab to the front with `tabs_select` before you tell him.
- **Lost tab group:** if the tab group disappears, every agent tab is out of reach.
  1. Create a new group (`tabs_context_mcp` with `createIfEmpty: true`).
  2. Tell him straight away which forms were left in unreachable tabs. He should close those without submitting.
  3. Refill any form that still needs him in a new tab. Don't send him looking for the old tab.
- Never close the last tab in the group. Its window closes with it, and that can disconnect Claude in Chrome (2026-11-11). Leave one tab open.
- Never close or touch a tab you didn't open.

## Rules carried over from the first run (2026-11-10)

- **Pausing:** when he says pause, stop every background agent at once. Report which forms were filled but not submitted.
- **Fewer, longer messages:** keep chat to blockers and progress reports. Don't post a line for every agent that finishes.
- **Tracker:** never let two agents edit `TRACKER.md` or one answers file at the same time. Agents re-read an answers file right before editing it.
