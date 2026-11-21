# Selection — ServiceNow, Software Engineer, Agentic Systems - Moveworks (JB0077912)

Runtime infrastructure for Moveworks agents: orchestration state machine, lease-based sessions, SQS / Kafka pipelines, Python asyncio structured concurrency, OpenTelemetry, Redis / DynamoDB, gRPC. "This is not an ML role." Required: 0-2+ years of production backend / infra, strong Python or Go, systems with real traffic.

## NewsBreak title

**Backend Engineer Intern.** The JD is distributed backend / infrastructure ("This is not an ML role"). Heading plain "NewsBreak". Header city: Mountain View, CA (JD location).

## JD → items

| JD ask | Items |
|---|---|
| Production backend with real traffic | nb-ownership (sole backend author), nb-fastapi-backend (89 endpoints, ~1,450 offline tests), nb-swiftui-app (1,119 peak DAU), nb-observability |
| Agent orchestration across LLM calls and tool invocations | nb-agentic-search (fixed RAG turn 1, bounded tool loop: 3 hops, 4 calls/hop, 45 s; legs degrade to survivors; SSE) |
| Event-driven pipelines, delivery | nb-llm-pipeline (CronJob, ~1,200 LLM calls/day, ~2 min ingest to decision, decision log per item, 11-day shadow, filler 34% → 4%) |
| Python asyncio, fail-fast, cancellation; Redis | nb-llm-failure (stalled Redis Streams read killed an `asyncio.gather` batch; Langfuse traces; 16,384 ceiling; 2,048 cap vs p95 1,197) |
| Correctness / crash recovery in scheduled infra | nb-cronjob-outage (ImagePullBackOff + Forbid concurrency, paired deadlines) |
| Caching and state layers | nb-catalog-cache `default` |
| Observability | nb-observability (Prometheus, Grafana), Langfuse |

Not in inventory, so not claimed: SQS, Kafka, DynamoDB, OpenTelemetry, gRPC / protobuf, Socket.IO. Go is listed in Skills (inventory) but no bullet backs it.

## Bullets

NewsBreak (6): nb-ownership + nb-fastapi-backend + nb-swiftui-app (DAU) + nb-observability fused; nb-agentic-search (`grounded` / `design` facts); nb-llm-pipeline (CronJob, call volume, decision log, shadow); nb-llm-failure (Redis Streams + asyncio facts, `honest` token numbers); nb-cronjob-outage (plain-English mechanism); nb-catalog-cache `default`.
Haddee (2): hd-lead-mvp `agile`; hd-langchain-apis `llm` (shortened).
ZenAI (1): za-mock-interview `sole` + za-auth-db.
Research (1): cm-nl-safety (fill).
Projects (2): pj-jobbing (multi-agent orchestration with a validator that reruns failures), pj-codingplans.
Skills: Languages (Python, Go first); Backend & Data leads with asyncio and Redis Streams; Cloud & Infra adds CronJobs, Prometheus, Grafana, Langfuse; AI Agents row; Certifications kept.
Coursework: CMU Distributed Systems, Large Language Model Systems, Foundations of Software Engineering. UW Operating Systems, Algorithms, Computer Architecture.

## Skipped

- nb-dramabreak-stripe (idempotent webhook, 60 s stale-pending reclaim): matches the idempotency ask, but NewsBreak is at the 6-bullet max and the cache line covers the explicit "caching and state layers" item. First swap if a line is cut.
- nb-eks-standup, nb-third-party-proxy, nb-retired-detector, nb-jira-process, iOS / ads items: lower fit for distributed runtime work.
- hd-mentor-process, za-demos-contracts, cm-psc, pj-my-av, pj-wisconsin-autonomous, pj-cs537-os, ld-ece-fellow: lower fit or no room.

## Page-fill check

- Pages: 1
- Bottom margin: 25.92 pt (0.36 in, `shared/preamble.tex`)
- Last content yMax: 757.88 pt
- Unused height: 792 − 25.92 − 757.88 = 8.20 pt (pass, 0–12)
- Visual check (pdftoppm at 110 dpi): no empty strip, clipping, overlap or cramped text; no widows.
- Changes: First compile was one page with 21.61 pt unused. Extended the nb-llm-failure bullet with the cap-sizing fact: sized a 2,048-token cap against successful reads (p95 1,197) so it truncates none of them. Reliability of agent workers is a JD ask. No claim that the failure rate dropped after deploy. nb-dramabreak-stripe stays the first swap if a NewsBreak line is cut.

## Critique pass (source, then rendered page)

- Opening verbs: Designed ×2 (search agent, Haddee schemas); every other verb once.
- Numbers: 65% failure rate has its token context; 34% → 4% before/after; cache labeled per user; 1,119 is peak daily users.
- Tone: replaced "ImagePullBackOff + Forbid concurrency" with plain words ("a pod stuck pulling its image", "no-overlap policy").
- Weakest line: research (control / safety). Kept as fill; JD has no research ask.
- Widows: none on the rendered page. "Filler alerts" kept: it is the inventory's approved wording for the 34% → 4% metric.
