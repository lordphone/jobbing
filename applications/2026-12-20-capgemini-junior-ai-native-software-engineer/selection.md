# Selection — Capgemini, Junior AI-Native Software Engineer (Ref. 613057)

## NewsBreak title

**Full-Stack Engineer Intern** — "Develop, test, and maintain full-stack application components using Java or Python and modern front-end technologies." Plain "NewsBreak" heading. Header city Mountain View, CA (New York / Atlanta listed; not New York only).

## Items used

- nb-fastapi-backend: first commit → 89 REST endpoints, 7 CronJobs, ~1,450 offline tests gating CI (ruff, pyright, pytest). JD: REST APIs, unit tests, clean testable code.
- nb-swiftui-app + nb-ownership + nb-server-driven-ui: primary iOS engineer, ~6,000 installs, SwiftUI, Firebase sign-in (Google, Apple, email), server-driven UI. JD: UI components.
- nb-agentic-search: RAG over substring / `$text` / vector retrieval, capped tool-calling agent, server-resolved citations (model cannot author a URL), 20/20 logged queries. JD: RAG, embeddings, tool calling, hallucination risk.
- nb-llm-pipeline: embeddings, LLM scoring, LLM duplicate check, 11-day production shadow, filler 34% → 4%. JD: LLM APIs, structured outputs.
- nb-catalog-cache: the cache code was written by an AI agent; per-user key (13.2 MB each) → one shared 10.9 MB copy; 25–30 requests → 1. JD: "Validate AI-generated code for correctness ... performance". Worded as "fixed" (it was found as pod memory climbed, not before production), not as a pre-merge catch.
- nb-third-party-proxy + nb-eks-standup: nine integrations (incl. DeepInfra LLM + embeddings) server-side, zero third-party credentials in the binary; EKS with Docker, Helm, Jenkins. JD: "secure handling of secrets", Docker, CI/CD.
- hd-lead-mvp + hd-mentor-process (Agile, Git workflows, testing); hd-langchain-apis (schemas = databases).
- za-mock-interview + za-auth-db; za-demos-contracts.
- pj-jobbing: built with Claude Code (the JD names Claude Code as an AI coding assistant); validators; no-invented-metric rule.
- cm-nl-safety: multi-turn LLMs. pj-my-av (short): PyTorch, Vertex AI.
- Coursework: Foundations of Software Engineering, Large Language Model Systems, Software Refactoring (JD: refactor); Software Engineering, Large Language Models in Practice, Algorithms.

## Skipped / gaps

- Not in inventory, not claimed: Spring Boot, Angular, vector databases by name, GitHub Copilot, Cursor, Codex.
- Java is listed in Languages (inventory/skills.md) but no bullet shows Java work; the resume does not claim more.
- nb-llm-failure, nb-cronjob-outage, nb-observability, nb-live-activities, ads, Stripe: lower value here than the lines used.
- codingplans (needs a rewrite of "nerfed"), cs537, ECE fellow, cm-psc: lower fit. China Unicom off by default.

## Verification

- First compile: 2 pages (Skills spilled). Cut to 59 pt unused, then restored the 20/20 result, the longer Haddee API and mentoring lines, my-av, and the jobbing resume-tailoring fact; "LLM Tool Calling / Agents" shortened to "LLM Agents" so "Claude Code" did not split across lines.
- Final: tectonic → 1 page, Letter 792 pt. Bottom margin 25.92 pt. Last content yMax 761.90 pt → 4.18 pt unused (passes).
- Rendered and viewed: no clipping, overlap, cramped text, or empty strip.

## Critique pass

- Weakest line: my-av (driving model, not app work). Kept as applied-learning evidence; the JD asks for projects and research.
- Opening verbs: Built ×2, Designed ×2, others once.
- Changed "jobbing: Built ... Claude Code: sub-agents" (double colon) to "in which sub-agents".
- "Filler alerts" printed as "low-value alerts". No stage lists. Widows: none.
