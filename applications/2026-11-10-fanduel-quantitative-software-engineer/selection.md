# Selection — FanDuel, Quantitative Software Engineer (Greenhouse 8348296)

## NewsBreak title

**Backend Engineer Intern.** The JD asks for "building services with a modern OOP language", relational databases, CI/CD, containers and orchestration, on a trading team working with quantitative analysts. Heading: plain "NewsBreak". Header city: Mountain View, CA (Jersey City posting; matches earlier Jersey City applications).

## JD → items

| JD ask | Items |
|---|---|
| Build, test, deploy, monitor services; CI/CD (GitHub Actions) | nb-fastapi-backend (`believable`, GitHub Actions gate), nb-eks-standup |
| Quant / price modeling, statistics | nb-llm-pipeline (per-topic percentile against a rolling 7-day score distribution, 4,100+ shadow decision rows), nb-llm-failure (binomial model 49–66% vs observed 65%), cm-psc + cm-nl-safety (Bayesian estimators) |
| Efficient memory / CPU use | nb-catalog-cache (13.2 MB per user → one shared 10.9 MB copy, 512 MiB pod) |
| Docker, Kubernetes, Helm | nb-eks-standup (Helm, Jenkins, two-stage amd64 image) |
| Root cause, operational excellence, on-call | nb-cronjob-outage, nb-eks-standup `day3`, nb-llm-failure |
| Document code and designs | nb-jira-process (34 contract-first API specs, ~10,000 lines of docs) |
| Relational databases | za-mock-interview (PostgreSQL), hd-langchain-apis (schemas) |
| Lower-level memory, C | pj-cs537-os |
| US sports platforms | SportsBreak named in the backend bullet |

## Bullets

NewsBreak (6): nb-fastapi-backend `believable` + SportsBreak; nb-llm-pipeline (percentile scoring, shadow); nb-llm-failure (Langfuse + binomial); nb-catalog-cache; nb-eks-standup; nb-cronjob-outage + nb-jira-process.
Haddee (1): hd-lead-mvp + hd-langchain-apis (schemas, REST APIs) + hd-mentor-process.
ZenAI (1): za-mock-interview `with-auth`.
Research (1): cm-psc + cm-nl-safety Bayesian estimators.
Projects (2): pj-cs537-os, pj-my-av (fill).
Skills: Infra row lists Kubernetes, Docker, Helm, Terraform, GitHub Actions; Data & Quant row lists relational DBs, NumPy, Bayesian estimation.
Coursework: CMU Distributed Systems, Machine Learning, Data Science for SE. UW Algorithms, Operating Systems, Computer Architecture.

## Skipped

- nb-ownership as its own bullet: folded into the backend bullet (SportsBreak link) to keep six.
- nb-agentic-search, nb-morning-digest, nb-swiftui-app, nb-ads-max: product / mobile work, lower fit.
- za-demos-contracts, second Haddee line: space; research and C coursework fit a quant role better.
- pj-jobbing, pj-codingplans: lower fit than the C and ML projects.

## Constraints

- 3+ years of industry experience is "preferred"; he has internships only. Flagged.
- C#, C++, Rust, Kafka, BuildKite: not in inventory, not claimed.

## Page-fill check

- 1 page. Bottom margin 0.36in (25.92 pt) → content limit 766.08 pt. Last content yMax 758.20 pt. Unused 7.88 pt.
- Rendered at 70 dpi: no empty strip, clipping, or overlap.

## Critique pass

- LLM-failure bullet had four numbers (65%, 49–66%, 2,048, 1,197); cut to two (rate and binomial prediction) and removed the "successful reads." widow.
- "filler alerts" → "non-event alerts".
- Opening verbs: Built ×2, Fixed ×2; OS project changed to "Wrote" (a third "Built"; "Implemented" spilled a line).
- Left the backend bullet's "(ruff, pyright, pytest)." last line: four words, names the CI gate tools the JD cares about.
