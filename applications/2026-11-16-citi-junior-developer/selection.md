# Citi — Junior Developer (Operations Workbench) — 261007699 — selection

## NewsBreak title
Software Engineering Intern — default; "Junior Developer" on a Java / Angular / React, Kubernetes, Docker, Kafka platform team is a general SWE role, not backend-only. Heading plain "NewsBreak". Header city Toronto, ON (Canada-only posting, Mississauga).

## Fit
Moderate. JD stack: Java or Angular or React, Kubernetes, Docker, Kafka, RDBMS, API development, application security, CI/CD, Agile/Scrum. Inventory covers React, Kubernetes, Docker, CI/CD, REST APIs, PostgreSQL/MySQL, Agile, Redis Streams (messaging), Java (skills list only). Not in inventory and not claimed: Angular, Kafka, Spring, capital-markets exposure.

## Used
- nb-ownership (believable) + nb-fastapi-backend (believable) + nb-eks-standup: sole backend author, SportsBreak ~6,000 installs, FastAPI/MongoDB from first commit to 89 REST endpoints and 7 CronJobs, Docker on AWS EKS, ~1,450 offline tests gating CI ("cloud-native", "Kubernetes and Docker", "API development")
- nb-eks-standup: production EKS on day 3 (Helm, Jenkins), stale ArgoCD app that would have wiped Jenkins deploys, ruff/pyright/pytest gate after two tests red on main ("DevOps practices and CI/CD pipelines")
- nb-third-party-proxy + nb-dramabreak-stripe: nine integrations server-side, zero third-party API credentials; Stripe web checkout, signature-verified idempotent webhook as only trusted fulfillment ("application security concepts")
- nb-llm-failure: another team's workers fed by Redis Streams, 65% run-failure rate, one stalled read killed an asyncio.gather batch, Langfuse → unbounded reasoning loop (closest inventory fact to "event-driven architectures and messaging")
- nb-cronjob-outage: 5-day silent outage, paired deadlines (plain words)
- nb-jira-process: Jira backlog unprompted (145 issues), 34 contract-first API specs, onboarded second engineer ("Agile/Scrum", "collaboration")
- hd-lead-mvp (Agile sprints, 0→1, GCP App Engine), hd-langchain-apis (schemas + REST APIs), hd-mentor-process (user stories, PR reviews, mentoring)
- za-mock-interview (sole + with-auth: PostgreSQL, auth, session state, DB) + za-demos-contracts (contracts)
- pj-jobbing, pj-codingplans, ld-ece-fellow: fill
- Skills: Java first (JD's first language), TypeScript/JavaScript (React); Cloud & DevOps row with Kubernetes, Docker first; Frameworks & Data with React, REST APIs, PostgreSQL/MySQL (RDBMS), Redis Streams; Practices row Agile/Scrum, Jira; certifications kept
- Coursework: CMU Distributed Systems, Foundations of SE, Software Refactoring; UW Software Engineering, Algorithms, Operating Systems

## Skipped
- nb-llm-pipeline, nb-agentic-search, nb-morning-digest, nb-retired-detector: LLM product work, less relevant to a workflow / case-management platform
- iOS items (nb-swiftui-app, nb-live-activities, nb-ads-max, nb-app-store, nb-server-driven-ui): not the JD
- nb-catalog-cache, nb-observability: lower priority than CI/CD and security lines (6-bullet cap)
- cm-psc, cm-nl-safety: research not relevant; projects/leadership used as fill instead
- pj-my-av, pj-wisconsin-autonomous, pj-cs537-os: off-JD

## Page-fill check
- iterations: first build 54.0 pt unused → fixed a Stripe widow, split Haddee schemas/APIs into its own bullet, added codingplans → 12.8 pt → itemsep 0.5 → 0.7 pt (as in recent resumes) → 10.8 pt
- pages: 1; page height 792 pt; bottom margin 0.36 in = 25.92 pt; last content yMax 755.30 pt
- unused height: 792 − 25.92 − 755.30 = 10.78 pt
- visual check (70 dpi render): no empty strip, no clipping or overlap, no widows

## Critique pass
- Weakest line: ECE fellow (non-technical). Kept as fill; moved below the two projects. No unused inventory item fits Citi better (research and ML projects are further off).
- Tone: CronJob outage written as "scheduled Kubernetes job" / "no-overlap policy"; no insider terms.
- Opening verbs: all distinct except none repeated more than once.
- Numbers: every number has a scale (installs, endpoints, issues, specs, failure rate).
- Skills: Java listed (in inventory) though no bullet shows Java work — left because it is the JD's first language and an inventory skill; flagged here.
