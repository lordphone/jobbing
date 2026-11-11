# Selection — Priceline, Associate Software Developer (R5914)

## NewsBreak title

**Backend Engineer Intern.** The JD is the Flights "back-end systems" team: "Build low-latency, high-throughput services, with continuous integration and automated testing". Heading: plain "NewsBreak". Header city: Toronto, ON (Toronto-only posting).

## JD → items

| JD ask | Items |
|---|---|
| Low-latency, high-throughput services; CI and automated tests; tests written alongside code | nb-fastapi-backend (`believable`, ~1,450 offline tests gating every merge) |
| Collecting data from many partners | nb-catalog-cache (25–30 requests → one call, 3-second per-source budget, shared cache), nb-third-party-proxy (nine integrations server-side) |
| Help design and own a brand-new system; system design | nb-llm-pipeline (designed the alert pipeline; production shadow) |
| Debugging / reasoning skills | nb-llm-failure (Redis Streams stall, asyncio batch, Langfuse), nb-cronjob-outage |
| User stories, acceptance criteria, PM collaboration | nb-jira-process (Jira backlog, 34 contract-first API specs, onboarding), hd-mentor-process |
| Code review, Git workflows | hd-lead-mvp `agile` + hd-mentor-process |
| Databases and SQL | za-mock-interview (PostgreSQL), hd-langchain-apis (schemas) |
| AI tooling for development | pj-jobbing, Skills "Claude Code / AI coding tools" |
| Go / Python / Java / JavaScript | Skills Languages row |

## Bullets

NewsBreak (6): nb-fastapi-backend `believable`; nb-catalog-cache (fan-out + re-keying); nb-third-party-proxy; nb-llm-pipeline (design + shadow, non-event alerts 34% → 4%); nb-llm-failure + nb-cronjob-outage; nb-jira-process `default` + nb-ownership (sole backend author, ~6,000 installs).
Haddee (2): hd-lead-mvp + hd-mentor-process; hd-langchain-apis.
ZenAI (2): za-mock-interview `with-auth`; za-demos-contracts.
Projects (3): pj-jobbing, pj-cs537-os, pj-my-av (fill).
Coursework: CMU Distributed Systems, Data Science for SE, Software Refactoring. UW Algorithms, Operating Systems, Software Engineering.

## Skipped

- cu-traffic-data (SQL on live traffic data): China Unicom is off the resume by default.
- nb-swiftui-app, nb-server-driven-ui, nb-live-activities, nb-ads-max, nb-dramabreak-*: mobile, lower fit for a back-end flights team.
- nb-agentic-search, nb-morning-digest: LLM product work; the alert pipeline already covers new-system design.
- nb-eks-standup, nb-observability: dropped for space; Kubernetes / Docker in Skills.
- Research (cm-*), pj-codingplans, ld-ece-fellow: lower fit.

## Page-fill check

- 1 page. Bottom margin 0.36in (25.92 pt) → content limit 766.08 pt. Last content yMax 755.10 pt. Unused 10.98 pt.
- Rendered at 70 dpi: no empty strip, clipping, or overlap.

## Critique pass

- "filler alerts" (insider term) → "non-event alerts".
- Fixed widows: "pyright, pytest)." (dropped the tool list from the backend bullet), "one 10.9 MB copy." (rewrote the cache bullet), "Engineering" in CMU coursework (swapped Foundations of SE for Software Refactoring), "TDD" / "Claude Code" skills-row wraps (split into Infra and Practices rows).
- Alert bullet tightened from three lines to two to keep the page at one.
- Opening verbs: Built ×2 (backend, OS project), Designed ×2 (alerts, Haddee APIs).
- Weakest line: my-av. Kept as fill.
- Elixir, C#, Gitflow: not in inventory, not claimed.
