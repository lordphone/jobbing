# Selection — Benchling, Software Engineer, Data Platform

## NewsBreak title
**Backend Engineer Intern** — JD: "Build and maintain distributed data systems that stream, move, and transform Benchling data at scale", "platform services". Heading plain "NewsBreak".

## Header
Mountain View, CA — San Francisco hybrid (3 days on site).

## Items used
- NewsBreak 1 — nb-ownership (sole backend author) + nb-fastapi-backend (believable): 89 endpoints, 7 CronJobs, EKS, ~1,450 offline tests gating CI. "Write clean, well-tested code".
- NewsBreak 2 — nb-llm-pipeline: ingest → embed → LLM-score → dedupe in one CronJob run (~2 min ingest-to-decision), 11-day production shadow, filler 34% → 4%. Closest to "stream, move, and transform data" near real time.
- NewsBreak 3 — nb-catalog-cache (default): 25–30 requests → 1 call; per-user 13.2 MB cache → shared 10.9 MB as the pod neared 512 MiB.
- NewsBreak 4 — nb-cronjob-outage + nb-llm-failure: 5-day silent outage (non-terminal ImagePullBackOff + Forbid concurrency) fixed with paired deadlines; 65% failure rate traced via Langfuse to an unbounded reasoning loop. "Keep our pipelines reliable ... investigating issues".
- NewsBreak 5 — nb-eks-standup (day 3, Helm, Jenkins, CI gate after two red tests on main) + nb-observability (Prometheus, Grafana). "Adding monitoring and alerting" (only metrics + dashboards claimed; alerts are not in inventory).
- NewsBreak 6 — nb-jira-process: 34 API specs, ~10,000 lines of docs, Jira backlog, onboarded second engineer. "Developer tools, documentation, and runbooks".
- Haddee — hd-lead-mvp (default); hd-langchain-apis + hd-mentor-process fused (schemas / APIs, PR reviews, mentoring). "Code and design reviews".
- ZenAI — za-mock-interview (with-auth); za-demos-contracts (contracts).
- Projects — pj-my-av (pipeline version: data pipeline over 33 hours of video), pj-jobbing, pj-cs537-os (pthreads, xv6 syscalls; no speedup or sole-ownership claim), cm-nl-safety.
- Skills — Languages (Python, Java, Go, SQL first), Data & Backend row second; Certifications kept.
- Coursework — CMU: Distributed Systems, Data Science for SE, ML; UW: Operating Systems, Algorithms, Software Engineering.

## Items skipped
- nb-agentic-search: LLM search, less relevant than pipeline / reliability work here.
- Mobile items (nb-swiftui-app, nb-live-activities, nb-ads-max, nb-server-driven-ui, nb-app-store): not in JD.
- nb-third-party-proxy, nb-dramabreak-*: space.
- cm-psc, ld-ece-fellow, pj-codingplans, pj-wisconsin-autonomous: less relevant.
- Kafka, Spark, Flink, CDC tools: not in inventory, not claimed.

## Page-fill check
- Pages: 1
- Bottom margin: 25.92 pt; page height 792 pt
- Last content yMax: 762.96 pt
- Unused height: 3.12 pt (within 0–12)
- Iterations: first build had a widow on coursework and a 3-line CI bullet; trimmed; a 3-line OS project spilled to two pages, then cut to two lines.
- Visual check: rendered at 80 dpi; no empty strip, clipping, overlap or cramped text.

## Critique pass
- Opening verbs: "Built" was on three bullets; alert pipeline → "Designed", my-av → "Processed". Designed ×2 now (alert pipeline, Haddee schemas).
- Widows fixed: "Engineering" in CMU coursework, "pyright, pytest)." on the backend bullet, "Grafana, Linux" on the Cloud row (dropped Linux and CI/CD from skills).
- Weakest line: Control & Learning Group research (LLM safety specs, not data platform). Kept as last-line fill; the OS line and my-av pipeline line are more relevant and sit above it.
- Left as is: monitoring bullet claims metrics and dashboards only, because inventory does not record alerts.
