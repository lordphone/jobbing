# Selection — D. E. Shaw, Quant Systems: Systems Developer (New York) (5739)

## NewsBreak title

**Engineering Intern.** Infra / systems JD (OS platforms, workload scheduling, fleet management, kernel and network tuning, metrics collection); the title list says use the official title for infra. Heading: plain "NewsBreak". Header city: New York, NY (New York–only posting).

## JD → items

| JD ask | Items |
|---|---|
| Workload scheduling, fleet / OS platforms | nb-eks-standup (EKS day 3, amd64 image), nb-cronjob-outage (CronJob scheduling deadlines), nb-fastapi-backend (7 CronJobs) |
| Networking | nb-eks-standup `day3` (DNS / TLS / admission policy for iOS clients on public networks) |
| Performance tuning, memory | nb-catalog-cache (per-user key, 512 MiB pod limit) |
| Distributed debugging | nb-llm-failure `infra` (Redis Streams stall, asyncio batch, Langfuse, Helm env shadowing) |
| Metrics collection and data mining analysis | nb-observability (Prometheus on EKS nodes, Grafana), nb-llm-pipeline (4,100+ logged decisions in shadow) |
| Python, Golang | Skills (Python, Go, C) |
| Linux, kernel, OS | pj-cs537-os (pthreads, xv6 syscalls), UW Operating Systems, Computer Architecture |
| GPU / hardware environments | pj-my-av (CUDA, Vertex AI), pj-wisconsin-autonomous (Jetson) |
| HPC, clustered file systems, Rust | not in inventory; not claimed |

## Bullets

NewsBreak (6): nb-eks-standup `day3` + amd64 image fact; nb-cronjob-outage; nb-catalog-cache (never hit, per-user key, 512 MiB); nb-llm-failure `infra` + Redis Streams / asyncio; nb-fastapi-backend `believable` + nb-ownership (sole backend author) + nb-observability; nb-llm-pipeline `backend` / `shadow` (CronJob, ~1,200 LLM calls/day, 4,100+ rows, 34% → 4%).
Haddee (1): hd-lead-mvp `agile` + hd-langchain-apis (schemas, REST APIs) + hd-mentor-process (PR reviews).
ZenAI (1): za-mock-interview `sole` + za-auth-db.
Research (1): cm-psc `default` (fill; simulation / stochastic systems).
Projects (3): pj-cs537-os, pj-my-av, pj-wisconsin-autonomous `encoders`.
Skills: Languages Python, Go, C, Bash, SQL; Systems & Infra with Linux first. Certifications kept.
Coursework: CMU Distributed Systems, Data Science for SE (data analysis), Machine Learning. UW Operating Systems, Computer Architecture, Algorithms.

## Skipped

- nb-agentic-search, nb-morning-digest: LLM product, not systems.
- nb-swiftui-app, nb-server-driven-ui, nb-live-activities, nb-app-store, nb-ads-max, nb-dramabreak-*: mobile.
- nb-third-party-proxy, nb-jira-process, nb-cross-dept, nb-coaching-marketplace: lower fit.
- pj-jobbing, pj-codingplans, ld-ece-fellow: lower fit than the OS / GPU / hardware projects.

## Page-fill check

- 1 page. Bottom margin 0.36in (25.92 pt) → content limit 766.08 pt. Last content yMax 766.03 pt. Unused 0.05 pt.
- itemsep at the preamble default 0.5pt (template's 0.7pt spilled by under 1 pt).
- Rendered at 80 dpi: no empty strip, clipping, or overlap.

## Critique pass (own pass + sonnet second opinion, checked against inventory)

- Verbs: "Built" opened four bullets; now ZenAI "Engineered", OS "Wrote", pipeline "Designed". Diagnosed ×1 opener.
- Reviewer: cache "13.2 MB → 10.9 MB" read as a weak gain → rewritten to lead with "could never hit", sizes dropped.
- Reviewer: jargon → "admission-policy chain" now "why iOS clients on public networks could not connect through DNS, TLS, and an admission policy"; "Forbid concurrency policy" → "no-overlap policy"; "production shadow" → "shadow mode on production traffic".
- Reviewer: Skills → dropped CronJobs (redundant with Kubernetes), CI/CD, Java, Swift; regrouped rows.
- Not applied: reviewer's "weakest line = Haddee / research". They are 1–2 line fill after the six NewsBreak bullets; no stronger unused systems item exists in inventory. Kept "filler alerts" (approved inventory term; before → after context given).
- Widow "4%." removed. No HPC / Rust / file-system claims (not in inventory).

## Flags

- Tier 1. $200K–$250K base. Degree "or comparable experience of up to five years". No sponsorship language.
