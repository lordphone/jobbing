# Selection — DoorDash, Software Engineer, ML Serving Platform

## NewsBreak title
**Backend Engineer Intern** — the JD is production services and infrastructure ("backend or systems programming language", "production services or infrastructure", latency-sensitive distributed services); he was the sole backend author.

## Used
- nb-ownership + nb-swiftui-app: bullet 1 (SportsBreak link, installs, DAU).
- nb-fastapi-backend + nb-eks-standup (HPA min 2 / max 4 at 70% CPU) + nb-observability: bullet 2. JD: "Improve Kubernetes deployment and autoscaling", metrics.
- nb-catalog-cache: bullet 3 (25–30 requests → 1 call with a 3-second per-source budget; per-user cache 13.2 MB → shared 10.9 MB near the 512 MiB pod limit). JD: latency, timeouts, resource efficiency.
- nb-agentic-search (hybrid retrieval, RRF, degrade to surviving legs, SSE). JD: failure handling, routing/retrieval, latency-sensitive services.
- nb-llm-failure (infra variant: Langfuse traces, Helm env shadowing the code default, 2,048 cap vs p95 1,197). JD: debugging production systems with operational data, tracing.
- nb-cronjob-outage: bullet 6. JD: on-call, Kubernetes failure handling.
- hd-lead-mvp, hd-langchain-apis (short), za-mock-interview + za-auth-db.
- cm-psc: research as fill.
- pj-my-av (streaming inference on CUDA / Vertex AI) — JD: model execution, GPU, inference.
- pj-codingplans (KV caching, long context, quantization testing) — JD: inference runtimes, open source models, validating behavior.
- Skills: Python, Go, Java, C first (JD lists Java, Kotlin, Go, C++, Python); Cloud & Infra with Kubernetes HPA; observability row; ML & Backend; both AWS certs.
- Coursework: Distributed Systems, Machine Learning, LLM Systems; Operating Systems, Computer Architecture, Algorithms.

## Skipped
- nb-llm-pipeline — LLM product logic, less about serving infra; next to add if the page is short (the "backend" approved line).
- nb-agentic-search agent loop / entity resolution — product-side search, less serving-relevant.
- nb-third-party-proxy, nb-jira-process, iOS items — off-JD.
- pj-jobbing, pj-cs537-os, cm-nl-safety, ld-ece-fellow — weaker fit than the chosen lines.

## Page-fill check

- Pages: 1. Bottom margin 0.36in (25.92 pt), so the content limit is 766.08 pt. Last content yMax 758.44 pt. **Unused 7.64 pt** (pass, 0–12).
- Visual check (rendered at 110 dpi): no empty strip at the bottom, no clipping, no overlap, no cramped text. Every skills row is on one line. No widows: the shortest last lines are four or more words.
- No changes needed after the first compile.

## Critique pass
- Weakest line: the PSC research bullet (no serving relevance); kept as fill. Swap for nb-llm-pipeline if a line frees up.
- Opening verbs: Built ×2, Diagnosed ×1, Root-caused ×1, Shipped, Cut, Led, Designed, Engineered, Developed, Trained, Building. Changed the Langfuse bullet from "Diagnosed" to "Root-caused" so Diagnosed opens one bullet, and shortened it to two lines (it was estimated at three with a near-empty last line).
- Numbers: 512 MiB gives the cache its scale; 2–4 pods at 70% CPU is the HPA config; p95 1,197 is the comparison for the 2,048 cap.
- Dropped ArgoCD from the Cloud & Infra row so the row fits one line (no bullet uses it here).
- Flag: JD asks for 2+ years building production services; internships only.
