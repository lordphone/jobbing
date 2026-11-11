# NewRocket — AI Engineer/Anthropic-Campus Hire - US West — selection

## NewsBreak title
AI Engineer Intern — JD title is "AI Engineer" (RAG, tool use, structured outputs, evaluation). Heading plain "NewsBreak": consulting / delivery role, not a new-venture JD.

## Used
- nb-agentic-search: RAG over hybrid keyword + vector retrieval on turn 1, tool-calling agent (≤3 hops, 5 tools) on follow-ups, 20/20 previously empty logged queries ("RAG", "tool use/function calling", "agentic")
- nb-agentic-search (grounding facts): server-resolved citations (model emits only an index), evidence floor, question-shaped gate so bare lookups skip the LLM ("output validation, citation or source-grounding patterns", "unsafe or unintended tool execution")
- nb-llm-pipeline: embeddings, LLM scoring, LLM dedupe; hand-graded alerts; categorical happened / speculative / no_event gate; 11-day production shadow; filler 34% → 4% ("model evaluation", "structured outputs", "evaluation datasets")
- nb-morning-digest: 5,026 users (~81%), source-cited bullets 10/10 vs 0/6 ("summarization", "groundedness")
- nb-llm-failure (honest, minus the modeling detail): Langfuse traces, unbounded reasoning loop at 16,384 tokens, 2,048-token cap sized against p95 1,197 ("token usage", "monitoring")
- nb-ownership / nb-third-party-proxy: SportsBreak primary iOS + sole backend (~6,000 installs); nine integrations incl. LLM and embedding APIs moved server-side, zero API keys in the app ("safeguards for sensitive data", "secure API integration")
- hd-langchain-apis + hd-lead-mvp + hd-mentor-process: LangChain features first (JD names LangChain), then the team / MVP bullet
- za-mock-interview / za-demos-contracts: recruiters shaped scoring; client demos → three companies signed ("client-facing ... demos, proof-of-concept")
- cm-nl-safety: multi-turn LLMs mapping natural language to formal specs
- pj-jobbing: Claude Code skills + Sonnet sub-agents; validators; agent never types passwords and submits only after his explicit yes ("Claude", "human-in-the-loop", "unsafe tool execution")
- pj-codingplans: KV-cache, long-context, needle-in-a-haystack tests ("context windows", "model evaluation"); "nerfed" reworded to "cut caching"
- Skills: MCP, LangChain, Claude Code, Langfuse from skills.md (JD lists MCP, LangChain, Claude)

## Skipped
- nb-retired-detector, nb-fastapi-backend, nb-eks-standup, nb-catalog-cache, nb-cronjob-outage, nb-observability: backend / infra; AI lines score higher
- nb-server-driven-ui, nb-live-activities, nb-ads-max, nb-app-store, nb-dramabreak-*, nb-coaching-marketplace: mobile / product
- nb-cross-dept, nb-jira-process: no room after the AI lines
- cm-psc, pj-my-av, pj-wisconsin-autonomous, pj-cs537-os, ld-ece-fellow

## Fit gaps (no inventory backing, not claimed)
Claude / Anthropic API in production (NewsBreak used DeepSeek over DeepInfra, not Claude), ServiceNow, LangGraph / LlamaIndex, vector databases. Not added.

## Page-fill check
- 1 page; bottom margin 0.36in (25.92 pt) → content limit 766.08 pt
- first build spilled to 2 pages → shortened the search, alert, and codingplans bullets to 2 lines each and dropped "hybrid retrieval" from Skills (redundant with RAG; it wrapped the row)
- final: last content yMax 758.37 pt → unused 7.7 pt
- visual: no empty strip, no clipping, overlap, or cramped text

## Critique pass
- Weakest line: second ZenAI bullet (client demos); kept because the JD is client-facing consulting
- Opening verbs: "Built" was on 3 bullets → jobbing now "Created"
- Tone: codingplans "nerfed" → "cut caching or heavy quantization"
- Widows: search "right.", alert "4%.", codingplans "models." fixed by tightening each to 2 lines
