# Verkada — Backend Engineer — selection

## NewsBreak title
Backend Engineer Intern — JD title is "Backend Engineer" (services, APIs, data models); he was sole backend author. Heading plain "NewsBreak".

## Used
- nb-fastapi-backend + nb-ownership: sole backend author from the first commit; 89 REST endpoints over 26 MongoDB collections; ~1,450 offline tests gating CI ("services, APIs, data models", "testing")
- nb-swiftui-app scale + nb-third-party-proxy + nb-server-driven-ui: ~6,000 installs / 1,119 peak DAU served; nine integrations moved server-side; server-driven UI over 27 widget types ("support customer-facing product features", security)
- nb-eks-standup: production EKS on day 3 (Docker, Helm, Jenkins, HPA 2–4 pods); DNS / TLS / admission-policy chain ("infrastructure components", "production support")
- nb-catalog-cache: 25–30 requests → 1 call; per-user cache (13.2 MB each) → one shared 10.9 MB copy near the pod memory limit ("performance")
- nb-llm-pipeline (backend): Kubernetes CronJob, production shadow, 1.8 median sends/day (cap 2/day and 1/topic), filler 29% → 3% of devices
- nb-observability + nb-cronjob-outage + nb-llm-failure: Prometheus / Grafana; 5-day silent CronJob outage; 65% LLM-worker failure traced to a stalled Redis Streams read and an unbounded reasoning loop ("monitoring, and production support")
- hd-lead-mvp + hd-langchain-apis + hd-mentor-process: 2 bullets (schemas, REST APIs, code reviews)
- za-mock-interview + za-auth-db / za-demos-contracts: 2 bullets
- pj-cs537-os (OS / concurrency in C), pj-jobbing, pj-my-av (fill)
- Coursework: Distributed Systems first (JD: "scalable distributed backend systems"), Operating Systems first at UW

## Skipped
- nb-agentic-search, nb-morning-digest, nb-retired-detector: LLM product depth, less backend-systems signal than the picks above
- nb-live-activities, nb-ads-max, nb-app-store, nb-dramabreak-*, nb-coaching-marketplace: mobile / product
- nb-jira-process, nb-cross-dept, ld-ece-fellow: process / leadership
- cm-psc, cm-nl-safety: control research; a Research section would not fit and does less for this JD than projects
- pj-wisconsin-autonomous, pj-codingplans

## Fit gaps (no inventory backing, not claimed)
Microservices at "hundreds of thousands of devices" scale, control planes, firmware integration. Not added.

## Page-fill check
- 1 page; bottom margin 0.36in (25.92 pt) → content limit 766.08 pt
- first build 67.6 pt unused → added a second ZenAI bullet, a Data skills row, my-av; then fixed a widow and a wrapped skills row (25.7 pt); added server-driven UI to the SportsBreak bullet; an ArgoCD clause overflowed and was removed
- left at 12.25 pt with no inventory line short enough to fit → itemsep 0.7 → 0.75 pt
- final: last content yMax 754.28 pt → unused 11.8 pt
- visual: no empty strip, no clipping, overlap, or cramped text

## Critique pass
- Weakest line: my-av (ML, not backend); kept as fill
- Tone: "Served SportsBreak" → "Powered SportsBreak"
- Opening verbs: Built ×2 (backend, alert pipeline); no verb opens more than two bullets
- Widows: first backend bullet ended on "pytest)." → dropped the CronJob count from it (CronJobs appear in other bullets)
- Skills: removed "Kubernetes HPA" (wrapped the row; autoscaling is in the EKS bullet)
