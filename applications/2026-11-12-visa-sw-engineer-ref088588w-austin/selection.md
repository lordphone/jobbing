# Visa — SW Engineer (GenAI / agentic APIs) — REF088588W — selection

## NewsBreak title
Software Engineering Intern — JD title is "SW Engineer"; the AI / LangChain / FastAPI requirements are carried by the bullets rather than an AI title (same choice as Visa REF088549W). Heading plain "NewsBreak". Header city Mountain View, CA (skill rule: Austin is not a header option; the JD's "be based in Austin" is flagged instead).

## Used
- nb-agentic-search (default + design): SSE endpoint, RAG over hybrid retrieval, tool-calling agent ≤3 hops / 5 tools, 20/20 ("RAG architectures", "agentic AI patterns", "SSE", "streaming responses")
- nb-agentic-search (design facts): question-shaped gate so bare lookups skip the LLM, entity resolver as query rewriter, server-resolved citations by index (closest inventory fact to "intent classification and NLP pipelines"; described as what it is, not called intent classification)
- nb-llm-pipeline (believable + gate): embeddings, LLM scoring, LLM duplicate check, categorical gate after hand-grading, filler 34% → 4% ("prompt engineering", "LLM API integration")
- nb-llm-failure (llm + honest): 65% failure rate, Langfuse, 16,384 ceiling, 2,048 cap vs p95 1,197 ("token management")
- nb-fastapi-backend + nb-eks-standup: async FastAPI / Motor, 89 endpoints, 129 Pydantic models, Docker on AWS EKS, ~1,450 tests ("FastAPI", "Pydantic", "async", "cloud-native containerized")
- nb-ownership + nb-third-party-proxy: SportsBreak, ~6,000 installs, LLM and embedding APIs moved server-side, zero keys
- hd-langchain-apis, hd-lead-mvp + hd-mentor-process: LangChain, REST APIs
- za-mock-interview, za-demos-contracts: LLM web app, recruiter-aligned scoring; client contracts ("collaborating with users or stakeholders to gather requirements")
- cm-nl-safety: multi-turn LLMs mapping natural language to formal specs (NLP)
- pj-jobbing: agentic system with Claude Code skills; pj-codingplans: LLM evaluation tests
- Skills: Python, Java first; AI row with LangChain, RAG, agents, MCP; Backend row with FastAPI, Pydantic, asyncio, SSE

## Skipped
- nb-catalog-cache, nb-cronjob-outage, nb-observability: infra depth
- iOS-only items, nb-dramabreak-*: not the JD
- nb-morning-digest: third LLM product; search + alerts cover it
- cm-psc, pj-my-av, pj-wisconsin-autonomous, pj-cs537-os, ld-ece-fellow

## Fit gaps (not claimed)
orjson, OAuth2 / API-key / mTLS auth, JSON-RPC, MCP server work (MCP is an inventory skill only), intent classification by name. Not added.

## Page-fill check
- 1 page; bottom margin 0.36in (25.92 pt) → content limit 766.08 pt
- iterations: first build 2 pages → tightened bullets, skills rows to one line each → 33.2 pt → added ZenAI contracts line and codingplans → 2 pages → shortened codingplans to 2 lines
- final: last content yMax 759.37 pt → unused 6.7 pt; itemsep 0.7 pt (template)
- visual: no empty strip, no clipping, overlap, or cramped text

## Critique pass
- Weakest line: ZenAI contracts bullet; kept as the only stakeholder line (JD preferred: gather requirements from users)
- Widows fixed: search bullet ("right."), alert bullet ("34% → 4%."), ZenAI bullet, wrapping skills rows
- Skills: kept inventory names exactly ("bge embeddings", "Server-Sent Events (SSE)"); dropped pytest / Redis Streams for room
- Opening verbs: "Built" ×2, others unique
