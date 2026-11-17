# DataVisor — Infrastructure Engineer, Junior / New Grad (Toronto) (14ABD92A86) — selection

JD focus: operate production infra (Kubernetes / EKS with Helm, AWS, Terraform, CI/CD, Prometheus + Grafana, on-call) and write Python / Go / Java / Bash tooling; help run Kafka, Flink, Spark, ClickHouse, MySQL. Wants Linux, containers, public cloud (AWS preferred), networking basics (DNS, TCP/IP, load balancing), how distributed systems fail. Nice: CE / EE background with hardware or systems knowledge, Terraform / GitHub Actions / Jenkins / ArgoCD / monitoring used for real, AI tools for automation. Workable account `datavisor-jobs`.

## NewsBreak title
Engineering Intern — infra JD; the title list names infra as the case for the official title. Heading plain "NewsBreak". Header city Toronto, ON (Canada-only posting).

## Used
- nb-eks-standup (day3 + image): production EKS with Helm and Jenkins on day 3, DNS → TLS → admission-policy chain, public-domain fix, two-stage amd64 image (JD: Kubernetes / Helm / AWS, DNS)
- nb-eks-standup (ArgoCD + gate): stale ArgoCD app pinned to v0.1.0 with prune / self-heal that would have wiped Jenkins deploys; ruff / pyright / pytest GitHub Actions gate after two tests sat red on main (JD nice-to-have: ArgoCD, GitHub Actions, Jenkins used for real)
- nb-eks-standup (7 CronJobs, HPA 2–4 at 70% CPU) + nb-cronjob-outage: scaling and "how distributed systems fail"
- nb-observability + nb-catalog-cache: Prometheus / Grafana on the EKS nodes (no metric or alert counts claimed); per-user cache key found as pod memory neared 512 MiB, 13.2 MB each → one 10.9 MB shared copy
- nb-llm-failure (infra): Redis Streams stall, unbounded reasoning loop, Helm env shadowing the code default
- nb-fastapi-backend: Python backend, 89 endpoints, ~1,450 offline tests, Motor fake reproducing the pre-4.4 `$meta` failure that killed a search leg behind HTTP 200 (written as "version-specific query failure")
- hd-lead-mvp + hd-langchain-apis; hd-mentor-process
- za-mock-interview + za-auth-db
- pj-jobbing: "use of AI or LLM tools to automate work"
- pj-wisconsin-autonomous: CE hands-on hardware nice-to-have
- pj-cs537-os (one fused line): Linux / C systems
- Skills: infra row first (Kubernetes (EKS), Helm, Docker, AWS, Terraform, Linux), CI/CD & monitoring second; MySQL first in data row; both AWS certifications kept
- Coursework: CMU Distributed Systems first; UW Operating Systems, Computer Architecture

## Skipped
- nb-agentic-search, nb-llm-pipeline, nb-morning-digest, nb-retired-detector: LLM product work
- iOS feature items, nb-third-party-proxy, nb-ads-max, nb-dramabreak-*, nb-jira-process: off-JD or six-bullet cap
- cm-psc, cm-nl-safety, pj-my-av, pj-codingplans, ld-ece-fellow: space; research does not fit the remaining ~13 pt

## Fit gaps (not claimed)
Kafka, Flink, Spark, ClickHouse, Go work (skill only), load balancing, on-call. Terraform is listed in Skills (it is in inventory/skills.md) but no bullet backs it; worth a ready answer if asked.

## Page-fill check
- 1 page; bottom margin 0.36in (25.92 pt) → content limit 766.08 pt
- iterations: 24.2 pt unused with widows → shortened the ArgoCD bullet, added cache sizes, Motor-fake clause and ZenAI user-testing clause → 12.9 pt with a "failure." widow → filled the backend bullet's third line with the HTTP 200 detail, itemsep 1.0 → 1.1 pt → 10.0 pt
- final: last content yMax 756.07 pt → unused 10.0 pt
- visual: no empty strip, no clipping, overlap, or cramped text

## Critique pass
- Weakest line: ZenAI web app; kept as fill, no infra item left unused
- Skills: "Kubernetes HPA" next to "Kubernetes (EKS)" was redundant → replaced with kubectl
- Numbers: cache sizes read as "10.9 MB copy instead of 13.2 MB each" so the per-user comparison is explicit
- Opening verbs: "Built" twice (backend, jobbing), "Led" twice (Haddee)
