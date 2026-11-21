# Selection — Benchling, Software Engineer, Big Data Infrastructure (San Francisco, Ashby 6183438d)

## NewsBreak title

**Engineering Intern.** Infra-leaning data-platform role (CI/CD for platform provisioning, Kubernetes/ECS, Terraform, batch and streaming pipelines); no other printed title fits better. Heading: plain "NewsBreak". Header city: Mountain View, CA (SF).

## JD → items

| JD ask | Items |
|---|---|
| Schema design, SQL, data integrity | nb-fastapi-backend (129 Pydantic models, 26 collections, ~48 indexes); hd-langchain-apis |
| Batch and streaming pipelines, optimize performance | nb-llm-pipeline (CronJob, ~1,200 LLM calls/day, 4,100+ shadow decisions); nb-catalog-cache (25–30 requests → 1, 13.2 MB per user → 10.9 MB shared) |
| CI/CD pipelines, platform provisioning | nb-eks-standup (EKS day 3, Helm, Jenkins, ruff/pyright/pytest gate after red main) |
| Kubernetes, config management | nb-llm-failure `infra` (Helm env shadowing the code default, 2,048-token cap vs p95 1,197); nb-cronjob-outage; ArgoCD catch from nb-eks-standup |
| SLOs, operate the fleet | nb-observability (Prometheus, Grafana) |
| Python scripting, raw data to insight | pj-my-av (data pipeline over 33 hours of Comma2k19); pj-jobbing |

## Bullets

NewsBreak (6): nb-fastapi-backend (schema); nb-llm-pipeline `believable`/`backend` mix; nb-eks-standup; nb-catalog-cache `default`; nb-llm-failure `infra`; nb-observability + nb-cronjob-outage + ArgoCD catch.
Haddee (3): hd-lead-mvp; hd-langchain-apis; hd-mentor-process.
ZenAI (2): za-mock-interview + za-auth-db; za-demos-contracts.
Projects (2): pj-my-av `pipeline` + training; pj-jobbing.
Skills: Infra & CI/CD row leads with Terraform and Kubernetes (JD names both); Data row; certifications kept.
Coursework: CMU Distributed Systems, Data Science for SE, Machine Learning. UW Algorithms, Operating Systems, Data Structure & Programming III.

## Skipped

- nb-ownership: SportsBreak install count folded into the backend bullet instead.
- nb-jira-process, nb-third-party-proxy: lower fit than pipeline and infra lines.
- iOS items, nb-agentic-search: product work.
- pj-cs537-os: replaced by my-av for the data-pipeline signal.

Kafka, Spark, Snowflake, Delta Lake, Ansible, Chef, ECS are not in inventory and are not claimed. Terraform is in inventory skills but has no work bullet behind it.

## Page-fill check

- Compiled with tectonic on 2026-11-20: pages = 1.
- Bottom margin 25.92 pt; last content line yMax = 754.33 pt; unused height = 792 − 25.92 − 754.33 = 11.75 pt (pass, 0–12 pt).
- Visual check (rendered at 110 dpi): no empty strip, clipping, overlap, cramped text, or widows.
- No change: compiled as written and passed on the first try (a small strip remains, inside the 12 pt limit).

## Critique pass

- Opening verbs: Built (×2), Stood up, Cut, Root-caused, Set up, Led, Designed, Broke down, Engineered, Iterated, Developed (my-av), Automated.
- Cache bullet keeps "per user (13.2 MB each)" so the 10.9 MB shared copy reads as the win.
- Weakest line: Haddee mentoring; kept as fill.
