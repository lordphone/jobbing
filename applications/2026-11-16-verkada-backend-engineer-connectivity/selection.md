# Selection — Verkada, Backend Engineer - Connectivity (Greenhouse 5296748007)

## NewsBreak title

**Backend Engineer Intern.** JD is backend services for devices ("Design clean APIs and implement them using Python and/or Go"). Heading plain "NewsBreak". Header city: Mountain View, CA (San Mateo is in the Bay).

## JD → items

| JD ask | Items |
|---|---|
| Launching products; production backend in Python | nb-ownership `believable`; nb-fastapi-backend `believable` |
| Deploy via Kubernetes; Linux networking | nb-eks-standup `day3` (production EKS on day 3; DNS → TLS → admission-policy chain blocking iOS on public networks; public domain fix) |
| Low-latency, high-throughput services | nb-catalog-cache `default` |
| High reliability | nb-cronjob-outage + nb-observability (Prometheus, Grafana) |
| Messaging to devices deployed in the field | nb-live-activities (APNs returns 200 while iOS drops a start push with no `aps.alert`; sender now raises; shared scoreboard widget) |
| Postgres, REST APIs, agile | hd-lead-mvp `agile`; hd-langchain-apis `short`; za-mock-interview + za-auth-db (PostgreSQL) |
| Embedded firmware, hardware | pj-wisconsin-autonomous `encoders` (NVIDIA Jetson) |
| Computer vision features | pj-my-av (CNN-GRU on video, streaming inference) |
| Linux / C systems | pj-cs537-os |

## Bullets

NewsBreak (6): nb-ownership; nb-fastapi-backend; nb-eks-standup `day3`; nb-catalog-cache; nb-cronjob-outage + nb-observability; nb-live-activities.
Haddee (2): hd-lead-mvp `agile`; hd-langchain-apis `short`.
ZenAI (1): za-mock-interview `sole` + za-auth-db.
Research (1): cm-psc `default` (3-DOF vehicle simulations; physical systems).
Projects (3): pj-wisconsin-autonomous `encoders`; pj-my-av; pj-cs537-os.
Skills: Python, Go first; PostgreSQL and Redis Streams in Backend & Data; Terraform and Kubernetes in Cloud & Infra; an Embedded & Vision row (NVIDIA Jetson, PyTorch, OpenCV, CUDA). Certifications kept.
Coursework: CMU Distributed Systems, Machine Learning, Foundations of Software Engineering. UW Operating Systems, Computer Architecture, Mobile Computing Laboratory, Algorithms.

## Skipped

- nb-llm-pipeline, nb-agentic-search: LLM product work; less relevant than device-facing and reliability work.
- za-demos-contracts: cut to fit the page after adding research.
- DynamoDB, Kafka, SQS: not in inventory, not claimed. Terraform is listed from skills.md but no bullet shows Terraform work.
- NGINX, Kubernetes HPA dropped from Skills to keep the row on one line; adding HPA to the EKS bullet spilled the page.

## Page-fill check

- 1 page. Bottom margin 0.36in (25.92 pt) → content limit 766.08 pt. Last content yMax 758.44 pt. **Unused 7.64 pt.**
- First build left 56 pt; fixed the Haddee widow ("matching."), unwrapped the Cloud row, and added the research section. One line spilled, so cut the ZenAI contracts bullet.
- Rendered at 70 dpi: no empty strip, clipping, overlap, or cramped text.

## Critique pass

- Weakest line: research (PSC). Kept: it is the only fill that fit, and physical-system simulation is closer to Verkada than the cut contracts line.
- Opening verbs: every bullet opens with a different verb. No widows.
- Live Activity line describes the failure in plain words ("without an alert payload") instead of `aps.alert`.
