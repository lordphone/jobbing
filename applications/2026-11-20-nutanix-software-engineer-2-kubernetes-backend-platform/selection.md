# Nutanix — Software Engineer 2 - Kubernetes Backend and Platform Engineering (Req 32959) — selection

JD focus: NKP AI Platform; Kubernetes CRDs / Operators / Controllers in Go, GPU-aware scheduling, MLOps integrations (Kubeflow, KServe, Ray, vLLM, Triton), Kubernetes internals, Linux / networking / container runtimes, Python; nice to have: AI agents, RAG, Prometheus / Grafana observability, APIs / microservices. Vancouver hybrid (3 days). Asks up to 3 years of experience with 1+ in distributed systems / cloud platforms.

## NewsBreak title
Backend Engineer Intern: the posting title is "Kubernetes Backend and Platform Engineering", and he was sole backend author. Heading plain "NewsBreak". Header city Toronto, ON (Canada-only posting).

## Used
- nb-eks-standup: day-3 production EKS (Helm, Jenkins), DNS / TLS / admission-policy chain, two-stage amd64 image (pymongo C extension SIGILL on arm64), stale ArgoCD app that would have wiped Jenkins deploys
- nb-llm-pipeline (believable + CronJob facts): personalized LLM alert pipeline as a Kubernetes CronJob, ~1,200 LLM calls/day, 11 days of production shadow, filler 34% → 4%
- nb-cronjob-outage: non-terminal ImagePullBackOff + Forbid concurrency, paired Job and scheduler deadlines (Kubernetes internals)
- nb-llm-failure (infra): Redis Streams stall killing an asyncio batch, unbounded reasoning loop, Helm env shadowing the code default
- nb-catalog-cache: per-user 13.2 MB cache near the 512 MiB pod limit → one shared 10.9 MB copy
- nb-fastapi-backend + nb-eks-standup (HPA facts) + nb-observability: 89 endpoints, 7 CronJobs, HPA 2–4 pods at 70% CPU, Prometheus / Grafana, ~1,450 offline tests
- hd-lead-mvp (directed) + hd-langchain-apis (llm) + hd-mentor-process, fused into one bullet
- za-mock-interview + za-auth-db
- pj-my-av (pipeline + training): GPU training on CUDA and Vertex AI, streaming inference
- pj-jobbing: agent orchestration with Claude Code (deploying AI agents)
- pj-codingplans: KV caching / quantization tests on LLM providers
- Skills: Go first, then Python; Kubernetes row (EKS, HPA, Helm, ArgoCD, Docker, AWS, GCP, Linux); Observability & CI row; AI & ML row (PyTorch, CUDA, Vertex AI, RAG, agents, Redis Streams); both AWS certifications kept
- Coursework: CMU Distributed Systems, Large Language Model Systems, Machine Learning; UW Operating Systems, Computer Architecture, Algorithms

## Skipped
- nb-agentic-search (RAG): NewsBreak is at the 6-bullet max; RAG stays in Skills only, backed by that inventory item
- Research (cm-psc, cm-nl-safety): off-JD
- iOS items, nb-ads-max, nb-dramabreak-*, nb-jira-process: off-JD
- Terraform in Skills: dropped (no concrete work behind it, and it caused a one-word row widow)

## Fit gaps (not claimed)
Go Kubernetes Operators / Controllers / CRDs, Cluster API, GPU scheduling, Kubeflow / KServe / Ray / vLLM / Triton, containerd internals, CNCF contributions. None added. He has Go in Skills but no Go work item.

## Page-fill check
- Compiled with tectonic: 1 page; bottom margin 0.36in (25.92 pt), so the content limit is 766.08 pt
- Last content yMax 765.72 pt, unused 0.36 pt (pass: 0 to 12 pt)
- First compile (coordinator, 2026-11-20): 1 page, unused -0.14 pt (ran into the bottom margin). Fix: fused the two Haddee bullets into one (hd-lead-mvp directed + hd-langchain-apis + hd-mentor-process: PR reviews, Git workflows, testing protocols). Recompiled: 1 page, unused 0.36 pt.
- Visual check (pdftoppm at 110 dpi): no empty strip, clipping, overlap, cramped text, or widow lines.

## Critique pass
- Weakest line: the fused Haddee bullet (four lines). Kept: it backs "developer-friendly APIs" and fixes the margin overrun.
- Opening verbs: Built ×2 (backend, jobbing). The alert pipeline opens with Shipped and ZenAI with Developed, to avoid a third and fourth Built.
- CronJob bullet first named activeDeadlineSeconds / startingDeadlineSeconds in code font; that caused a widow, so it now says "paired Job and scheduler deadlines".
- my-av draft said "trained" twice; reworded.
