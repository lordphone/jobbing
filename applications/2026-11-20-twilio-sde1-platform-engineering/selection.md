# Selection — Twilio, Software Engineer - Platform Engineering (SDE 1), Remote US (Greenhouse 8385593)

## NewsBreak title

**Engineering Intern.** Infra / Kubernetes platform role; the inventory says to use the official title for infra. Heading: plain "NewsBreak". Header city: Mountain View, CA (same as the earlier Twilio Platform Access application; note the posting cannot hire in CA, CT, NJ, NY, PA, WA).

## JD → items

| JD ask | Items |
|---|---|
| Lifecycle management of cloud Kubernetes (EKS) | nb-eks-standup (EKS day 3, DNS/TLS/admission-policy chain, 7 CronJobs, HPA 2–4 at 70% CPU, two-stage amd64 image) |
| Troubleshoot platform issues, improve reliability | nb-cronjob-outage; nb-llm-failure `infra` |
| GitOps / ArgoCD (desired) | ArgoCD stale-app catch (prune + self-heal) from nb-eks-standup |
| Container / kernel security (CVEs) | nb-third-party-proxy (zero third-party API keys in the binary). No CVE work in inventory; not claimed |
| Terraform, IaC, YAML | Helm (nb-eks-standup); Terraform in skills only |
| Go and Shell | Go, Bash in skills only; no work bullet claims Go |
| AI-assisted dev tools (desired) | pj-jobbing (Claude Code); skills row |
| OS, networking, distributed systems (desired) | pj-cs537-os; UW Operating Systems, Computer Architecture; CMU Distributed Systems; DNS/TLS bullet |

## Bullets

NewsBreak (6): nb-eks-standup `day3`; nb-cronjob-outage; ArgoCD + amd64 image (nb-eks-standup); CronJobs + HPA + CI gate + nb-observability; nb-llm-failure (Helm env, token cap, Redis Streams stall); nb-fastapi-backend + nb-third-party-proxy.
Haddee (2): hd-lead-mvp; hd-mentor-process.
ZenAI (1): za-mock-interview + za-auth-db.
Projects (3): pj-jobbing (with the form-filling guardrails); pj-cs537-os; pj-wisconsin-autonomous `encoders`.
Skills: Go and Bash first (JD required); Kubernetes & IaC row; certifications kept.

## Skipped

- nb-llm-pipeline, nb-agentic-search, iOS items: product work, not platform.
- hd-langchain-apis, za-demos-contracts: lower fit than the OS / embedded lines.
- nb-catalog-cache: memory fix is relevant but the page was full.

## Page-fill check

- Compiled with tectonic on 2026-11-20: pages = 1.
- Bottom margin 25.92 pt; last content line yMax = 765.06 pt; unused height = 792 − 25.92 − 765.06 = 1.02 pt (pass, 0–12 pt).
- Visual check (rendered at 110 dpi): no empty strip, clipping, overlap, cramped text, or widows.
- No change: compiled as written and passed on the first try.

## Critique pass

- Opening verbs: Stood up, Fixed, Caught, Ran, Root-caused, Built, Led, Broke down, Engineered, Automated, Implemented, Integrated. None repeats.
- HPA numbers given as "2 to 4 pods at 70% CPU", which reads without background.
- Weakest line: Wisconsin Autonomous; kept as fill because it shows hardware/Linux-adjacent work and no stronger unused platform fact remained.
