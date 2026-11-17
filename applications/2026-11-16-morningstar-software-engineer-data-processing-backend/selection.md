# Selection — Morningstar, Software Engineer -Data Processing Backend (REQ-059027, Toronto)

## NewsBreak title

**Backend Engineer Intern.** The JD: "Build and optimize backend services, RESTful APIs, data processing pipelines, and database-driven applications." Heading: plain "NewsBreak". Header city: Toronto, ON (Toronto-only posting).

## Fit warning

Weak fit. The JD wants "an expert with C# .NET and SQL", "2+ years of professional software development experience", SQL Server / T-SQL / stored procedures, and Harness or AWS CodePipeline. None of C#, .NET, SQL Server, T-SQL, stored procedures, Lambda, S3, SQS, Harness or CodePipeline is in inventory; none is claimed. The resume leans on what overlaps: backend services, REST APIs, a data processing pipeline, performance work, root-cause analysis, secure handling of credentials, AWS, CI/CD, AI-assisted development (Claude Code), and the preferred Python / Java.

## JD → items

| JD ask | Items |
|---|---|
| Backend services, REST APIs, database-driven apps | nb-ownership `believable`; nb-fastapi-backend (89 endpoints, 26 collections, AWS EKS, ~1,450 tests, CI); hd-langchain-apis |
| Data processing pipelines | nb-llm-pipeline (ingest, embed, LLM-score, per-item decision log, 11-day shadow, filler 34% → 4%) |
| Performance optimization, scalability | nb-catalog-cache `default` |
| Troubleshoot, root cause analysis, on-call / production reliability | nb-cronjob-outage (plain-language rewrite) |
| Application security, secure coding | nb-third-party-proxy + nb-dramabreak-stripe |
| Code reviews, automated testing, CI/CD, Git, Agile, Jira | nb-fastapi-backend CI gate; hd-mentor-process; hd-lead-mvp `agile`; Skills Practices row |
| AI-assisted development tools | pj-jobbing (Claude Code skills + scripts); pj-codingplans (evaluating LLM coding plans); Skills "Claude Code / AI coding tools" |
| Collaborate with product managers / business | za-demos-contracts (client iteration, three 200–500-person companies signed) |
| Preferred: Python and/or Java, ML familiarity | Python, Java in Languages; CMU research (Bayesian / safety) |

## Bullets

NewsBreak (6): nb-ownership `believable`; nb-fastapi-backend `believable` (+ 26 collections); nb-llm-pipeline (described as a data processing pipeline; decision log stated as "logs why each one did or did not send"); nb-catalog-cache `default`; nb-cronjob-outage; nb-third-party-proxy + nb-dramabreak-stripe.
Haddee (3): hd-langchain-apis `default`; hd-lead-mvp `agile` (Supabase dropped to fit one line); hd-mentor-process (shortened).
ZenAI (2): za-mock-interview `sole` + za-auth-db; za-demos-contracts `contracts`.
Research (1): cm-psc `default` (fill).
Projects (2): pj-jobbing; pj-codingplans.
Skills: SQL first (JD "expert with ... SQL"), Python, Java; Backend & Data row with PostgreSQL / MySQL; Cloud & CI/CD; Practices with Claude Code / AI coding tools; Certifications kept.
Coursework: CMU Distributed Systems, Software Refactoring (JD: refactoring, design patterns), Foundations of SE. UW Data Structure & Programming III, Algorithms, Software Engineering.

## Skipped

- nb-agentic-search, nb-llm-failure: LLM depth not asked; NewsBreak capped at 6.
- nb-eks-standup, nb-observability: covered in part by EKS and CI in the backend line; lower priority than performance and RCA lines.
- iOS items, nb-jira-process, ld-ece-fellow, pj-my-av, pj-cs537-os, cm-nl-safety: lower fit.
- China Unicom SQL traffic analysis: off the resume by default (his rule).

## Page-fill check

- 1 page. Bottom margin 0.36in (25.92 pt) → content limit 766.08 pt. Last content yMax 758.27 pt. **Unused 7.81 pt.**
- First draft: 8.31 pt with a one-word widow ("matching.") on the Haddee API line; shortened it, then added the ZenAI contracts line to refill.
- Rendered at 60 dpi: no empty strip, clipping, or overlap.

## Critique pass

- Opening verbs: Built ×2, everything else once.
- Stage list / jargon: CronJob outage rewritten without Kubernetes terms; pipeline line says what it does in plain words.
- Numbers: cache line gives the per-user baseline (13.2 MB each) before the shared 10.9 MB copy; filler 34% → 4% has its baseline.
- Weakest line: codingplans. Kept; the JD asks to "explore and evaluate emerging AI technologies", which this does.
- Stripe checkout is DramaBreak work; the line does not name the app. Left as is.
