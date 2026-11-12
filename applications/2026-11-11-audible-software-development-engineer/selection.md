# Selection — Audible, Software Development Engineer (10601102)

## NewsBreak title

**Software Engineering Intern** (default). The JD is a general SDE role ("develop, test, and maintain software components"); not iOS-, AI- or full-stack-specific. Heading: plain "NewsBreak". Header city: Mountain View, CA (Newark, NJ only; no Bay option and not New York, so the default).

## JD → items

| JD ask | Items |
|---|---|
| Develop, test, maintain components; testability | nb-ownership (`believable`), nb-fastapi-backend (`believable`: 89 endpoints, 7 CronJobs, EKS, ~1,450 offline tests, ruff / pyright / pytest) |
| Resolve defects via code review, log analysis, metrics, debugging | nb-llm-failure (Langfuse traces, 65% run-failure, 16,384 ceiling, 2048 cap), nb-catalog-cache (per-user key found as pod memory climbed), nb-cronjob-outage, nb-observability |
| Operational excellence and documentation | nb-observability, nb-cronjob-outage, nb-jira-process (34 specs, ~10,000 lines of docs, Jira, reopened security tickets) |
| Distributed multi-tiered systems, SQL and NoSQL, AWS | nb-fastapi-backend (MongoDB, EKS), za-mock-interview (PostgreSQL), hd-langchain-apis (schemas), AWS certifications |
| AI tools for development productivity | nb-catalog-cache (AI-written cache he caught), pj-jobbing (Claude Code) |
| Mentorship, interviewing | hd-mentor-process, hd-lead-mvp |
| Data structures, algorithms, OOD | UW coursework (DS & Programming III, Algorithms, OS), pj-cs537-os |
| Java / C++ / C# | Java in Skills only (inventory skill); C via pj-cs537-os. No C++ / C# claimed |
| Optimization mathematics (linear / nonlinear programming) | not in inventory; not claimed |

## Bullets

NewsBreak (6): nb-ownership `believable`; nb-fastapi-backend `believable`; nb-catalog-cache `default` (+ AI-written fact); nb-llm-failure (`backend` + 2048-token cap sized against observed successes); nb-observability + nb-cronjob-outage; nb-jira-process + nb-jira-process audit (SPR-13/15 reopened with line-level evidence).
Haddee (3): hd-lead-mvp `agile`; hd-langchain-apis `llm`; hd-mentor-process.
ZenAI (2): za-mock-interview `sole` + za-auth-db; za-auth-db iteration + recruiters + za-demos-contracts `contracts`.
Projects (3): pj-jobbing; pj-cs537-os; pj-my-av.
Skills: Languages (Python, Java, SQL first per JD), Cloud & Data (AWS, SQL and NoSQL stores), Backend & Ops, AI & Dev Tools (Claude Code first, JD asks for AI dev tools), Certifications kept.
Coursework: CMU Distributed Systems, Foundations of SE, Software Refactoring. UW DS & Programming III, Algorithms, Operating Systems, Software Engineering.

## Skipped

- nb-llm-pipeline, nb-agentic-search, nb-morning-digest: strong but LLM-product lines; this JD is general SDE. The LLM-failure bullet already shows log/metrics debugging.
- nb-swiftui-app, nb-server-driven-ui, nb-live-activities, nb-app-store, nb-ads-max: iOS detail; one ownership line covers the app.
- nb-third-party-proxy, nb-eks-standup, nb-manual-broadcast, nb-dramabreak-*, nb-coaching-marketplace, nb-cross-dept: lower fit than the picked lines.
- research (cm-*), pj-codingplans, pj-wisconsin-autonomous, ld-ece-fellow: lower fit than projects kept.

## Page-fill check

- 1 page. Bottom margin 0.36in (25.92 pt) → content limit 766.08 pt. Last content yMax 765.39 pt. Unused 0.69 pt.
- First compile had 28.02 pt unused; split the Haddee schema/API work into its own bullet (hd-langchain-apis `llm`).
- Rendered at 70 dpi: no empty strip, clipping, or overlap.

## Critique pass

- Weakest line: my-av (ML, not SDE). Kept as fill; it shows a data pipeline and is the next-best unused item.
- Opening verbs: Built ×2, Wrote ×2, all others once.
- Numbers: 13.2 MB is explicitly "per user" next to the shared 10.9 MB copy; 65% has its 16,384-token cause.
- Widows: none of one or two words.
