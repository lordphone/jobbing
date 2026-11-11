# Selection — OKX, Machine Learning Engineer — Risk & AI (8201140003)

## NewsBreak title

**AI Engineer Intern.** The JD is ML models plus "AI agents ... tool calling, retrieval, or workflow automation" and AI coding tools as daily work. Heading: plain "NewsBreak". Header city: Mountain View, CA (San Jose, Bay Area).

## JD → items

| JD ask | Items |
|---|---|
| AI agents / LLM apps: tool calling, retrieval | nb-agentic-search (`default` / `design`: fixed RAG turn 1, capped tool loop, RRF hybrid retrieval, server-resolved citations; `entities`) |
| Evaluate models; balance detection against customer experience; reduce false positives | nb-llm-pipeline (`believable` / `shadow`: 11-day production shadow, 4,100+ decision rows, 34% → 4%; `gate`: 89 vs 90 scores, categorical gate, rejected 91% rule that blocked the two highest-reach real alerts) |
| Monitor impact, debugging, production reliability | nb-llm-failure (`honest`: Langfuse, 16,384 ceiling, 2,048 cap vs p95), nb-fastapi-backend (`believable`), nb-observability |
| Deep learning, Python, training / evaluating models, data pipelines | pj-my-av (`pipeline` + training on CUDA / Vertex AI), cm-psc, cm-nl-safety (Bayesian estimators) |
| Regular use of AI coding tools | pj-jobbing, Skills (Claude Code / AI coding tools) |
| LLM evaluation (nice to have) | pj-codingplans (KV cache, long context, needle-in-a-haystack tests) |
| Fluency in Mandarin (nice to have) | Skills → Languages (Mandarin) |
| XGBoost / LightGBM, fraud / ATO, reinforcement learning, fine-tuning | not in inventory; not claimed |

## Bullets

NewsBreak (6): nb-llm-pipeline `believable` (+4,100+ rows from `shadow`); nb-llm-pipeline `gate` facts; nb-agentic-search `design` (condensed); nb-agentic-search `entities` (20/20, rejected embeddings with measurements, eval harness on the real catalog); nb-llm-failure `honest` (no claim of a confirmed fix); nb-fastapi-backend `believable` + nb-observability.
Research (2): cm-psc `default` (+ ice from facts); cm-nl-safety `default`.
Haddee (1): hd-lead-mvp + hd-langchain-apis fused. ZenAI (1): za-mock-interview `sole` + recruiter scoring + za-demos-contracts.
Projects (3): pj-my-av `pipeline` + `training`; pj-jobbing; pj-codingplans ("nerfed" rewritten as "weakened").
Skills: ML & LLM first (PyTorch, NumPy, RAG, tool calling / agents, Langfuse, Bayesian estimation); Languages second, with Mandarin. Certifications kept.
Coursework: CMU Machine Learning, Large Language Model Systems, Data Science for SE. UW Large Language Models in Practice, Algorithms, Operating Systems.

## Skipped

- nb-ownership, nb-swiftui-app, nb-live-activities, nb-ads-max, nb-app-store, nb-server-driven-ui: mobile product work, not ML.
- nb-retired-detector: good judgment story, but the pipeline and gate bullets already carry the measured-evaluation point.
- nb-catalog-cache, nb-eks-standup, nb-cronjob-outage, nb-third-party-proxy: infra; backend bullet covers deployment.
- Second Haddee / ZenAI lines: cut to make room for research and a third project.
- Removed in fitting: CUDA (shown in my-av), MCP, hybrid retrieval (RRF named in bullet) from Skills.

## Constraints

- nb-llm-failure: states the diagnosis and the sized cap, not a confirmed fix (no post-deploy confirmation).
- No YOE stated, but the $214.7–322.0K range reads mid-level, and the core asks (XGBoost / LightGBM, fraud / ATO) are not in inventory. Weak fit; flagged.

## Page-fill check

- 1 page. Bottom margin 0.36in (25.92 pt) → content limit 766.08 pt. Last content yMax 755.38 pt. Unused 10.70 pt.
- Rendered at 80 dpi: no empty strip, clipping, overlap, or wrapped Skills rows.

## Critique pass

- Started 2.7 pt over with widows ("alerts from 34% to 4%.", "real alerts.") and a wrapped ML Skills row; tightened both bullets to two lines, trimmed the row, and added codingplans (LLM evaluation, a nice-to-have) as fill.
- Tone: "filler alerts" is insider jargon; rewritten as "alerts on non-events".
- Opening verbs: Built ×4 → alert pipeline "Designed", ZenAI "Engineered". Now Built ×2, Developed ×2.
- Weakest line: PSC research (control theory, not fraud). Kept: it is the only ML-modeling evidence besides my-av, and the JD asks for a strong ML foundation.
