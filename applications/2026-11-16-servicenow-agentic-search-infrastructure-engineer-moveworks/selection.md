# Selection — ServiceNow, Agentic Search Infrastructure Engineer - Moveworks (JB0073526)

The job description is the same text as the Associate posting (JB0077221, folder `2026-11-12-servicenow-associate-agentic-search-infrastructure-engineer-moveworks`, applied 2026-11-12), except this one asks for "1+ years of full-time industry experience". The inventory was re-scored against this JD and came out the same, so the resume carries the same lines.

## NewsBreak title

**Backend Engineer Intern.** Search infrastructure (index engine, ingestion and enrichment pipelines, hybrid sparse + embedding indices, performance and observability), not AI product work. Heading plain "NewsBreak". Header city: Mountain View, CA.

## JD → items

| JD ask | Items |
|---|---|
| Hybrid indexing: keyword sparse + embedding semantic indices | nb-agentic-search `design` (MongoDB `$text` + bge vector legs fused by RRF, degrading to surviving legs, fixed RAG turn 1, bounded agent turn 2+) |
| Entity resolution; index-time content aligned with query time | nb-agentic-search `entities` (entity resolver as query rewriter, 206-entity catalog, 20/20, 0.4 ms, embeddings ruled out by measurement) |
| Ingestion and enrichment pipeline (embedding, dedupe) | nb-llm-pipeline (bge embed → cosine near-duplicate shortlist → LLM score → LLM same-story check; 11-day shadow; filler 34% → 4%) |
| Reliability, observability, cluster health | nb-fastapi-backend + nb-observability + the Motor fake reproducing the `$meta` failure that killed a search leg behind HTTP 200 |
| Performance / storage-cost trade-offs | nb-catalog-cache `default` |
| Agents composing search primitives | nb-agentic-search; pj-jobbing; MCP and tool calling in Skills |
| ML background, PhD a plus | cm-nl-safety; CMU LLM Systems, Machine Learning; UW LLMs in Practice |

Lucene / Solr / Elasticsearch / OpenSearch and vector databases are a stated requirement but are not in inventory; not claimed (flag).

## Bullets

NewsBreak (6): nb-ownership `believable`; nb-agentic-search `design`; nb-agentic-search `entities`; nb-fastapi-backend + nb-observability + regression fake; nb-llm-pipeline (stages written out); nb-catalog-cache `default`.
Haddee (2): hd-lead-mvp `agile`; hd-langchain-apis `short`.
ZenAI (1): za-mock-interview `sole` + za-auth-db.
Research (1): cm-nl-safety.
Projects (2): pj-codingplans; pj-jobbing.
Skills: Search & AI row second; SSE in Backend & Data; Prometheus / Grafana in Cloud & Infra; Certifications kept.
Coursework: CMU Large Language Model Systems, Distributed Systems, Machine Learning. UW Large Language Models in Practice, Algorithms, Operating Systems.

## Skipped

- nb-llm-failure, nb-eks-standup, nb-cronjob-outage: infra debugging, less search-specific.
- nb-third-party-proxy, nb-jira-process, iOS items: low fit.
- hd-mentor-process, za-demos-contracts: no room after the Research section.
- cm-psc, pj-my-av, pj-wisconsin-autonomous, pj-cs537-os, ld-ece-fellow: lower fit.

## Page-fill check

- 1 page. Bottom margin 0.36in (25.92 pt) → content limit 766.08 pt. Last content yMax 759.58 pt. **Unused 6.50 pt.**
- Rendered at 70 dpi: no empty strip, clipping, overlap, or cramped text.

## Critique pass

- Opening verbs: Built ×2, Designed ×2, others once. No widows.
- Numbers: 20/20 has a denominator; 34% → 4% before/after; cache labeled per user.
- Weakest line: research (control/safety, not search). Kept: the JD says a PhD is a plus, and the LLM-to-spec mapping is the closest unused item.
- Nothing changed from the Associate resume: the JD text is the same, and each line was rechecked against it.
