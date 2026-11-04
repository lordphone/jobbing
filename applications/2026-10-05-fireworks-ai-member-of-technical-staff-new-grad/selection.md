# Selection — Fireworks AI, Member of Technical Staff, New Grad (BS/MS)

Template: Together AI (2026-09-30), the closest prior JD (AI inference platform, team-matched new-grad SWE).

## NewsBreak title

**Software Engineering Intern** (default). The JD is a general new-grad engineering role matched across inference, training, distributed systems, developer platform, and full-stack teams; it is not scoped to AI product work alone, so AI Engineer Intern was not used. Bullets lean inference / LLM / performance / debugging instead.

Header: Mountain View, CA (San Mateo office is in the Bay).

## Items used

- **nb-fastapi-backend + nb-ownership + nb-eks-standup**: "Ship production code", "own problems end to end", Kubernetes / AWS.
- **nb-llm-pipeline**: production LLM system, ~1,200 LLM calls/day, shadow calibration ("evaluating them").
- **nb-catalog-cache**: "Make things faster and more reliable" — 78× smaller cache, 9.0 → 0.89 ms.
- **nb-agentic-search**: agentic application end to end, RAG, eval harness on the real catalog (new clause for "familiarity with evaluation").
- **nb-llm-failure + nb-cronjob-outage**: "Debug hard things" in unfamiliar code; Langfuse = observability for ML systems.
- **nb-swiftui-app**: full-stack shipping; SportsBreak hyperlinked.
- **hd-lead-mvp + hd-mentor-process, hd-langchain-apis, za-mock-interview + za-auth-db, za-demos-contracts**: unchanged from template ("collaborate broadly", customers).
- **pj-my-av**: PyTorch, CUDA, model training, streaming inference (preferred quals). **ld-ece-fellow**, **pj-wisconsin-autonomous**: fill.
- Coursework: Distributed Systems, LLM Systems, Machine Learning; Operating Systems, Algorithms, Computer Architecture (JD: data structures, algorithms, systems).
- Skills: Languages lead with Python, Go, TypeScript (JD's language list); ML & LLMs moved to row 2 (PyTorch, CUDA, LLM tool calling / agents, RAG); Practices leads with Claude Code / AI coding tools (JD: "fluency with AI coding harnesses").

## Items skipped

- **cm-psc / cm-nl-safety**: research is only a bonus (publications); page full.
- **pj-codingplans**: relevant to inference providers, but no dates / stack / URL in inventory yet; good material for the why-Fireworks answer instead.
- Other NewsBreak items: lower value here; no room.
- Dropped from skills to keep one page: bge embeddings, LangChain (still in Haddee bullet), Agile/Scrum, Jira.

## Constraints nearly violated

- First compile spilled to two pages: the new ML & LLMs row and the Practices row (with Claude Code) each wrapped. Trimmed those rows rather than touching spacing.
- No OSS, competitive programming, publications, fine-tuning, or GPU kernel work in inventory — not claimed.

## Update 2026-10-30

Rebuilt against current inventory (NewsBreak corrections of 2026-10-22 and the believability rules of 2026-10-20). JD unchanged.

- NewsBreak: "Sole SwiftUI engineer" → "primary iOS engineer and sole backend author" (nb-ownership default/believable). Split ownership and backend into two bullets (nb-fastapi-backend believable: 89 endpoints, 7 CronJobs, ~1,450 tests); dropped 344/340 PRs (interview trivia).
- Alert pipeline: nb-llm-pipeline believable (11-day shadow, 34% → 4%); dropped ~1,200 calls/day and 4,100+ decisions to keep two headline numbers.
- Search: 0% → 100% P@1 → 20/20 logged queries (denominator rule); dropped 0.4 ms / 206-entity / RRF / ≤3 hops.
- Cache: nb-catalog-cache, reworded so the per-user growth is the point (13.2 MB copy per user, zero hits, toward the 512 MiB pod limit → one shared copy); dropped 10.9 MB (reads as a 17% saving on a small cache), the bare 78×, and 9.0 → 0.89 ms.
- Debugging: nb-llm-failure backend line + nb-cronjob-outage; dropped p95 detail.
- Swapped the SwiftUI/analytics bullet out (iOS is in the ownership bullet; this JD is backend / AI systems).
- ZenAI: second bullet now names the outcome (three 200–500-person companies signed contracts), as on the Databricks resume.
- Projects: added **pj-codingplans** (KV caching, long context, quantization — inference-provider topics), dropped Wisconsin Autonomous.

## Verification (final PDF, 2026-10-30)

- Compiled fresh with tectonic → Lordphone_Wen_Resume.pdf.
- Page count: **1**, Letter, 792 pt.
- Bottom margin: 0.36 in = **25.92 pt**.
- Last content bottom (pdftotext -bbox yMax, "outings." line): **754.16 pt** from the top.
- Unused height: 792 − 25.92 − 754.16 = **11.92 pt** (passes 0–12 pt).
- Rendered at 90 dpi and inspected: no clipping, overlap, cramped text, or empty bottom strip.

## Update 2026-11-04

Rebuilt from inventory against `jd.md` (asked for "a better one"). Title and header unchanged (Software Engineering Intern, Mountain View, CA).

- NewsBreak reordered so the LLM / evaluation / debugging work comes first after the ownership line: alert pipeline (nb-llm-pipeline, "tuned 11 days in shadow" = the JD's evaluation), agentic search (nb-agentic-search), LLM failure diagnosis (nb-llm-failure, now with the fact that the 2,048-token cap truncates none of the observed successes; no claim the failure rate dropped).
- Backend bullet gains Prometheus / Grafana (nb-observability, JD: observability).
- Dropped the CronJob-outage half of the old debugging bullet to keep six NewsBreak bullets and two headline numbers each.
- Opening verbs varied: old page opened five bullets with "Built"; now no verb opens more than two.
- ZenAI bullet 1: "Built" → "Engineered" (za-mock-interview sole).
- Projects: dropped **ld-ece-fellow** (weakest line for this JD), added **pj-jobbing** (JD minimum qual: "fluency with AI coding harnesses"). Section renamed Projects. codingplans: "nerfed" → "cut caching" (tone rule).
- Skills: each row one line; removed the "Unit Testing, pytest, TDD" redundancy; added Prometheus, Grafana, asyncio, Redis Streams (nb-llm-failure), MCP, SSE; dropped HTML, CSS, MySQL, Supabase, Firebase, Jenkins, Linux, Pydantic, bge embeddings for space.
- Coursework order: LLM Systems first (CMU); Computer Architecture before Algorithms (UW).
- Still not used: cm-psc / cm-nl-safety (research needs a section; no room), nb-cronjob-outage, nb-eks-standup.

### Verification (final PDF, 2026-11-04)

- Page count: **1**, Letter, 792 pt. Bottom margin 25.92 pt.
- Last content bottom (pdftotext -bbox yMax, "facts." line): **754.76 pt**.
- Unused height: 792 − 25.92 − 754.76 = **11.32 pt** (passes 0–12 pt).
- Rendered at 90 dpi: no clipping, overlap, cramped text, empty strip, or one-to-two-word widows.
