# Mirantis — Software Engineer, Backend (Go) (744000162186029) — selection

JD focus: new grad on k0rdent AI (multi-tenant control plane for enterprise GPU infrastructure). Go services, database schemas, REST endpoints; unit / integration / end-to-end tests on every change; debug from an API response through service code and workflow orchestration down to a Kubernetes cluster; internal tooling and client SDKs; code review; documentation. Wants CS fundamentals incl. concurrency and networking, a backend language and willingness to learn Go fast, SQL, Git / CLI / Linux, self-driven building, testing instinct. Nice: Go, Docker / kubectl / Helm, AWS / GCP, REST, CI/CD (GitHub Actions), AI/ML infra, Python for testing and tooling, systems coursework. Must have: authorization to work in the United States. Raleigh, NC or Remote US.

## NewsBreak title
Backend Engineer Intern — JD title "Software Engineer, Backend (Go)"; sole backend author. Heading plain "NewsBreak". Header city Mountain View, CA (Raleigh / Remote US, no Bay office named; default).

## Used
- nb-fastapi-backend (+ Motor fake regression): 89 REST endpoints, ~1,450 offline tests gating CI, fake that reproduces the version-specific query failure behind HTTP 200 (JD: tests on every change, "how you know your code works")
- nb-eks-standup (day3): EKS with Helm and Jenkins on day 3, DNS → TLS → admission-policy debugging (JD: networking, debugging down to the cluster)
- nb-eks-standup (CronJobs, HPA) + nb-cronjob-outage: Kubernetes workload failure mode, fixed with paired deadlines (JD: workflow orchestration down to a Kubernetes cluster)
- nb-llm-failure (infra): Redis Streams stall in an asyncio batch, unbounded reasoning loop, Helm env shadowing the code default (JD: debug across the stack, concurrency; AI infra interest)
- nb-observability + nb-catalog-cache: Prometheus / Grafana, per-user cache key → one 10.9 MB shared copy vs 13.2 MB each
- nb-eks-standup (gate) + nb-jira-process: GitHub Actions gate after two red tests on main, 34 API specs, ~10,000 lines of docs (JD: CI, documentation "so the next person does not have to rediscover")
- hd-lead-mvp + hd-langchain-apis (schemas and REST APIs); hd-mentor-process (PR reviews → JD code review)
- za-mock-interview + za-auth-db
- pj-cs537-os (expanded with mutex / condition-variable detail): concurrency and systems coursework
- pj-jobbing: self-driven building, Python tooling
- pj-wisconsin-autonomous: fill, hardware / systems
- Skills: Go first in Languages (listed in inventory/skills.md; no bullet backs Go work), Kubernetes row second (kubectl, Helm, Docker named in JD); both AWS certifications kept
- Coursework: CMU Distributed Systems, Large Language Model Systems (AI infra), Foundations of SE; UW Operating Systems, Algorithms, Computer Architecture

## Skipped
- nb-agentic-search, nb-llm-pipeline, nb-morning-digest: LLM product work; six-bullet cap
- iOS items, nb-third-party-proxy, nb-dramabreak-*: off-JD
- cm-psc, cm-nl-safety, pj-codingplans, ld-ece-fellow: space

## Fit gaps (not claimed)
No Go work in inventory (skill row only); no SDK, OpenAPI, GPU, or end-to-end tests against real clusters. Work authorization: JD says "Authorization to work in the United States" is a must-have; he is a Canadian citizen and would need sponsorship / TN / OPT.

## Page-fill check
- final: 1 page; bottom margin 0.36in (25.92 pt) → content limit 766.08 pt; last content yMax 756.98 pt → unused 9.10 pt
- first compile: 1 page, 27.29 pt unused (short)
- added the ZenAI user-testing clause (za-auth-db: iterated AI scoring and UI from user-testing sessions) and set itemsep 1.1 pt (as on the DataVisor resume) → 9.10 pt
- visual pass found a widow on the EKS bullet ("fix.") → added "built a two-stage amd64 image after pymongo's C extension crashed on arm64" (nb-eks-standup), unused unchanged at 9.10 pt
- visual (110 dpi render): no empty strip, clipping, overlap, or cramped text; no widows

## Critique pass
- Weakest line: Wisconsin Autonomous; first to cut if the page spills, or swap for the codingplans line.
- Opening verbs: Built ×2 (backend, jobbing), Led ×2 (Haddee), others unique.
- Go: no bullet claims Go work; flagged as an interview question ("how fast would you be productive in Go").
