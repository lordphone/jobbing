# Selection — Benchling, Software Engineer, CDC (San Francisco, Ashby baa78673)

## NewsBreak title

**Backend Engineer Intern.** The JD is a data-platform services role ("build and maintain distributed data systems that stream, move, and transform Benchling data"). Heading: plain "NewsBreak". Header city: Mountain View, CA (SF).

## JD → items

| JD ask | Items |
|---|---|
| Distributed data systems that stream and transform data | nb-llm-pipeline (ingest to decision in ~2 min as a CronJob, per-item decision log, 11-day production shadow, filler 34% → 4%) |
| Own features end to end, design through production rollout | nb-ownership `believable`; nb-fastapi-backend |
| Monitoring, alerting, investigating issues, on-call | nb-observability; nb-cronjob-outage; nb-llm-failure (Langfuse, Redis Streams stall in asyncio batch) |
| Clean, well-tested code | nb-fastapi-backend (25 → ~1,450 offline tests gating CI) |
| Schema / data modeling | nb-fastapi-backend (129 Pydantic models, 26 collections, ~48 indexes); hd-langchain-apis |
| Developer tools, documentation, runbooks | nb-jira-process (34 API specs, ~10,000 lines of docs, onboarding) |
| Partner with PMs / product teams | hd-lead-mvp, hd-mentor-process, za-demos-contracts |

## Bullets

NewsBreak (6): nb-ownership `believable`; nb-llm-pipeline (data-pipeline framing); nb-fastapi-backend (schema counts + test growth); nb-llm-failure (Langfuse + Redis Streams); nb-observability + nb-cronjob-outage; nb-jira-process `default`.
Haddee (3): hd-lead-mvp; hd-langchain-apis `llm`; hd-mentor-process.
ZenAI (2): za-mock-interview + za-auth-db; za-demos-contracts.
Projects (2): pj-jobbing; pj-cs537-os.
Skills: Python, SQL first; Data & Backend row with MongoDB, PostgreSQL, Redis Streams, asyncio; Cloud & Ops with Kubernetes, Terraform, Prometheus, Grafana; certifications kept.
Coursework: CMU Distributed Systems, Data Science for Software Engineering, Foundations of SE. UW Algorithms, Data Structure & Programming III, Operating Systems.

## Skipped

- nb-catalog-cache: good, but the page was full and the pipeline and reliability lines are closer to CDC.
- nb-agentic-search, iOS items (nb-swiftui-app, nb-live-activities, nb-ads-max): product/mobile, not data platform.
- nb-eks-standup: covered in spirit by EKS in the backend bullet; space.
- Research, pj-my-av, pj-codingplans, ld-ece-fellow: lower fit.

Kafka, Spark, CDC tooling (Debezium etc.) are not in inventory and are not claimed.

## Page-fill check

- Compiled with tectonic on 2026-11-20: pages = 1.
- Bottom margin 25.92 pt; last content line yMax = 764.89 pt; unused height = 792 − 25.92 − 764.89 = 1.19 pt (pass, 0–12 pt).
- Visual check (rendered at 110 dpi): no empty strip, clipping, overlap, cramped text, or widows.
- No change: compiled as written and passed on the first try.

## Critique pass

- Opening verbs: Shipped, Built (×2), Traced, Set up, Wrote, Led, Designed, Broke down, Engineered, Iterated, Automated, Implemented. "Built" opens two bullets, within the limit.
- Weakest line: Haddee mentoring bullet; kept because the JD asks for code reviews and raising the quality bar.
- Numbers have context: 34% → 4% filler, 25 → ~1,450 tests, 65% failure rate with the 16,384-token ceiling, 5-day outage.
- No stage-list arrows; alert pipeline described in words.
