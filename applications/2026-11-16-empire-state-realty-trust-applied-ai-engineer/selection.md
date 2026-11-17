# Selection — Empire State Realty Trust, Applied AI Engineer (Applied AI Engineer I; Lever)

## NewsBreak title

**AI Engineer Intern.** The JD is LLM product work: "build applications that incorporate large language models", "RAG workflows ... embeddings, indexing, and retrieval", "AI agents, agent tools, and tool-calling workflows". Heading: plain "NewsBreak" (no 0→1 / ventures angle in the JD). Header city: New York, NY (posting is New York only, no Bay option).

## JD → items

| JD ask | Items |
|---|---|
| RAG: ingestion, embeddings, indexing, retrieval | nb-agentic-search (fixed RAG turn 1); nb-llm-pipeline (ingest, bge embeddings, cosine shortlist) |
| AI agents, tools, tool calling | nb-agentic-search (capped tool-calling agent on follow-ups, ≤3 hops) |
| Evaluation systems | nb-agentic-search entities (20/20 logged queries, eval vs. embeddings); nb-llm-pipeline (11-day production shadow); pj-codingplans |
| Observability | nb-llm-failure (Langfuse traces) |
| Responsible AI, prompt injection, sensitive-data exposure | nb-agentic-search (server-resolved citations, model cannot author a URL); nb-third-party-proxy (zero API credentials in the app binary) |
| APIs, backend services, databases, data models | nb-fastapi-backend `believable`; hd-langchain-apis `llm` |
| Unit/integration tests, Git, code review, CI/CD | nb-fastapi-backend (~1,450 offline tests, ruff/pyright/pytest CI gate); hd-mentor-process (PR reviews, Git workflows, testing) |
| Python + one more language (C#, Java, TypeScript) | Skills: Python, TypeScript, Java first |
| Cloud (Azure, AWS, GCP) | AWS EKS, GCP App Engine; AWS certifications |
| Agile, collaboration | hd-lead-mvp `agile`; za-mock-interview (recruiter iteration) |

No C#, Azure or Azure OpenAI in inventory; not claimed. "Chunking" not claimed (no inventory fact).

## Bullets

NewsBreak (6):
1. nb-agentic-search `default` + `grounded` (fixed RAG turn 1, capped tool-calling agent, ≤3 hops, server-resolved citations).
2. nb-agentic-search `entities` (20/20 logged queries, 206-entity catalog, embeddings ruled out by measurement).
3. nb-llm-pipeline (embed with bge, cosine shortlist, LLM score, LLM same-story check; 11-day shadow; filler 34% → 4%).
4. nb-llm-failure `backend` + `honest` (65% failure rate, Langfuse, 16,384-token ceiling, 2,048 cap vs p95 1,197).
5. nb-fastapi-backend `believable` (89 REST endpoints, AWS EKS, ~1,450 offline tests, ruff/pyright/pytest).
6. nb-ownership `believable` + nb-third-party-proxy (SportsBreak linked, ~6,000 installs, nine integrations server-side, zero API credentials).

Haddee (3): hd-langchain-apis `llm`; hd-lead-mvp `agile` (Supabase dropped to fit one line); hd-mentor-process.
ZenAI (1): za-mock-interview `sole` + recruiter scoring iteration.
Research (1): cm-nl-safety (multi-turn LLMs).
Projects (2): pj-jobbing (agents, validator); pj-codingplans (LLM testing: KV cache, long context, needle-in-a-haystack).
Skills: Python, TypeScript, Java lead (JD asks Python + C#/Java/TypeScript); AI & Retrieval row second; Certifications kept.
Coursework: CMU Large Language Model Systems, Machine Learning, Foundations of SE. UW Large Language Models in Practice, Software Engineering, Algorithms.

## Skipped

- nb-catalog-cache, nb-eks-standup, nb-cronjob-outage, nb-observability: infra depth; this JD is LLM application work. NewsBreak capped at 6.
- iOS items (nb-swiftui-app, nb-live-activities, nb-ads-max, nb-app-store), DramaBreak: not relevant.
- nb-retired-detector: good judgment story, but the pipeline bullet already covers the alert system.
- za-demos-contracts, ld-ece-fellow, pj-my-av, pj-wisconsin-autonomous, pj-cs537-os, cm-psc: lower fit.
- PyTorch dropped from skills to stop a one-word wrap.

## Page-fill check

- 1 page. Bottom margin 0.36in (25.92 pt) → content limit 766.08 pt. Last content yMax 757.77 pt. **Unused 8.31 pt.**
- First draft spilled to page 2 (Projects). Cut a second ZenAI line, merged it into one, shortened five lines that ended in one-word widows. That left 47.8 pt; added codingplans and hd-mentor-process back. Tried adding "Prometheus and Grafana monitoring" to the backend line; it wrapped and spilled, so reverted.
- Rendered at 60 dpi: no empty strip, clipping, or overlap.

## Critique pass

- Opening verbs: "Built" opened four bullets; changed the search bullet to "Designed" and the ZenAI bullet to "Engineered". Now Built ×2, Designed ×2, Led ×2, others once.
- Widows: fixed (see above). jobbing ends "for a rerun." (three words); left.
- Weakest line: codingplans. Kept as fill; it is hands-on LLM evaluation, which the JD names ("evaluation systems").
- Numbers: 65% failure rate shown with token counts for context; filler 34% → 4% has its baseline.
