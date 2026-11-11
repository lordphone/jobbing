# Selection — Composio, Forward Deployed Engineer (New Grad)

## NewsBreak title

**Engineering Intern.** The JD is infra: Helm charts, upgrades, release train, rollback paths, k8s init ordering, CVE triage, RCAs. newsbreak.md: Engineering Intern for infra. Heading: plain "NewsBreak". Header city: Mountain View, CA (SF on-site).

## JD → items

| JD ask | Items |
|---|---|
| Helm, Kubernetes, upgrades, rollback paths | nb-eks-standup (`day3` + stale ArgoCD app pinning v0.1.0 + CI gate), nb-llm-failure (`infra`: Helm env shadowing the code default) |
| Debug across the stack; environments you don't control | nb-eks-standup (DNS → TLS → admission policy on a corp cluster), nb-cronjob-outage, nb-llm-failure |
| Write a clear RCA | nb-cronjob-outage, nb-llm-failure |
| Security surface, CVE triage, patching | nb-third-party-proxy, nb-jira-process (`audit`) |
| AI native, agents, MCP | pj-jobbing, pj-codingplans, hd-langchain-apis, za-mock-interview; MCP in Skills |
| Linux | Skills; pj-cs537-os |
| Postgres, auth | za-mock-interview + za-auth-db |

## Bullets

NewsBreak (6): nb-ownership `believable`; nb-eks-standup `day3`; nb-eks-standup ArgoCD + CI-gate facts; nb-llm-failure `infra` + Redis Streams stall; nb-cronjob-outage + nb-observability; nb-third-party-proxy + nb-jira-process `audit`.
Haddee (2): hd-lead-mvp `agile` + hd-mentor-process; hd-langchain-apis `llm`.
ZenAI (1): za-mock-interview + za-auth-db + za-demos-contracts.
Projects (4): pj-jobbing (incl. form agent never types passwords, submits only on explicit approval), pj-codingplans, pj-cs537-os, pj-wisconsin-autonomous (fill).
Skills: Cloud & Infra first (Kubernetes, Helm, kubectl, ArgoCD, Docker, Jenkins); Systems second (Linux, Bash, NGINX, GCP, Prometheus, Grafana, PostgreSQL); Certifications kept.
Coursework: CMU Distributed Systems, LLM Systems, Foundations of SE; UW Operating Systems, Computer Architecture, Algorithms.

## Skipped

- nb-agentic-search, nb-llm-pipeline, nb-morning-digest: LLM product work; the JD is deployment and operations.
- nb-catalog-cache, nb-server-driven-ui, nb-fastapi-backend: product backend; covered by nb-ownership and the EKS lines.
- nb-ads-max, nb-dramabreak-*, mobile items: lower fit.
- Temporal, kots/airgap, cloud secret managers: not in inventory; not claimed.

## Page-fill check

- 1 page. Bottom margin 0.36in (25.92 pt) → content limit 766.08 pt. Last content yMax ≈ 754.54 pt. Unused ≈ 11.54 pt.
- Rendered at 80 dpi: no empty strip, clipping, overlap, or cramped text.
## Critique pass

- Weakest line: Wisconsin Autonomous (hardware). Kept as fill; shows work in an environment he did not control.
- Opening verbs: Built ×2 after OS project changed to "Wrote".
- nb-llm-failure stated as root-caused, not fixed (no post-deploy confirmation). Redis line reworded to the fact (one stalled read killed an asyncio batch).
- Skills wraps fixed (moved GCP and Langfuse, dropped FastAPI/REST from the AI row).
