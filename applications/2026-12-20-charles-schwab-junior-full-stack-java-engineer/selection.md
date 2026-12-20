# Selection — Charles Schwab, Junior Full Stack Java Engineer (2026-132095)

## NewsBreak title
**Full-Stack Engineer Intern** — the JD title is "Junior Full Stack Java Engineer" and it covers "design, hands-on development, testing, deployment, and production support". Heading is plain "NewsBreak".

Header city: Mountain View, CA (Austin-only posting; rule falls back to Mountain View).

## Items used
- **nb-ownership / nb-app-store / nb-swiftui-app** → bullet 1: shipped SportsBreak ~20 days in as primary iOS engineer and sole backend author; ~6,000 installs, 1,119 peak DAU.
- **nb-fastapi-backend** → bullet 2: FastAPI + MongoDB from first commit, 89 REST endpoints across 27 routers, 7 CronJobs on EKS (JD: RESTful services, MongoDB).
- **nb-fastapi-backend (tests) + nb-eks-standup (CI gate)** → bullet 3: test suite 25 → ~1,450 fully offline tests, hand-written Motor (MongoDB) fake that reproduces the production cluster's `$meta` failure, gating merges in GitHub Actions (JD: unit/integration tests, mocking frameworks, GitHub Actions).
- **nb-catalog-cache** → bullet 4: 25–30 requests → 1 call; 13.2 MB per-user cache → 10.9 MB shared as the pod neared its memory limit (JD: scalable, cost-effective design).
- **nb-cronjob-outage + nb-llm-failure** → bullet 5: 5-day silent CronJob outage fixed with job + scheduler deadlines; 65% failure rate in another team's LLM workers traced with Langfuse (JD: production support, diagnostic skills).
- **nb-eks-standup + nb-jira-process** → bullet 6: EKS on day 3 (Docker, Helm, Jenkins), Jira backlog, 34 contract-first API specs, onboarded the second engineer (JD: CI/CD, Jira, Agile).
- **hd-lead-mvp + hd-mentor-process** → Haddee 1 (Agile sprints, user stories, PR reviews).
- **hd-langchain-apis** → Haddee 2 (schemas + REST APIs).
- **za-mock-interview + za-auth-db** → ZenAI 1; **za-mock-interview + za-demos-contracts** → ZenAI 2.
- **pj-cs537-os** → OS project line (JD: algorithms, data structures). Kept to the facts: pthread quicksort with mutex and condition variables; contributed syscall entry points and the clone wrapper (no speedup or kernel clone claim).
- **pj-jobbing**, **cm-nl-safety**, **pj-my-av** → remaining project lines / fill.
- Skills: Java first (JD's core language; in skills.md), MongoDB/PostgreSQL (JD's named databases), Git/GitHub Actions/CI/CD, Agile/Scrum, Jira, Unit Testing. Both AWS certifications kept.

## Items skipped
- nb-llm-pipeline, nb-agentic-search, nb-retired-detector, nb-morning-digest: LLM product depth the JD does not ask for.
- nb-server-driven-ui, nb-third-party-proxy, nb-live-activities, nb-ads-max, DramaBreak items: lower value for an enterprise Java/web role than testing, ops and backend lines.
- nb-observability: space; Splunk/AppDynamics are only preferred.
- ld-ece-fellow, pj-wisconsin-autonomous, cm-psc: not relevant.
- Angular, Spring Boot, RabbitMQ, Kafka, SOAP: not in inventory/skills.md, not added.

## Page-fill check
- Pages: 1
- Bottom margin: 0.36 in = 25.92 pt; page height 792 pt
- Last content bottom (pdftotext -bbox yMax): 762.96 pt
- Unused height: 3.12 pt
- Visual check: rendered at 80 dpi; no empty strip, clipping or overlap; not cramped.

## Critique pass
- First compile had 30 pt unused and a one-word widow ("validation.") on the OS line. Trimmed the OS line to two lines, added a third jobbing line (130+ applications) and the research line to fill.
- Skills: dropped pytest next to Unit Testing (redundant), added Claude Code.
- Opening verbs: no verb opens more than one bullet.
- Weakest line: the Control & Learning Group research line, kept as fill; no unused inventory item is a better fit for this JD.
- Flag: JD asks for 3+ years with Java and Angular, Spring Boot and RabbitMQ; none of those has work behind it in inventory, so no bullet claims them. Java is listed only because it is in skills.md.

## Outreach
- Note uses "Full Stack Java Engineer" (dropped "Junior") to fit 300 characters (296).
