# Dexcom — SW Development Engineer 1 (JR121398) — selection

## NewsBreak title
Software Engineering Intern — default; JD is a general "SW Development Engineer" role on Dexcom Clarity ("end-to-end development, including coding, testing, debugging, and deployments"), not titled full-stack, backend, or AI. Heading plain "NewsBreak". Header city Mountain View, CA (Remote, California).

## Used
- nb-ownership (believable): SportsBreak shipped, primary iOS / sole backend, ~6,000 installs, 1,119 peak DAU ("end-to-end development")
- nb-fastapi-backend (believable): 89 REST endpoints, 7 Kubernetes CronJobs on AWS EKS, ~1,450 offline tests gating CI ("good testing is critical", Kubernetes)
- nb-llm-pipeline (believable): shadow mode 11 days, filler 34% → 4% ("evaluate the tradeoffs of technical choices")
- nb-catalog-cache (default): 25–30 requests → 1 call; per-user cache 13.2 MB → one shared 10.9 MB copy ("iterative improvements")
- nb-cronjob-outage: 5-day silent CronJob outage, paired deadlines ("debugging and deployments", Kubernetes)
- nb-jira-process (default): Jira backlog, 34 API specs, ~10,000 lines of docs, onboarded second engineer ("supporting and coaching others", "highly communicative")
- hd-lead-mvp (agile, trimmed), hd-mentor-process (trimmed), hd-langchain-apis (default wording): stand-ups / Agile, PR reviews, mentoring, schemas and REST APIs
- za-mock-interview (React, Next.js, PostgreSQL — JD stack) + za-auth-db
- cm-psc: kept as fill
- ld-ece-fellow, pj-jobbing, pj-codingplans ("love to stay up to date with the latest technology"; rewritten without "nerfed")
- Coursework: CMU Foundations of SE, Distributed Systems, Software Refactoring; UW Software Engineering, Algorithms, Operating Systems
- Skills: TypeScript / JavaScript first (JD stack), PostgreSQL, Redis Streams, Kubernetes in first rows; both AWS certifications kept

## Skipped
- nb-agentic-search, nb-llm-failure, nb-eks-standup, nb-third-party-proxy: NewsBreak capped at 6
- iOS-only items (Live Activities, ads, App Store), pj-my-av, pj-cs537-os, cm-nl-safety: less relevant to a TypeScript / Node / Ruby web team
- China Unicom: off the resume by his rule (2026-11-04)

## Not claimed (no inventory)
Node.js, Ruby, Redis beyond Redis Streams (seen while debugging another team's pipeline), healthcare / medical-device work.

## Page-fill check
- First build: 1 page, 26.0 pt unused; widows on ZenAI and Haddee mentoring lines
- Fixed widows and added codingplans → 0.3 pt over; tightened ZenAI and codingplans → 26.5 pt
- Split hd-langchain-apis into its own line → over by 0.8 pt; shortened Haddee lead line to one line, then loosened itemsep 0.5 → 2.0 pt
- Final: 1 page; bottom margin 0.36in (25.92 pt) → content limit 766.08 pt; last content yMax 755.04 pt → unused 11.0 pt
- Visual (80 dpi render): no empty strip, no clipping, overlap, or cramped text

## Critique pass
- Weakest line: research bullet (vehicle safety) — no unused inventory item is closer to a web health product; kept as fill
- Opening verbs: "Built" was on 3 bullets → alert pipeline now opens "Designed" (Designed 2, Built 2)
- Widows fixed: "Supabase, and PostgreSQL.", "scalable code practices.", "App Engine.", "models."
- Tone: codingplans says "cut caching" instead of "nerfed"
- Left as is: Redis Streams in Skills (in skills.md; backed only by the nbot debugging), ECE fellow line (shows coaching / organizing)
