# Selection — Lumos, Software Engineer, AI Agent Governance

## NewsBreak title

**Backend Engineer Intern** — "Ship backend features end to end", "Strong backend fundamentals. You've built APIs, databases and services that run in production." The agent angle is carried by the bullets rather than the title. Heading gets " (Venture Team)": "help build a brand new product from the ground up".

## Used

- **nb-fastapi-backend + nb-ownership** → bullet 1: sole backend author, FastAPI / MongoDB from first commit to 89 REST endpoints on AWS EKS, ~1,450 offline tests gating CI (JD: production APIs/services, testing harnesses). ~6,000 installs from nb-ownership.
- **nb-agentic-search** → bullet 2: deterministic RAG first, bounded tool-calling agent (5 whitelisted tools, ≤3 hops), server-resolved citations, 20/20 zero-result queries fixed (JD: "how agents work under the hood: tool calls … context"; whitelisted tools ≈ approve/block agent tools).
- **nb-llm-pipeline** → bullet 3: production shadow on 4,100+ decision rows for 11 days before going live, filler 34% → 4% (JD: let changes ship safely).
- **nb-llm-failure** → bullet 4: 65% failure rate via Langfuse, 16,384-token runaway, 2,048 cap vs p95 1,197 (JD: oncall, agent internals/context).
- **nb-eks-standup + nb-third-party-proxy + nb-cronjob-outage** → bullet 5: EKS day 3, zero API credentials in the client binary (security), 5-day silent CronJob outage (oncall).
- **nb-jira-process (default + audit)** → bullet 6: 34 API specs, ~10,000 lines of docs, Jira backlog unprompted, reopened two closed security tickets with code evidence (ownership, security).
- **hd-langchain-apis**, **hd-lead-mvp + hd-mentor-process** → Haddee bullets (schemas/APIs, 0→1).
- **za-mock-interview + za-auth-db + za-demos-contracts** → ZenAI: sole engineer, auth/session/DB, iterating with clients until three mid-sized firms signed (JD: small/fast, change direction with customers).
- **cm-nl-safety** → research: NL instructions → formal safety specs with LLMs (governance-adjacent).
- **pj-codingplans**, **pj-my-av (short-ish)**, **ld-ece-fellow** → projects.
- Skills: Backend row leads with Python, PostgreSQL (JD stack); AI Agents row has LLM tool calling / agents, MCP, Claude Code (JD "AI native", "MCP servers"). AWS first in Cloud row; both AWS certs kept.
- Coursework: LLM Systems, Distributed Systems, Foundations of SE; UW Operating Systems (endpoint/laptop software nice-to-have), Algorithms, LLMs in Practice.

## Skipped

- nb-swiftui-app, nb-live-activities, nb-ads-max, nb-server-driven-ui, nb-app-store, nb-dramabreak-* — mobile/ads; not this backend role.
- nb-catalog-cache, nb-morning-digest, nb-manual-broadcast, nb-retired-detector, nb-observability, nb-cross-dept, nb-coaching-marketplace — space; NewsBreak capped at 6.
- cm-psc — control theory, less relevant than cm-nl-safety.
- pj-wisconsin-autonomous, pj-cs537-os — space.
- Dropped during fitting: "7 Kubernetes CronJobs", "(ruff, pyright, pytest)", "45s" wall clock, Linux skill.
- Not in inventory, so not claimed: gRPC, OpenSearch, hooks, MDM / endpoint software, identity/IAM.

## Page-fill check

- Pages: 1
- Bottom margin: 0.36in = 25.92 pt → content limit 766.08 pt
- Last content yMax: 762.72 pt
- Unused height: 3.36 pt
- Visual: rendered and checked — no bottom strip, clipping, overlap, or cramped text.
