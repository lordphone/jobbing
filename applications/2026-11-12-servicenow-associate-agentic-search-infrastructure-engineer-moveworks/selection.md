# Selection — ServiceNow, Associate Agentic Search Infrastructure Engineer - Moveworks (JB0077221)

## NewsBreak title

**Backend Engineer Intern.** The JD is search infrastructure (index engine, ingestion and enrichment pipelines, hybrid sparse + embedding indices, performance and observability), not AI product work, so the backend title fits better than AI Engineer Intern. Heading: plain "NewsBreak". Header city: Mountain View, CA (role is in Mountain View).

## JD → items

| JD ask | Items |
|---|---|
| Hybrid indexing: keyword sparse + embedding semantic indices | nb-agentic-search `design` (MongoDB `$text` + bge vector legs fused by RRF, degrade to surviving legs, fixed RAG turn 1, bounded agent turn 2+) |
| Entity resolution, keeping index-time content aligned with query time | nb-agentic-search `entities` (entity resolver as query rewriter, 206-entity catalog, 20/20, 0.4 ms, embeddings ruled out by measurement) |
| Ingestion and enrichment pipeline (chunking, embedding, entity resolution) | nb-llm-pipeline (ingest → bge embed → cosine near-duplicate shortlist → LLM score → LLM same-story check; 11-day shadow; filler 34% → 4%) |
| Reliability, observability, cluster health | nb-fastapi-backend + nb-observability (Prometheus, Grafana) + the Motor fake that reproduces the `$meta` failure that killed a search leg behind HTTP 200 |
| Performance / storage cost trade-offs | nb-catalog-cache (25–30 calls → 1; per-user 13.2 MB → shared 10.9 MB as the pod neared its memory limit) |
| Agents composing search primitives | nb-agentic-search (tool-calling agent), pj-jobbing (sub-agents), MCP and tool calling in Skills |
| LLM / ML background, PhD a plus | cm-nl-safety research line; CMU LLM Systems, Machine Learning; UW LLMs in Practice |

Lucene / Solr / Elasticsearch / OpenSearch and vector databases: not in inventory, not claimed. This is a stated requirement; flagged in the report.

## Bullets

NewsBreak (6): nb-ownership `believable`; nb-agentic-search `design` (shortened); nb-agentic-search `entities`; nb-fastapi-backend + nb-observability + regression fake; nb-llm-pipeline (ingestion stages written out); nb-catalog-cache `default`.
Haddee (2): hd-lead-mvp `agile`; hd-langchain-apis `short`.
ZenAI (1): za-mock-interview `sole` + za-auth-db.
Research (1): cm-nl-safety (LuGre detail dropped for width), in its own Research Experience section with the advisor.
Projects (2): pj-codingplans (KV caching, long context, needle-in-a-haystack; "nerfed" reworded); pj-jobbing.
Skills: Search & AI row second (hybrid retrieval, RRF, RAG, bge embeddings, tool calling, MCP, Langfuse); Backend & Data with SSE; Cloud & Infra with Prometheus / Grafana; Certifications kept.
Coursework: CMU Large Language Model Systems, Distributed Systems, Machine Learning. UW Large Language Models in Practice, Algorithms, Operating Systems.

## Skipped

- nb-llm-failure, nb-eks-standup, nb-cronjob-outage: infra debugging, less search-specific than the chosen lines.
- nb-third-party-proxy, nb-jira-process, iOS items: low fit.
- hd-mentor-process, za-demos-contracts: dropped to make room for the Research section.
- cm-psc, pj-my-av, pj-wisconsin-autonomous, pj-cs537-os, ld-ece-fellow: lower fit.
- "~62% of corpus invisible to the in-process vector index" not used: it is a known gap, not an achievement.

## Page-fill check

- 1 page. Bottom margin 0.36in (25.92 pt) → content limit 766.08 pt. Last content yMax 759.58 pt. Unused 6.50 pt.
- First pass had widows ("on follow-ups.", "behind HTTP 200.") and 13 pt free; widened the ingestion bullet. Moving research into its own section (matching other resumes) spilled to page 2, so dropped the ZenAI contracts bullet and used the short Haddee API variant.
- Rendered at 70 dpi: no empty strip, clipping, or overlap.

## Critique pass

- Opening verbs: Built ×2 in NewsBreak (backend, pipeline); Designed ×2 (search, Haddee); others once. Entity-resolution line now leads with the result ("Got 20/20...").
- Numbers: 20/20 has a denominator; 34% → 4% before/after; cache labeled per user.
- Weakest line: research (control / safety, not search). Kept: the JD says PhD is a plus, and the LLM-to-spec mapping is the closest unused item.
