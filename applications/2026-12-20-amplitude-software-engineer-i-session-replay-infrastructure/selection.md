# Selection — Amplitude, Software Engineer I, Session Replay - Infrastructure

## NewsBreak title

**Backend Engineer Intern** — "services and pipelines for replay ingestion, processing, storage, and retrieval", "backend services, data pipelines, storage systems". The work is services and pipelines, which matches his sole-backend-author role. Plain "NewsBreak" heading. Header city Toronto, ON (Vancouver-only, Canada).

## Items used

- nb-llm-pipeline: ingest → embed → score → dedupe in one Kubernetes CronJob (~2 min), 11-day production shadow, low-value alerts 34% → 4%. "Ingestion, processing", "event processing".
- nb-fastapi-backend + nb-ownership + nb-swiftui-app (installs): 89 REST endpoints, 7 CronJobs, ~1,450 offline tests gating CI.
- nb-catalog-cache: cache keyed per user (13.2 MB each) → one 10.9 MB shared copy near the memory limit; 25–30 requests → 1. "Performance, reliability, latency, and infrastructure cost".
- nb-eks-standup + nb-observability + nb-swiftui-app (72-event Amplitude catalog): "monitoring, dashboards", "AWS, Kubernetes, observability tools". Amplitude analytics on a resume to Amplitude.
- nb-cronjob-outage + nb-llm-failure: "incident follow-up", "production troubleshooting". "Fixed" only for the CronJob; "traced" for the LLM pipeline (no post-deploy result).
- nb-agentic-search (retrieval legs degrade to survivors) + nb-third-party-proxy (zero third-party credentials in the iOS binary): fault tolerance; "privacy, access-control".
- hd-lead-mvp + hd-mentor-process; hd-langchain-apis. za-mock-interview + za-auth-db; za-demos-contracts.
- pj-my-av ("pipeline" facts: shuffling, temporal windowing, frame processing): "high-volume data pipelines". pj-jobbing. pj-cs537-os: systems fundamentals (C, pthreads, xv6 syscalls; no speedup or kernel-threading claim). cm-nl-safety: fill, LLMs (replay feeds AI products).
- Coursework: Distributed Systems, Data Science for Software Engineering, Software Refactoring; Operating Systems, Algorithms, Computer Architecture.

## Skipped / gaps

- Not in inventory, not claimed: S3, GraphQL, rrweb, Go services at scale beyond listing the language.
- Retention / deletion workflows: no inventory fact. The closest are the credential migration and the search's client-held conversation state (no PII at rest); only the credential migration printed.
- nb-retired-detector, nb-server-driven-ui, iOS / ads / Stripe / Jira items: off-JD. China Unicom left off (default rule).
- Skills dropped for space and fit: Terraform, Jenkins (still in a bullet), Pydantic, asyncio, GCP.

## Verification

- tectonic → 1 page, Letter 792 pt. Bottom margin 25.92 pt. Last content yMax 762.96 pt → 3.12 pt unused (passes).
- Rendered and viewed: no clipping, overlap, or empty strip.

## Critique pass

- CMU coursework wrapped with "Engineering" alone on a line: swapped Foundations of Software Engineering for Software Refactoring.
- Cloud and Data skills rows each spilled one or two items: trimmed to one line each, then refilled the page with the CMU research line and an AI & LLMs skills row (Langfuse is LLM observability).
- Opening verbs: "Fixed" twice, "Built" twice, "Designed" twice; no verb more than twice.
- Weakest line: the research line (control/LLM work, not infra). Kept as fill after infra-relevant inventory was used.
