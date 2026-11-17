# H2O.ai — Software Engineer (Austin, TX; remote US) — selection

Same JD as the Seattle posting (2026-11-16-h2o-ai-software-engineer-seattle); the two resumes have the same content.

## NewsBreak title
Full-Stack Engineer Intern — JD: "We are looking for a full-stack Software Engineer", "hands-on full-stack engineer with experience building backend services and web applications". Heading plain "NewsBreak". Header city Mountain View, CA (remote US role; Austin is not a header option).

## Used
- nb-fastapi-backend + nb-ownership: backend from first commit, 89 REST endpoints, 7 CronJobs, AWS EKS, sole backend author, ~1,450 offline tests gating merges ("backend services and APIs in Python", "well-tested code")
- nb-jira-process: 34 contract-first API specs, ~10,000 lines of engineering docs ("translate requirements into technical specifications", "clear documentation")
- nb-eks-standup: production EKS on day 3 with Helm and Jenkins, two-stage amd64 image because pymongo's bson C extension SIGILLs on arm64 (JD: "multi-architecture builds (x86 and ARM)"), GitHub Actions ruff / pyright / pytest gate after two tests were red on main while Jenkins only built the image ("CI/CD pipelines (GitHub Actions, Jenkins)")
- nb-cronjob-outage + nb-observability: 5-day silent CronJob outage, non-terminal ImagePullBackOff, job + scheduler deadlines; Prometheus on the EKS nodes, Grafana dashboards ("monitor application performance, troubleshoot issues")
- nb-catalog-cache: per-user cache 13.2 MB → shared 10.9 MB near the 512 MiB pod limit; 25–30 client requests → one backend call ("optimize systems for reliability and efficiency")
- nb-ownership + nb-third-party-proxy: SportsBreak, ~6,000 installs, nine integrations server-side, zero credentials in the app (security)
- nb-llm-pipeline (believable): LLM scoring pipeline, 11-day production shadow, filler 34% → 4% ("scoring models in production", "LLM-based systems")
- hd-lead-mvp + hd-mentor-process: React / Next.js / FastAPI / Supabase on GCP App Engine, PR reviews ("code reviews", "React")
- hd-langchain-apis: database schemas and REST APIs
- za-mock-interview + za-auth-db, za-demos-contracts: PostgreSQL, sole engineer, client work ("customer-facing")
- pj-my-av: PyTorch training on CUDA and GCP Vertex AI ("ML/AI experience, including training")
- pj-jobbing: agentic system ("familiarity with LLM-based or agentic systems")
- pj-cs537-os: C, pthreads, mutexes, condition variables ("concurrency", "CS fundamentals")
- Coursework: CMU Distributed Systems, Machine Learning, Foundations of SE; UW Operating Systems, Algorithms, Software Engineering
- Skills: Languages lead with Python, Go, Java (the JD's three backend languages); Cloud & CI/CD row with Kubernetes, Docker, Helm, Jenkins, GitHub Actions; Backend & Web with PostgreSQL and React

## Skipped
- iOS-only items (nb-swiftui-app, nb-server-driven-ui, nb-live-activities, nb-ads-max, nb-app-store), nb-dramabreak-*: not this JD
- nb-agentic-search, nb-llm-failure, nb-morning-digest: alert pipeline already covers production LLM scoring; NewsBreak capped at 6
- cm-psc, cm-nl-safety: research less relevant than the ML project; no room
- pj-codingplans, pj-wisconsin-autonomous, ld-ece-fellow

## Fit gaps (not claimed)
gRPC, TypeScript web UI work at NewsBreak, Azure, FedRAMP / air-gapped environments, Spark, Driverless AI / H2O-3, security clearance, message queues (Redis Streams only appears in another team's pipeline).

## Page-fill check
- iterations: first build 27.4 pt unused with four widows → filled widowed lines with specs/docs, Prometheus detail, GitHub Actions gate tools → 39.8 pt → added jobbing project → 12.25 pt → itemsep 0.7 → 0.75 pt and shorter project verbs
- final: 1 page; bottom margin 0.36in (25.92 pt) → content limit 766.08 pt; last content yMax 754.28 pt → unused 11.8 pt
- visual: no empty strip, clipping, overlap, or cramped text

## Critique pass
- Weakest line: ZenAI contracts bullet; kept as the only customer-facing line (JD: "communication with customers")
- Opening verbs: "Built" ×1 left after renaming project verbs (Trained, Created, Wrote) and "Designed" on the alert pipeline; Designed ×2, others unique
- Widows fixed: backend bullet ("pyright, pytest)."), EKS bullet ("red on main."), outage bullet ("dashboards."), Cloud skills row
- "a feed" kept generic rather than the internal name "World tab"
