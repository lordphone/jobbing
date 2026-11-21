# Selection — DoorDash, Software Engineer, Spark Platform

## NewsBreak title
**Engineering Intern** — the official title; the JD is platform infrastructure (Kubernetes, cluster lifecycle, scheduling, observability), where the rule says use it when no other title fits (for example infra).

## Used
- nb-ownership + nb-swiftui-app: bullet 1 (SportsBreak link).
- nb-eks-standup + nb-observability: bullet 2 (production EKS on day 3 with Helm and Jenkins, 7 CronJobs, HPA 2–4 pods at 70% CPU, two-stage amd64 image after pymongo's bson C extension SIGILLed on arm64, Prometheus from the EKS nodes + Grafana). JD: Kubernetes production operations, cluster/instance lifecycle, observability, autoscaling.
- nb-cronjob-outage: bullet 3 (empty tag → ImagePullBackOff → Job stayed Active → Forbid concurrency skipped every run; paired activeDeadlineSeconds / startingDeadlineSeconds). JD: "the failure modes that show up in multi-tenant clusters", scheduler behavior.
- nb-eks-standup (ArgoCD v0.1.0 prune/selfHeal, CI gate after two red tests on main): bullet 4. JD: reducing toil, safe rollout.
- nb-catalog-cache: bullet 5 (fan-out cut, per-user cache to shared copy near the 512 MiB limit). JD: resource efficiency, cost-aware placement.
- nb-llm-pipeline (as a Kubernetes CronJob, ~1,200 LLM calls/day, 11-day shadow before going live, filler 34% → 4%). JD: "bias toward incremental rollout, measurement".
- hd-lead-mvp, hd-langchain-apis (short), za-mock-interview + za-auth-db.
- cm-psc: research as fill.
- pj-my-av (pipeline variant: data pipeline over 33 hours of video) — closest inventory item to big-data processing.
- pj-cs537-os — C, pthreads, xv6 syscalls; systems fundamentals.
- Skills: Python, Go, Java, SQL first (JD: Python, Go, Scala, or Java; SQL fluency); Kubernetes & Cloud row; CI/CD & Monitoring; both AWS certs.
- Coursework: Distributed Systems, Data Science for SE, Machine Learning; Operating Systems, Computer Architecture, Algorithms.

## Skipped
- nb-llm-failure (Helm env shadowing) — next to add if the page is short.
- nb-agentic-search, nb-retired-detector — product/LLM logic, off-JD.
- iOS items, nb-jira-process — off-JD.
- pj-jobbing, pj-codingplans, cm-nl-safety, ld-ece-fellow — weaker fit.
- Terraform: in skills.md but no bullet backs it, so left off.

## Page-fill check

- Pages: 1. Bottom margin 0.36in (25.92 pt), so the content limit is 766.08 pt. Last content yMax 757.83 pt. **Unused 8.25 pt** (pass, 0–12).
- Visual check (rendered at 110 dpi): no empty strip at the bottom, no clipping, no overlap, no cramped text. Every skills row is on one line. No widows: the shortest last lines are four or more words.
- First compile was 2 pages: the Kubernetes & Cloud skills row wrapped to a second line. Dropped Linux from that row (no bullet backs it) and renamed the label "CI/CD & Observability" to "CI/CD & Monitoring" to narrow the label column; recompiled to 1 page.

## Critique pass
- Weakest line: the Haddee schemas/APIs line. Kept as the 1-line second Haddee bullet; nb-llm-failure is the replacement candidate if space allows.
- Opening verbs: Shipped, Stood up, Diagnosed, Found, Cut, Built, Led, Designed, Engineered, Developed, Built (my-av), Implemented — Built ×2.
- Jargon: ImagePullBackOff and Forbid concurrency are kept because this JD is written for Kubernetes operators; "pymongo's C extension crashed on arm64" replaces "SIGILL".
- Fit flag: the JD's core asks (operating Apache Spark at scale, Spark-on-Kubernetes operator, YuniKorn/Volcano/Kueue, Kubernetes controllers/operators, 2+ years operating production distributed systems) have no inventory evidence. This is the weakest of the three DoorDash fits.
