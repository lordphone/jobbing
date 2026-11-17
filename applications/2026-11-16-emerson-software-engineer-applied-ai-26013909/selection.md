# Emerson — Software Engineer - Applied AI (Test & Measurement) — 26013909 — selection

## Eligibility flag
The JD and Emerson's work-authorization block both say: individuals with temporary visas such as E, F-1 (including those with OPT or CPT), H-1, H-2, L-1, B, J or TN "are not eligible for hire". He is on F-1 and would work on OPT or TN, so this posting excludes him by name. Built anyway (same handling as McKesson); he decides whether to apply.

## NewsBreak title
AI Engineer Intern — JD is applied AI as product work: "LLMs, context engineering, MCP, RAG, AI evaluation, training/inference, and agentic workflows". Heading plain "NewsBreak". Header city Mountain View, CA (Austin is not a header option).

## Used
- nb-agentic-search (default + design): SSE, RAG over hybrid retrieval, tool-calling agent ≤3 hops / 5 tools, 20/20 ("RAG", "agentic workflows")
- nb-llm-pipeline (believable + gate + shadow): embeddings, LLM scoring, LLM duplicate check, 11-day production shadow, categorical gate after hand-grading, filler 34% → 4% ("AI evaluation", "deploying, monitoring, or evaluating AI solutions")
- nb-llm-failure (llm + honest): 65% failure rate, Langfuse, 16,384 ceiling, 2,048 cap vs p95 1,197 ("monitoring AI solutions", "reliability")
- nb-retired-detector: 19 hours of production shadow, 901 min (15 h) p50 vs 1.8 min pipeline, corroboration kept as offline ground truth ("AI evaluation", data-driven decisions). Printed "publisher-count" for "corroboration (how many publishers covered a story)"
- nb-fastapi-backend + nb-eks-standup: FastAPI / MongoDB, 89 REST endpoints, AWS EKS, ~1,450 offline tests ("software design, testing", "APIs")
- nb-ownership + nb-third-party-proxy: SportsBreak ~6,000 installs, nine integrations incl. LLM + embedding APIs server-side, zero keys ("full-stack prototyping")
- hd-lead-mvp + hd-langchain-apis: React / Next.js / FastAPI / Supabase MVP, LangChain resume parsing and job matching
- za-mock-interview (sole) + za-demos-contracts: LLM app, AI scoring matched to real hiring with recruiters, three 200–500-person companies ("work closely with customers")
- cm-nl-safety (default): multi-turn LLMs → formal safety specs, Bayesian estimators for real-time friction adaptation (closest to "AI-assisted interpretation of measurement data")
- cm-psc (default): PSC with PhD researchers, beat Adaptive MPC in 3-DOF simulations under uncertainty incl. ice ("engineering domains beyond software")
- pj-my-av: PyTorch CNN-GRU, 33 hours Comma2k19, local CUDA + GCP Vertex AI, streaming inference ("PyTorch", "training/inference")
- pj-codingplans: LLM plan evaluation (KV caching, long context, needle-in-a-haystack) ("AI evaluation")
- Skills: Python first; AI & ML row with RAG, agents, MCP, LangChain, Langfuse, PyTorch, NumPy (JD names MCP, RAG, PyTorch, NumPy)

## Skipped
- nb-catalog-cache, nb-cronjob-outage, nb-observability, nb-server-driven-ui, iOS-only items, nb-dramabreak-*: not the JD
- nb-morning-digest: third LLM product line; search, alerts and failure diagnosis cover it
- pj-jobbing: agentic, but would cost two lines; my-av and codingplans carry training/inference and evaluation, which the JD names
- pj-wisconsin-autonomous: measurement-adjacent (encoders), but every one-line version spilled to page 2; cut for space
- hd-mentor-process, ld-ece-fellow, pj-cs537-os

## Fit gaps (not claimed)
Pandas, Scikit-Learn, anomaly detection, test and measurement systems or test automation hardware, context engineering by name. Not added.

## Page-fill check
- 1 page; bottom margin 0.36in (25.92 pt) → content limit 766.08 pt
- iterations: first build 2 pages → alert and ZenAI bullets to 2 lines, skills rows to one line each, Wisconsin Autonomous dropped → 20.9 pt unused → added the offline-ground-truth fact to the detector bullet → 7.5 pt
- final: last content yMax 758.56 pt → unused 7.52 pt; itemsep 0.7 pt (template)
- visual: rendered at 60 dpi; no empty strip, no clipping, overlap, or cramped text

## Critique pass
- Opening verbs: "Built" ×2, others unique
- Weakest line: SportsBreak / proxy bullet; kept because it shows LLM and embedding APIs integrated in a shipped product and is the only shipped-app scale number
- Skills: dropped hybrid retrieval and bge embeddings from the AI row to keep it on one line (both still appear in bullets); "Claude Code / AI coding tools" printed with its inventory name
- Widows: detector bullet ends "truth for evaluation." (three words); tied "15~hours" so the number and unit stay together
