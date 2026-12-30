---
name: new-application
description: >-
  Starts a new application from a job description: saves the JD in a new
  applications/ folder, has the resume skill build the tailored resume, logs it
  in applications/TRACKER.md, and writes a LinkedIn outreach note. Use when the
  user pastes a JD, a job posting URL, or both, or wants a new applications/
  folder for a company or role.
---

# New application

This skill sets up the application. The `resume` skill (`.agents/skills/resume/SKILL.md`) writes the resume, and all resume rules live there.

## Input

The job description — pasted text, a posting URL, or both. A URL alone is enough: fetch it. If he pastes both, use the text and keep the URL as the link. If the page is login-walled, ask for a paste.

If the posting page shows a title and Apply button but no job description, stop before building anything. Tell him it looks like a shell posting (staged, unlisted or quietly filled; Bloomberg 21414 was one), and check whether it appears in the company's own job search. Build the resume only if he says to go ahead.

## Steps

1. Write the JD to `applications/<YYYY-MM-DD>-<company>-<role>/jd.md` with today's date (for example, `2026-09-23-singlestore-software-engineer-helios-new-grad-2027`). Put the posting URL at the top of `jd.md` if the paste has one.
2. Build the resume in that folder by following the `resume` skill from start to finish, including its page-fill check and critique pass. It writes `selection.md`, `resume.tex` and `Lordphone_Wen_Resume.pdf`.
3. Prepend a row to `applications/TRACKER.md` (newest first). Date = today (`YYYY-MM-DD`). Company and Role = the JD. Link = posting URL, or empty. Status = `draft`. Outreach = `—`. Folder = the slug. NB title = the printed NewsBreak title. Notes empty unless something is worth one clause. Do not duplicate a row for the same folder.

4. Write LinkedIn outreach to `outreach.md` in the same folder. He sends the same note to every contact (CMU alumni, UW alumni, people on the team, hiring managers), on a connection request. He sends his resume later, so the note has no resume link.

   `outreach.md` has, in this order:
   - **Search:** three LinkedIn people-search links, `https://www.linkedin.com/search/results/people/?keywords=<URL-encoded query>`, for `[Company] Carnegie Mellon`, `[Company] University of Wisconsin`, and `[Company] <team or role keyword from the JD>`.
   - **Note:** the one note below, with its character count.
   - **Contacts:** the empty Contacts table from the `update-application` skill, which fills it in as he reaches out.

   Always use this template, word for word except the placeholders:

```text
Hi [Name]! I'm at CMU for my master's and applying for [Company]'s [Role] role. Would you be open to taking a look at my resume, and referring me if it seems like a fit? Kept it short out of respect for your time, but I'd love to chat more if you're open to it. Thanks!
```

   - Fill `[Company]` and `[Role]` from the JD. Leave `[Name]` as a placeholder. No job ID, pitch, or other added sentence.
   - Use the role's short form if the posting title is long, for example "SWE New Grad" instead of "Software Engineer, New College Grad - 2027". Keep it recognizable. `[Role]` is followed by the word "role", so do not end it with "role".
   - LinkedIn notes have a hard 300-character limit. Check the length with a script, counting `[Name]` as 10 characters. The fixed text is 258 characters, so company + role get about 42. If it is over, shorten `[Role]`, then remove ` Thanks!`. Record the final count in `outreach.md`.

5. Commit the new application: stage only this application's folder and `applications/TRACKER.md`, then commit with a message like `Add <Company> <Role> application`. Do not push unless asked.

## Reply format

Every run ends with a reply in this shape. Put the essentials first; detailed resume reasoning stays in `selection.md`, not the reply.

````markdown
## <Company> — <Role short form> (<Job ID>)
Resume: [Lordphone_Wen_Resume.pdf](applications/<slug>/Lordphone_Wen_Resume.pdf) — 1 page, <unused height> pt unused
Tracker: row added (draft)
Outreach: [outreach.md](applications/<slug>/outreach.md)
Search: [CMU alumni](<link>) · [UW alumni](<link>) · [<keyword>](<link>)

### Flags
- <anything he should know: no job ID, sponsorship or citizenship language, weak fit, verification problem>
````

- Omit ` (<Job ID>)` in the heading when the JD has none.
- Do not put the outreach note in the reply; keep the Search links line. They stay in `outreach.md`. Note-length problems go in Flags.
- Omit the Flags section when there is nothing to flag.
- If a page-fill check failed or compilation is blocked, say so on the Resume line instead of claiming success.
