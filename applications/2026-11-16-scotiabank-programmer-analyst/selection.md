# Selection — Scotiabank, Programmer Analyst, GBME Risk Technology (Req 269167)

## NewsBreak title

**Software Engineering Intern.** Generalist programmer-analyst JD (SQL, data processing, batch workflows, testing, troubleshooting, deployment), not specifically backend APIs. Heading plain "NewsBreak". Header city: Toronto, ON (Toronto-only posting).

## JD → items

| JD ask | Items |
|---|---|
| Data-processing routines, batch workflows, job scheduling | nb-fastapi-backend (7 Kubernetes CronJobs); nb-llm-pipeline (scheduled job, one decision row per item, 4,100+ rows in shadow, filler 34% → 4%) |
| Investigate production issues with logs, root-cause analysis | nb-cronjob-outage; nb-llm-failure `infra` (65% failure, Langfuse traces, Helm env shadowing code default) |
| Automated deployment, CI/CD, modernisation to "faster, safer upgrades" | nb-eks-standup (production EKS on day 3 with Helm, Jenkins; ruff/pyright/pytest gate added after two tests were red on main) |
| Unit testing | ~1,450 offline tests (nb-fastapi-backend) |
| Jira, Confluence, technical documentation | nb-jira-process `default` (Jira backlog, 34 API specs, ~10,000 lines of docs, onboarded second engineer) |
| SQL, relational databases | Haddee schemas (hd-langchain-apis), ZenAI PostgreSQL (za-mock-interview), Skills row |
| Agile SDLC, code reviews | hd-lead-mvp `agile`; hd-mentor-process (PR reviews, Git workflows, testing protocols) fused with hd-langchain-apis |
| Unix/Linux, shell scripting, C | Skills (Linux, Bash, C); pj-cs537-os |
| Business stakeholders | za-demos-contracts `contracts` |

## Bullets

NewsBreak (6): nb-fastapi-backend (SportsBreak hyperlinked here, since there is no iOS bullet); nb-llm-pipeline (batch framing); nb-cronjob-outage; nb-llm-failure `infra`; nb-eks-standup; nb-jira-process `default`.
Haddee (2): hd-lead-mvp `agile`; hd-langchain-apis + hd-mentor-process.
ZenAI (2): za-mock-interview `sole` + za-auth-db; za-demos-contracts `contracts`.
Research (1): cm-psc (fill).
Projects (2): pj-jobbing; pj-cs537-os `default`.
Skills: Python, SQL, Java, Bash first; relational DBs first in Data row; Linux, CronJobs, Jenkins, CI/CD in Infra row. Certifications kept.
Coursework: CMU Data Science for Software Engineering, Software Refactoring (legacy modernisation), Distributed Systems. UW Data Structure & Programming III, Operating Systems, Software Engineering, Algorithms.

## Skipped

- nb-ownership: the install/DAU line is product-facing; the batch, debugging and documentation lines match this JD better.
- nb-agentic-search, nb-catalog-cache: less relevant than batch, deployment and debugging work.
- iOS / ads items: not relevant.
- China Unicom SQL traffic-data work would fit, but it stays off resumes by default (his rule).
- Oracle, Confluence, C#: not in inventory, not claimed. No capital-markets or risk-management experience in inventory.

## Page-fill check

- 1 page. Bottom margin 0.36in (25.92 pt) → content limit 766.08 pt. Last content yMax 758.44 pt. **Unused 7.64 pt.**
- First build spilled one line; tightened the pipeline bullet (widow "to 4%.") and it fit.
- Rendered at 70 dpi: no empty strip, clipping, overlap, or cramped text.

## Critique pass

- The ruff/pyright/pytest gate appeared twice (backend bullet and EKS bullet); the backend bullet now says the tests run without a database or network.
- Skills: "Unit Testing, pytest" was redundant; Practices row is now pytest, Git, Agile/Scrum, Jira.
- "another team's data pipeline" changed to "LLM pipeline from Langfuse traces" to match the inventory.
- Weakest line: research (PSC). Kept as fill; no stronger unused item fits in two lines.
- Opening verbs: Built ×2, others once. No widows.
