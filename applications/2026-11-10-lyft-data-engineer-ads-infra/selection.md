# Selection — Lyft, Data Engineer (Lyft Ads, Ad Infra) (Greenhouse 8931413002)

## NewsBreak title

**Backend Engineer Intern.** The JD asks for engineers "passionate about backend and data engineering" on Ad Infra: backend systems for ad serving, data pipelines, APIs, CI/CD and observability. He was sole backend author. Heading: plain "NewsBreak". Header city: Toronto, ON (Toronto-only posting).

## JD → items

| JD ask | Items |
|---|---|
| Backend systems, Python, database design (SQL and NoSQL) | nb-fastapi-backend (`believable`), hd-langchain-apis (schemas + REST APIs), za-auth-db (PostgreSQL) |
| Data pipelines: ingestion, transformation, distribution | nb-llm-pipeline (CronJob ingest → score → dedupe, decision log, 4,100+ decision rows in shadow) |
| Orchestration, scheduled reliable workflows | nb-llm-pipeline (Kubernetes CronJob), nb-cronjob-outage, nb-fastapi-backend (7 CronJobs) |
| Integrate third-party systems via APIs | nb-third-party-proxy |
| Ad serving / ads domain | nb-ads-max `app-ads` (62 → 1,332 records, recovered discarded bids) + AppLovin MAX migration |
| Performance and reliability, distributed systems | nb-catalog-cache, nb-llm-failure (Redis Streams stall in asyncio batch, Langfuse) |
| CI/CD, observability, code reviews | nb-fastapi-backend CI gate; Prometheus / Grafana / Langfuse in Skills; hd-mentor-process (PR reviews) |
| Linux | Skills |
| Airflow / Prefect, Kafka / Pub/Sub, BigQuery / DynamoDB | not in inventory; not claimed (Redis Streams is the closest real item) |

## Bullets

NewsBreak (6): nb-fastapi-backend `believable`; nb-llm-pipeline (CronJob, ~2 min, decision log, 4,100+ rows, filler 34% → 4% by count); nb-third-party-proxy; nb-ads-max (MAX migration + `app-ads`); nb-catalog-cache `default`; nb-llm-failure + nb-cronjob-outage.
Haddee (2): hd-langchain-apis (data models first); hd-lead-mvp `agile` + hd-mentor-process.
ZenAI (2): za-mock-interview `sole` + za-auth-db; za-mock-interview iteration + za-demos-contracts `contracts` (page fill).
Projects (3): pj-my-av (data pipeline), pj-jobbing, pj-cs537-os.
Skills: Languages (Python, SQL, Go, Java first); Data & Backend second (PostgreSQL, MySQL, MongoDB, Redis Streams); Cloud & Infra; Reliability & CI; Certifications kept.
Coursework: CMU Distributed Systems, Data Science for SE, Machine Learning. UW Algorithms, Operating Systems, Data Structure & Programming III.

## Skipped

- nb-ownership: iOS-heavy; sole backend authorship kept implicit in the backend bullet (dropped "as sole backend author" to fix a widow).
- nb-agentic-search, nb-morning-digest: LLM product; less data-engineering than the pipeline.
- nb-eks-standup, nb-observability (Prometheus / Grafana kept in Skills), nb-server-driven-ui, nb-live-activities, nb-app-store, nb-dramabreak-*, nb-jira-process: six-bullet cap.
- China Unicom SQL traffic analysis: off the resume by default (his rule).
- cm-* research, pj-codingplans, ld-ece-fellow: lower fit.

## Constraints

- JD asks for "2+ years of industry experience in backend or data engineering"; he has internships. Flagged.
- Airflow, Kafka, BigQuery, DynamoDB: not in inventory.

## Page-fill check

- 1 page. Bottom margin 0.36in (25.92 pt) → content limit 766.08 pt. Last content yMax 754.49 pt. Unused 11.59 pt.
- First build: 11.6 pt unused but widows ("pytest).", "GCP Vertex AI."). Fixed both, which freed two lines; filled them with the second ZenAI bullet.
- Rendered at 80 dpi: no empty strip, clipping, or overlap.

## Critique pass

- "Built" opened three bullets (backend, pipeline, my-av): pipeline → "Shipped", my-av → "Trained".
- Weakest line: OS coursework project. Kept as fill (concurrency / systems); nothing unused is stronger for data engineering.
- Ingest / embed / score / dedupe written as a verb list in prose, not an arrow stage list.
