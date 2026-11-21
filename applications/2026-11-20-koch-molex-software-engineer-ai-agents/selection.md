# Selection — Koch (Molex) Software Engineer (AI Agents), 197657

## NewsBreak title
**AI Engineer Intern** — the JD is AI agents / AI-assisted dev tooling ("agent rules, skills, hooks, CI checks", "hands-on use of AI coding assistants or agents, including reviewing their output"). Plain "NewsBreak" heading (not a new-venture JD).

## Items used
- nb-fastapi-backend + nb-eks-standup — backend from first commit, 89 endpoints, ~1,450 offline tests; ruff/pyright/pytest GitHub Actions gate added after two tests were red on `main` while Jenkins only built the image. (CI checks, developer tooling.)
- nb-catalog-cache — cache code written by an AI agent, he wrote tests for it; per-user key 13.2 MB → shared 10.9 MB as pod memory neared 512 MiB. (Reviewing AI-generated output.)
- nb-agentic-search — capped tool-calling agent (≤3 hops, 5 whitelisted tools), server-resolved citations, eval harness against the real catalog, 20/20 P@1. (Extending agents with tools, evaluation.)
- nb-llm-pipeline — shadow on 4,100+ decision rows / 11 days, hand-graded alerts, prompt ablation, 127-alert holdout, filler 34% → 4%. (ML evaluation / experiment design, "add evaluation cases from real defects".)
- nb-llm-failure — Langfuse diagnosis, 65% failure, 16,384 ceiling, 2,048 cap vs p95 1,197. (Troubleshooting AI tooling.)
- nb-cronjob-outage + nb-observability — 5-day silent CronJob outage, deadlines fix; Prometheus/Grafana. (Troubleshooting on Linux infra.)
- hd-lead-mvp + hd-mentor-process (fused), hd-langchain-apis.
- za-mock-interview.
- pj-jobbing — agent skills + Python scripts, validator reruns failures, selection.md traces every resume line to facts. (Agent skills, guardrails, traceability for AI-generated output.)
- pj-codingplans — compares LLM providers on caching / long context / quantization. (Compare AI models on quality and cost.)
- pj-cs537-os — C, pthreads, xv6 syscalls. (Preferred: C / low-level.)
- Skills: Python, Bash, C first; MCP, Claude Code, agents; Git, GitHub Actions, CI/CD, pytest, ruff, pyright; Linux. AWS certs kept.
- Coursework: LLM Systems, Foundations of SE, Software Refactoring; Operating Systems, Computer Architecture, Software Engineering, Algorithms.

## Items skipped
- Research (cm-*) — control/safety research does little for a dev-tooling role; dropped for the C project and codingplans.
- iOS items (nb-swiftui-app, nb-live-activities, nb-ads-max) — no mobile in JD.
- ZenAI contracts, ECE fellow — lower value than technical lines here.

## Page-fill check
- Compiled with tectonic: 1 page. Bottom margin 25.92 pt (0.36 in), last-content yMax 756.36 pt, unused height 9.72 pt (pass, 0–12).
- Visual check (pdftoppm, 110 dpi): no empty strip, clipping, overlap, cramped text, or bullet widows.
- First compile: 1 page, 14.50 pt unused (fail, a line short). Adding a second ZenAI bullet (za-auth-db: auth, session state, PostgreSQL) spilled to two pages, since a full line is ~15 pt and only 14.5 pt was free. Removed it and loosened itemsep 0.7 pt → 1.3 pt instead, landing at 9.72 pt.
- Critique fixes: "filler alerts" (undefined jargon) → "no-event alerts"; AI Tooling row wrapped with "Langfuse, RAG", so added bge embeddings and DeepSeek / DeepInfra (skills.md; the JD asks to compare AI models).

## Critique pass
- Opening verbs: "Built" opened three lines (backend, agent, jobbing); changed the agent bullet to "Developed" and jobbing to "Created".
- No stage lists; numbers carry baselines.
- Weakest line: the CronJob/Prometheus bullet; kept as the Linux troubleshooting evidence.
