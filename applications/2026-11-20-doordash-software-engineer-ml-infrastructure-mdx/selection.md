# Selection — DoorDash, Software Engineer, ML Infrastructure (MDX)

## NewsBreak title
**AI Engineer Intern** — the JD is "building the agentic layer of DoorDash's ML infrastructure" (agent orchestration, tooling, evaluation of agent behavior, observability). AI / agents as the product work is the rule for this title.

## Used
- nb-ownership + nb-swiftui-app (installs, peak DAU) + nb-fastapi-backend + nb-observability: bullet 1 (SportsBreak link, sole backend author, 89 endpoints on EKS, Prometheus/Grafana, ~1,450 offline tests gating merges). JD: strong backend fundamentals in Python, operating systems in production.
- nb-llm-pipeline: bullet 2 (bge embeddings, LLM scoring, LLM same-story judge, 11-day production shadow, 4,100+ decision rows with why each fired, filler 34% → 4%). JD: "evaluation and observability for agent behavior ... catch regressions early".
- nb-llm-failure: bullet 3 (65% failure rate, Langfuse traces, unbounded reasoning loop, 16,384 runaways vs p95 1,197, 2,048 cap truncates 0% of observed successes). JD: LLM observability, tracing, self-healing / debugging failing pipelines, cost controls.
- nb-agentic-search: bullet 4 (fixed RAG turn 1, tool-calling agent on follow-ups, 5 whitelisted tools, ≤3 hops, 45 s, server-resolved citations). JD: tool use, orchestration, safety guardrails, cost controls.
- nb-agentic-search (entities): bullet 5 (20/20 P@1 on logged queries that returned nothing, eval harness against the real committed catalog, embeddings rejected by measurement). JD: eval harnesses.
- hd-lead-mvp (agile), hd-langchain-apis (llm): Haddee.
- za-mock-interview (sole, iterated AI scoring from user testing): ZenAI.
- cm-nl-safety: research (LLM).
- pj-jobbing: Claude Code skills + Sonnet sub-agents + validator that reruns failures. JD: "Proficiency in using AI coding tools (e.g., Claude Code ...)", agents run real workflows.
- pj-my-av: ML training on CUDA and Vertex AI, streaming inference. JD: ML lifecycle (training, serving).
- Skills: Python first; AI & Agents row (tool calling, MCP, RAG, Langfuse, Claude Code); ML & Backend; Cloud & Infra (Kubernetes, AWS from nice-to-haves); both AWS certs.
- Coursework: LLM Systems, Machine Learning, Distributed Systems; LLMs in Practice, Operating Systems, Algorithms.

## Skipped
- nb-cronjob-outage — strong production-debugging story, cut for length (it was the 6th bullet in the first draft, which ran ~4 lines long). Next to add if the page is short.
- nb-catalog-cache, nb-eks-standup, nb-third-party-proxy — backend / infra, less on-target than the LLM eval and tracing work.
- iOS items (nb-live-activities, nb-ads-max, nb-server-driven-ui, nb-app-store) — not relevant.
- nb-retired-detector — overlaps the alert pipeline metric story.
- pj-codingplans — LLM evaluation, but jobbing and my-av map better to agents + ML lifecycle.
- cm-psc, pj-wisconsin-autonomous, pj-cs537-os, ld-ece-fellow — off-JD.

## Page-fill check

- Pages: 1. Bottom margin 0.36in (25.92 pt), so the content limit is 766.08 pt. Last content yMax 757.44 pt. **Unused 8.64 pt** (pass, 0–12).
- Visual check (rendered at 110 dpi): no empty strip at the bottom, no clipping, no overlap, no cramped text. Every skills row is on one line. No widows: the shortest last lines are four or more words.
- No changes needed after the first compile.

## Critique pass
- Weakest line: the Haddee schemas/APIs bullet; kept as the LLM-features line, the only alternative is the cut CronJob bullet, which is less agent-relevant.
- Opening verbs: each opens one bullet (Shipped, Evaluated, Diagnosed, Built, Got, Led, Designed, Engineered, Mapped, Automated, Trained). First draft had Built ×4; changed ZenAI to Engineered, jobbing to Automated, my-av to Trained.
- Numbers: 34% → 4% is before/after; 20/20 has a denominator; 16,384 vs p95 1,197 gives the comparison; installs and DAU are absolute scale. No number repeats with a different value.
- Removed "bge embeddings" from the AI & Agents skills row (it is in bullet 2) to keep the row on one line.
- Flag: JD asks for 2+ years of industry experience and hands-on production ML infrastructure; he has internships only. MCP is listed from skills.md with no bullet behind it (JD nice-to-have).
