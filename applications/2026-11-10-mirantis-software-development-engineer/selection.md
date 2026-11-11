# Selection — Mirantis, Software Development Engineer (744000160982204)

## NewsBreak title

**AI Engineer Intern.** The posting title is generic ("Software Development Engineer"), but the work is AI-driven tools: LLM test agents, model evaluation, LLM-assisted root-cause analysis, applied ML on telemetry. Heading: plain "NewsBreak". Header city: Mountain View, CA (US remote).

## JD → items

| JD ask | Items |
|---|---|
| LLM applications: agentic loops, tool use, model evaluation | nb-agentic-search (fixed RAG turn 1, bounded tool loop ≤3 hops / 5 tools / 45s, native tool calling verified against the live gateway) |
| Evaluate models with repeatable scenarios; measure detection quality against labeled sets | nb-llm-pipeline (11-day production shadow, 4,100+ decision rows, 34% → 4%, 127-alert holdout) |
| LLM-assisted root-cause analysis | nb-llm-failure (`infra`: Langfuse traces, Helm env shadowing the code default) |
| Observability: Prometheus, Grafana; alerting | nb-observability, nb-cronjob-outage |
| Kubernetes, Helm, CI pipelines, container images | nb-eks-standup (EKS day 3, Helm, Jenkins, GitHub Actions gate, ArgoCD), nb-llm-pipeline (CronJob) |
| Test runs safe against live systems; reproducible defects | nb-fastapi-backend `regression` (Motor fake reproduces a production failure hidden behind HTTP 200) |
| Review step before writing to shared systems | pj-jobbing (validators rerun failing agents; form agent submits only after an explicit yes) |
| Python + ML framework | pj-my-av (PyTorch), cm-psc, cm-nl-safety |
| TypeScript, MCP, Docker, Git | Skills (all in inventory/skills.md) |
| Anomaly detection / time-series forecasting, browser automation / E2E frameworks, VictoriaMetrics / OpenTelemetry | not in inventory; not claimed |

## Bullets

NewsBreak (6): nb-llm-pipeline `backend` / `shadow` + holdout; nb-agentic-search `grounded` facts; nb-llm-failure `infra`; nb-observability + nb-cronjob-outage; nb-eks-standup; nb-fastapi-backend + `regression`.
Research (2): cm-psc `default`; cm-nl-safety `default`.
Haddee (1): hd-lead-mvp + hd-langchain-apis. ZenAI (1): za-mock-interview + za-demos-contracts `contracts`.
Projects (2): pj-jobbing (agents, validation, human-approval gate), pj-my-av `pipeline` + `training`.
Skills: Languages first (Python, TypeScript per JD); AI & ML second (tool calling / agents, MCP, RAG, Langfuse, PyTorch); Infra row for Kubernetes / Helm / Prometheus / Grafana / CI. Certifications kept.
Coursework: CMU LLM Systems, Machine Learning, Distributed Systems. UW LLMs in Practice, Operating Systems, Algorithms.

## Skipped

- nb-ownership, nb-swiftui-app, nb-live-activities, nb-ads-max, nb-app-store, nb-server-driven-ui: mobile product work.
- nb-retired-detector: overlaps the pipeline evaluation story.
- nb-catalog-cache, nb-third-party-proxy: lower fit than infra / observability.
- Second Haddee / ZenAI lines, pj-codingplans: lower fit than research and the two projects.

## Constraints

- nb-llm-failure: states the diagnosis, not a confirmed fix (no post-deploy confirmation).
- nb-cronjob-outage: fixed the mechanism; no CronJob success metrics claimed (Prometheus bullet does not say it caught the outage).
- Anomaly detection / time-series forecasting is a required qualification ("at least one of") and is not in inventory. Flagged.

## Page-fill check

- 1 page. Bottom margin 0.36in (25.92 pt) → content limit 766.08 pt. Last content yMax 754.12 pt. Unused 11.96 pt.
- First build left 40 pt; added the PSC research bullet and the 11-day / holdout evaluation detail to the pipeline bullet.
- Rendered at 80 dpi: no empty strip, clipping, overlap, or wrapped Skills rows.

## Critique pass

- Tone: "filler" rewritten as "alerts on non-events".
- Line break split "(5" from "tools"; tied with non-breaking spaces.
- Opening verbs: Built ×3 → jobbing changed to "Orchestrated". Now Built ×2, Developed ×2.
- Weakest line: PSC research (control theory). Kept as fill: it is ML-adjacent modeling under uncertainty, and no stronger unused item fits the JD.
