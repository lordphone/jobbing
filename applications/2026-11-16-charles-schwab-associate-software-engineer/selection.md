# Charles Schwab — Associate Software Engineer (iCIMS 127949) — selection

## NewsBreak title
Full-Stack Engineer Intern — JD: "full stack development", "Design, build, test, and maintain software applications across the full stack". Heading plain "NewsBreak". Header city Mountain View, CA (Austin-only posting; rule falls back to Mountain View).

## Used
- nb-ownership (believable): primary iOS / sole backend, ~6,000 installs, 1,119 peak DAU
- nb-fastapi-backend (believable) + nb-eks-standup gate: 89 REST endpoints on AWS EKS, ~1,450 offline tests, GitHub Actions gate (ruff, pyright, pytest) ("CI/CD pipelines and DevOps tools such as GitHub Actions", "test coverage ... before code is merged")
- nb-catalog-cache: 25–30 requests → 1 call; "cache code was written by an AI agent ... he wrote tests for it"; per-user 13.2 MB → shared 10.9 MB ("Take full ownership of all code changes, including those generated with AI tools")
- nb-agentic-search (default): fixed RAG on turn 1, capped tool-calling agent on follow-ups, 20/20 logged queries ("AI agent development ... tool use")
- nb-jira-process (default): 34 contract-first API specs, ~10,000 lines of docs, Jira, onboarding ("spec-driven development", "software design documentation")
- nb-jira-process (audit): closed security tickets checked against code, reopened with evidence ("secure coding", "review and validate")
- hd-lead-mvp (Agile), hd-langchain-apis (llm) + hd-mentor-process (PR reviews) — LangChain is named in the JD's preferred quals
- za-mock-interview (React, Next.js, PostgreSQL) + za-auth-db
- cm-nl-safety (default): multi-turn LLMs
- pj-jobbing: Claude Code agent skills, sub-agents, validator, never-invent rule mapped per bullet ("custom instructions and prompt engineering guidelines", "direct AI agents")
- pj-codingplans (rewritten without "nerfed"), ld-ece-fellow
- Coursework: CMU Software Refactoring ("refactoring and modernizing existing codebases"), Foundations of SE, LLM Systems; UW Software Engineering, Algorithms, DS&P III
- Skills: Java first (JD OOP requirement), React / REST / SQL + NoSQL row, AI tools row (Claude Code, agents, LangChain, MCP), GitHub Actions / CI/CD / TDD row; both AWS certifications kept

## Skipped
- nb-llm-pipeline, nb-third-party-proxy, nb-eks-standup (as its own bullet), nb-cronjob-outage, iOS-only items: NewsBreak capped at 6
- cm-psc, pj-my-av, pj-cs537-os: less relevant
- China Unicom: off the resume by his rule (2026-11-04)

## Not claimed (no inventory)
C++, C#, Angular, Node.js, IntelliJ, GitHub Copilot, Cursor, Pega / BPM.

## Page-fill check
- First build: 84.1 pt unused → added Research (cm-nl-safety), codingplans, ECE fellow → 2 pages
- Dropped ECE fellow, fixed ZenAI widow → 9.8 pt; critique fixes freed two lines → re-added ECE fellow
- Final: 1 page; bottom margin 0.36in (25.92 pt) → content limit 766.08 pt; last content yMax 758.94 pt → unused 7.1 pt
- Visual (80 dpi render): no empty strip, no clipping, overlap, or cramped text

## Critique pass
- Weakest line: ECE fellow (non-technical); kept as fill, nothing technical left fits in two lines without repeating a claim
- Opening verbs: Built 2 (backend, search); ZenAI changed to "Took", jobbing to "Automated"
- Widows fixed: search bullet "nothing.", ZenAI "PostgreSQL).", security bullet "line-level evidence.", Haddee "App Engine."
- Tone: "Spot-checked" → "Audited"; codingplans says "cut caching" instead of "nerfed"
- Left as is: TDD in Skills (skills.md lists it; JD prefers it)
