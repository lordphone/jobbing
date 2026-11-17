---
name: apply-batch
description: >-
  Applies to many postings in one run: builds the list from recent.py,
  tailors every resume in parallel, then fills and submits the forms in
  batches of 5, keeping applications/QUEUE.md current and notifying him the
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

## 3. Fill forms in batches of 5

- Run `queue.py next 5`. Start one background form agent for each entry and mark it `running`.
- A batch of five must finish completely before the next batch starts (his rule, 2026-11-11).
  - "Finished" means every form in the batch is submitted or skipped. A blocked form (code, written answer, CAPTCHA, sign-in, decision) is not finished: wait for him to clear it and for its form to be submitted or skipped before starting the next batch (his rule, 2026-11-16, replacing "blocked forms count as finished").
- Each form agent follows `submit-application` exactly, and works only in a Chrome tab it created.
- Give each agent the folder and form URL, plus anything already known about the form:
  - the form URL when the company page wraps a Greenhouse form
  - a stale tab from an earlier attempt
- When a sign-in portal is ready, it joins the next batch. That happens when he says he has signed in and left the tab open. Its agent works in that existing tab and never touches the login fields.

## 4. When an agent reports back

- **Submitted:** the agent has set its `tracker_row.md` to applied. Run `queue.py sync`.
- **Blocked:** run `queue.py set ID blocked "<exact action>"` and **notify him in chat right away**. Don't wait for the batch to end (his rule, 2026-11-11). Name the company, the Chrome tab and the exact action.
  - **Written or behavioral answer:** pass on the agent's question word for word in a `text` block, with its limit and the guidance. Then follow `submit-application`'s **Written questions** steps with him: he writes, you discuss, you paste and submit.
  - **Blocked submit or consent click:** try the click yourself once from the main session. That isn't working around the block, because he asked for "always submit". If it's blocked again, ask him to click it.
  - **Sign-in, CAPTCHA, take-home or missing file:** tell him exactly what to do and where.
- After he acts on a blocker, finish that form in its open tab, or start an agent on it in the next batch.

## 5. Between batches

- Run `queue.py sync`, then commit the new application folders, `TRACKER.md`, `queue.json`, `QUEUE.md` and any answers files. Push only if he asks.
- Send one short report:
  - submitted this batch
  - the full **Needs you** list, all in one place
  - what's next

  Point him to `applications/QUEUE.md` for the full state.
- Then start the next batch.

## Messages to him (his rule, 2026-11-11)

He reads chat as it arrives and won't scroll back. Every message that needs something from him must stand on its own:
- **Repeat everything pending.** List every pending item in full, every time. Never write "see above" or "the question from earlier". A written question appears word for word in a `text` block, with its limit and guidance, in every message that mentions it. A sign-in names the portal and the tab title.
- **Have the tab ready first.** Before asking him to act, make sure a tab is open and ready: the filled form waiting for his answer or code, or the sign-in page. If the tab was lost, refill the form or reopen the page before you ask.
- **Lead with the action.** Put what he needs to do first, and status after it.

## Tabs (his rule, 2026-11-11)

He should never have to hunt for a tab.
- Every form agent reports its Chrome tab ID and the tab's title. Record it with `queue.py tab ID TABID "TITLE"`.
- **Don't close tabs while any agent is still working.** Closing tabs can make Chrome dissolve the whole tab group, which cuts every running agent off from its tab (2026-11-11). Close a batch's confirmed tabs in one go, only after every agent in that batch has reported back. `queue.py sync` prints which tabs to close. Then run `queue.py tab ID -`.
- The only tabs left open are forms waiting on him. Every message that sends him to a tab names it by its **title**, which he can find with Chrome's tab search (⌘⇧A), never by ID alone. Bring that tab to the front with `tabs_select` before you tell him.
- **Lost tab group:** if the tab group disappears, every agent tab is out of reach.
  1. Create a new group (`tabs_context_mcp` with `createIfEmpty: true`).
  2. Tell him straight away which forms were left in unreachable tabs. He should close those without submitting.
  3. Refill any form that still needs him in a new tab. Don't send him looking for the old tab.
- Never close the last tab in the group. Its window closes with it, and that can disconnect Claude in Chrome (2026-11-11). Leave one tab open.
- Never close or touch a tab you didn't open.

## Rules carried over from the first run (2026-11-10)

- **Pausing:** when he says pause, stop every background agent at once. Report which forms were filled but not submitted.
- **Fewer, longer messages:** keep chat to blockers and batch reports. Don't post a line for every agent that finishes.
- **Tracker:** never let two agents edit `TRACKER.md` or one answers file at the same time. Agents re-read an answers file right before editing it.
