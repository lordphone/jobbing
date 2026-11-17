# Selection — Abnormal AI, Software Engineer I, Data Platforms (Remote US, Greenhouse 8196352003)

## NewsBreak title

**Backend Engineer Intern.** The JD asks for "backend, distributed systems, or infrastructure" experience on the Data Platform team (storage, streaming, orchestration, tools other teams use). Heading: plain "NewsBreak". Header city: Mountain View, CA (Remote US).

## JD → items

| JD ask | Items |
|---|---|
| Python or Go; clean code, testing, debugging | nb-fastapi-backend (89 endpoints over 26 collections, 7 CronJobs, 25 → ~1,450 offline tests, ruff/pyright/pytest gate) |
| Data-intensive systems, storage | nb-catalog-cache (25–30 requests → 1 call; per-user 13.2 MB cache → one shared 10.9 MB copy under a 512 MiB pod) |
| Redis, streaming | nb-llm-failure (Redis Streams read stall killing an asyncio batch; Langfuse traces of runaway reasoning at 16,384 tokens) |
| Automate infrastructure, reliability, operations | nb-eks-standup (EKS day 3, ArgoCD catch), nb-observability (Prometheus + Grafana), nb-cronjob-outage |
| End-to-end ownership | nb-ownership `believable` |
| GenAI for developer experience | pj-jobbing (Claude Code skills, sub-agents, validator reruns, fact-bank rule) |
| Data pipelines | pj-my-av `pipeline` (33 h Comma2k19, shuffling, temporal windowing, 240×320 frames) |
| PostgreSQL, AWS | ZenAI PostgreSQL; AWS EKS; both AWS certifications kept |

OpenSearch, Kafka, Spark, Airflow, DBT, RocksDB, DynamoDB, Databricks are not in inventory; not claimed.

## Bullets

NewsBreak (6): nb-ownership `believable`; nb-fastapi-backend `believable` + 26 collections + test growth; nb-catalog-cache `default` + 512 MiB; nb-llm-failure (Redis Streams stall + Langfuse loop); nb-eks-standup + nb-observability + ArgoCD; nb-cronjob-outage.
Haddee (3): hd-lead-mvp `agile`; hd-langchain-apis `llm`; hd-mentor-process (fill).
ZenAI (2): za-mock-interview `sole` + za-auth-db; za-auth-db iteration + recruiters + za-demos-contracts.
Projects (2): pj-jobbing; pj-my-av `pipeline` + training.
Skills: Python, Go first; Data row (PostgreSQL, MongoDB, MySQL, Redis Streams, Supabase, Pydantic, asyncio, NumPy); Cloud & Infra; Testing & Tools with Langfuse; Certifications kept.
Coursework: CMU Distributed Systems, Data Science for Software Engineering, Machine Learning. UW Operating Systems, Data Structure & Programming III, Algorithms.

## Skipped

- nb-llm-pipeline, nb-agentic-search: strong but product/LLM work; infra and data-handling lines fit a platform team better.
- nb-third-party-proxy, nb-jira-process: lower fit than the six chosen.
- iOS items (nb-swiftui-app, nb-live-activities, nb-ads-max, nb-server-driven-ui, nb-morning-digest): not a data-platform signal.
- Research (cm-psc, cm-nl-safety), pj-cs537-os, pj-codingplans, ld-ece-fellow: lower fit; page filled with stronger items.
- Terraform and ArgoCD dropped from Skills (Terraform has no bullet behind it; row would wrap).

## Page-fill check

- 1 page. Bottom margin 0.36in (25.92 pt) → content limit 766.08 pt. Last content yMax 764.89 pt. Unused 1.19 pt.
- First pass spilled one line onto page 2 with widows ("Systems" in coursework, "16,384-token ceiling.", "Prometheus, Grafana", "rerun."). Swapped LLM Systems for Machine Learning, tightened the LLM-debugging bullet, trimmed the Cloud row, then filled with the Haddee mentoring bullet and the fact-bank clause in jobbing.
- Rendered at 70 dpi: no empty strip, clipping, or overlap.

## Critique pass

- Opening verbs: Shipped, Built (×2: backend, my-av), Cut, Debugged, Stood up, Diagnosed, Led, Designed, Broke down, Engineered, Iterated, Automated.
- Numbers: 25 → ~1,450 tests has a baseline; cache numbers are labeled per user vs one shared copy, with the 512 MiB pod limit as context; 65% failure rate tied to its 16,384-token ceiling.
- Changed "killed whole async batches" to "a whole async batch" to match the single recorded stall.
- Weakest line: Haddee mentoring bullet (process, not data). Kept as fill; nothing unused fit the remaining two lines better without repeating a claim.
