# Selection — BlackRock, Applied AI Engineer, Software Engineering – Associate (R267006)

Enterprise AI agent platform: full-stack apps for building and running agents, agent execution / tool integration / memory / multi-agent orchestration, APIs and microservices, connectors, reliability and observability. Asks: TypeScript / JavaScript, Node.js, React, working Python; PostgreSQL, SQL, schema design, ORMs; containers and orchestration; async, distributed systems, APIs, authn / authz; LLMs, prompting, tool execution, agents, RAG, embeddings; AI-assisted development with independent validation.

## NewsBreak title

**AI Engineer Intern.** The role is "Applied AI Engineer" on an AI agent platform; agents, RAG and embeddings are the core of the posting. Heading plain "NewsBreak". Header city: New York, NY (JD is 50 Hudson Yards only, no Bay option).

## JD → items

| JD ask | Items |
|---|---|
| Agent execution, tool integration | nb-agentic-search (`grounded` / `design`: fixed RAG turn 1, bounded tool loop over 5 whitelisted tools, server-resolved citations, SSE) |
| RAG, embeddings | nb-agentic-search `entities` (20/20, entity resolver as query rewriter, hybrid keyword + bge, RRF); nb-llm-pipeline (bge, LLM scoring, LLM duplicate check, CronJob, ~1,200 calls/day, 11-day shadow, 34% → 4%) |
| APIs, microservices, containers, testing, secure coding | nb-fastapi-backend `believable` (89 endpoints on EKS, ~1,450 offline tests) + nb-third-party-proxy (nine integrations server-side, zero credentials in the binary) |
| Reliability, observability | nb-llm-failure `llm` (Langfuse traces) |
| Production ownership | nb-ownership `believable` |
| React, TypeScript full stack, PostgreSQL, schema design | hd-lead-mvp, hd-langchain-apis (schemas + REST APIs), za-mock-interview + za-auth-db (PostgreSQL, auth) |
| AI-assisted development with validation | pj-jobbing (Claude Code skills, sub-agents, validator reruns failures); Claude Code in Skills |

Not in inventory, so not claimed: Node.js, ORMs, OCI image packaging specifics, durable workflow engines, authorization systems. Express and TypeScript are in Skills (inventory) without a dedicated bullet.

## Bullets

NewsBreak (6): nb-ownership `believable`; nb-agentic-search (grounded facts); nb-agentic-search entities + hybrid retrieval; nb-llm-pipeline `believable` + CronJob / call volume; nb-fastapi-backend + nb-third-party-proxy; nb-llm-failure `llm`.
Haddee (2): hd-lead-mvp `agile`; hd-langchain-apis `llm`.
ZenAI (1): za-mock-interview `sole` + za-auth-db.
Research (1): cm-nl-safety (multi-turn LLMs).
Projects (2): pj-jobbing; pj-codingplans.
Skills: Languages lead with TypeScript / JavaScript / Python; AI & Agents row second; Full Stack row; Cloud & Infra with Claude Code; Certifications kept.
Coursework: CMU Large Language Model Systems, Distributed Systems, Machine Learning. UW Large Language Models in Practice, Software Engineering, Algorithms.

## Skipped

- nb-catalog-cache, nb-cronjob-outage, nb-eks-standup: infra detail; the JD's infra asks are covered by the backend line.
- nb-observability: no room in the 6 NewsBreak bullets; Langfuse line covers observability.
- iOS / ads / Stripe / Jira items: lower fit.
- hd-mentor-process, za-demos-contracts, cm-psc, pj-my-av, pj-wisconsin-autonomous, pj-cs537-os, ld-ece-fellow: lower fit or no room.

## Page-fill check

- Pages: 1
- Bottom margin: 25.92 pt (0.36 in, `shared/preamble.tex`)
- Last content yMax: 757.88 pt
- Unused height: 792 − 25.92 − 757.88 = 8.20 pt (pass, 0–12)
- Visual check (pdftoppm at 110 dpi): no empty strip, clipping, overlap or cramped text; no widows.
- Changes: First compile was one page with 21.61 pt unused. Extended the nb-llm-failure bullet with its `honest` facts: sized a 2,048-token cap that truncates none of the observed successful reads, and checked the diagnosis with a binomial model (49–66% predicted vs 65% observed). Fits the JD's "rigorous about validating" ask. No claim that the failure rate dropped after deploy (inventory says unconfirmed).

## Critique pass (source, then rendered page)

- Opening verbs: Designed ×2 (pipeline, Haddee schemas), Built ×2 (search agent, backend); others once.
- Numbers: 20/20 has a denominator; 34% → 4% before/after; 65% failure rate with token context; installs and DAU paired, no ratings figure beside them.
- Weakest line: research (control / safety). Kept as fill; it does use multi-turn LLMs.
- Widows: none on the rendered page. "Filler alerts" kept: it is the inventory's approved wording for the 34% → 4% metric.
