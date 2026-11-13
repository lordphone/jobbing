# Selection — Affirm, Software Engineer I, Backend (Continuous Delivery), Remote Canada (JR104565, Greenhouse 8181185003)

## NewsBreak title

**Backend Engineer Intern.** The JD asks for "experience designing, developing and launching backend systems at scale" in Python, on a Developer Productivity / Continuous Delivery team (CI/CD pipelines, test automation, release engineering, rollouts and recovery). Heading: plain "NewsBreak". Header city: Toronto, ON (Canada-only posting: residents of AB, BC, MB, NB, NL, NS, ON, PE, SK).

## JD → items

| JD ask | Items |
|---|---|
| Backend systems at scale in Python | nb-ownership `believable`, nb-fastapi-backend (89 endpoints, 7 CronJobs, 25 → ~1,450 offline tests, Motor fake that reproduces the production `$meta` failure) |
| CI/CD, release engineering, guardrails | nb-eks-standup (EKS day 3 with Helm + Jenkins, stale ArgoCD app that would have wiped Jenkins deploys, ruff/pyright/pytest gate added after two tests sat red on main) |
| Predictable rollouts, resilient recovery, protecting systems from downtime | nb-cronjob-outage (5-day silent outage, paired job + scheduler deadlines) |
| Navigating a large code base, debugging others' code | nb-llm-failure `infra` (another team's 1,661-commit repo; Langfuse; Helm env shadowing the code default) |
| Distributed systems building blocks (AWS, MySQL, Kubernetes) | nb-catalog-cache; AWS EKS; MySQL in Skills; Distributed Systems / Operating Systems coursework; pj-cs537-os |
| Code reviews, feedback | hd-mentor-process (PR reviews, Git workflows, testing protocols) |
| AI-enhanced SDLC | pj-jobbing (agent skills, validator reruns, guardrails: never types passwords, submits only after an explicit yes); Claude Code in Skills |

Kotlin is not in inventory; not claimed.

## Bullets

NewsBreak (6): nb-ownership `believable` (backend first); nb-fastapi-backend `believable` + test growth 25 → ~1,450 + regression-guard fake; nb-eks-standup (day 3, ArgoCD, CI gate); nb-cronjob-outage; nb-llm-failure `infra`; nb-catalog-cache `default`.
Haddee (3): hd-lead-mvp `agile`; hd-langchain-apis `llm`; hd-mentor-process.
ZenAI (2): za-mock-interview `sole` + za-auth-db; za-auth-db iteration + za-demos-contracts.
Projects (2): pj-jobbing (validator + form-agent guardrails); pj-cs537-os (pthread quicksort with mutex + condition variable; xv6 syscall entry points and clone wrapper; no speedup or kernel-clone ownership claimed).
Skills: Python first; Cloud & CI/CD row (AWS, Kubernetes, Helm, Docker, Jenkins, ArgoCD, GitHub Actions, Prometheus); Backend & Data with MySQL; Testing & Tools (pytest, ruff, pyright); Certifications kept.
Coursework: CMU Distributed Systems, Foundations of SE, Software Refactoring. UW Operating Systems, Software Engineering, Algorithms.

## Skipped

- nb-llm-pipeline, nb-agentic-search: strong LLM work but less relevant to a CD platform team than the infra/debugging lines.
- nb-third-party-proxy, nb-observability (Prometheus kept in Skills), nb-jira-process: lower fit than the six chosen.
- iOS items (nb-swiftui-app, nb-live-activities, nb-ads-max, nb-server-driven-ui): not a backend/CD signal.
- Research (cm-psc, cm-nl-safety), pj-my-av, pj-codingplans, pj-wisconsin-autonomous, ld-ece-fellow: lower fit; page filled with stronger items.

## Page-fill check

- 1 page. Bottom margin 0.36in (25.92 pt) → content limit 766.08 pt. Last content yMax 765.50 pt. Unused 0.58 pt.
- First pass left 28.9 pt and widows ("on main.", "rerun.", "Grafana"); tightened those lines, dropped Grafana from Skills, then filled with the Motor-fake regression guard, the jobbing guardrail clause and fuller OS-coursework detail.
- Rendered at 70 dpi: no empty strip, clipping, or overlap.

## Critique pass

- Opening verbs: Shipped, Built, Stood up, Diagnosed, Debugged, Cut, Led, Designed, Broke down, Engineered, Iterated, Automated, Implemented; none more than once.
- Numbers: 25 → ~1,450 tests has a baseline; 65% failure rate has its 16,384-token ceiling; cache 13.2 MB per user vs one 10.9 MB shared copy is labeled per user.
- Tone: "Live Activity push CronJob" names what the job did; "Forbid concurrency" kept because a CD team reads Kubernetes terms.
- Weakest line: ZenAI contracts bullet (product, not infra). Kept as fill; no stronger unused infra item fit in two lines without repeating a claim.

## Same role as the Remote US posting

Same req (JR104565) and the same JD text apart from location, pay (CA$101–151K) and equity grade. The resume is the Remote US build with only the header city changed; page-fill numbers are identical (recompiled and checked separately).
