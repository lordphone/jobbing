# Selection — Garner Health, Associate Applied Scientist

## NewsBreak title

**AI Engineer Intern** — the JD is applied ML / algorithmic systems ("ML, optimization, heuristics, expert systems"; "modern LLM tooling and eval frameworks"), and the strongest NewsBreak work for it is the LLM scoring and selection system. No "applied scientist" title exists in the printed-title list. Header prints New York, NY: the posting is New York HQ only, with no Bay option.

## JD ask → items

| JD ask | Items |
|---|---|
| Ship production algorithmic systems end-to-end | nb-llm-pipeline (LLM score → per-topic 7-day percentile select → caps; shipped live) |
| Define metrics, validate before shipping | nb-llm-pipeline `shadow` + `gate` (11 days, 4,100+ decisions, hand-graded 89 vs 90, categorical gate, 34% → 4%) |
| Judgment between ML, heuristics, simple rules | nb-llm-pipeline rejected roundup rule (91% of filler vs 218 / 123-device alerts); nb-retired-detector; nb-agentic-search `entities` (deterministic resolution after measurements ruled out embeddings) |
| Rigorous, well-validated work | nb-llm-failure `honest` (binomial 49–66% vs observed 65%, cap sized against p95) |
| Statistics / data the models depend on | cm-psc; cm-nl-safety (Bayesian estimators) |
| Python, SQL, AWS, PyTorch, LLM tooling and evals | Skills rows; pj-my-av (PyTorch); pj-codingplans (provider evals) |
| Present to stakeholders / AI tools | hd-langchain-apis; za-mock-interview + za-demos-contracts (scoring tuned with recruiters, demos, contracts) |

## Bullets

- NewsBreak (6): nb-llm-pipeline design (percentile select, caps); nb-llm-pipeline shadow + gate; nb-llm-pipeline rejected rule; nb-retired-detector `default` (without the −882 lines); nb-agentic-search `entities` + eval-against-real-catalog fact; nb-llm-failure `honest` (no post-deploy claim).
- Haddee (2): hd-lead-mvp `agile`+`default`; hd-langchain-apis `short`.
- ZenAI (1): za-mock-interview `sole` + recruiter-matched scoring + za-demos-contracts `contracts`.
- Research (2): cm-psc `default`; cm-nl-safety reordered (Bayesian estimators first, without LuGre).
- Projects (2): pj-my-av; pj-codingplans.
- Skills: Python, SQL first; ML & Statistics row (PyTorch, NumPy, CUDA, Bayesian estimation, bge embeddings, LLM tool calling); Data & Tools; Cloud; Certifications kept.
- Coursework: CMU Machine Learning, Data Science for Software Engineering, Large Language Model Systems. UW Algorithms, Large Language Models in Practice, Data Structure & Programming III.

## Skipped

- nb-ownership, nb-fastapi-backend, nb-eks-standup, nb-catalog-cache: production engineering, but the JD says this is an algorithms role; the six alert / search / evaluation lines are closer. Means the page never names SportsBreak.
- Mobile items (nb-swiftui-app, nb-live-activities, nb-ads-max): not relevant.
- cu-traffic-data (China Unicom SQL analysis): left off by his rule (2026-11-04).
- pandas, XGBoost, Snowflake, HuggingFace: not in inventory; not claimed.

## Page-fill check

- 1 page. Bottom margin 0.36in (25.92 pt) → content limit 766.08 pt. Last content yMax 758.93 pt. **Unused 7.15 pt.**
- First compile ran to 2 pages (the last line of codingplans spilled). Dropped RAG from the ML & Statistics Skills row so "agents" no longer wrapped onto a second line.
- Visual check (finish pass): recompiled with tectonic, rendered with pdftoppm at 110 dpi, and inspected the PNG. Passed: no empty strip, clipping, overlap, cramped text, or widows. No changes needed.

## Critique pass

- Weakest line: Haddee 8-intern lead. Kept as the only leadership evidence; the JD asks for presenting to senior stakeholders.
- Three bullets come from one system (nb-llm-pipeline). Kept: each shows a different JD skill (objective design, validation, judgment on a rule), and they answer the JD's "frame the objective, define metrics, validate before shipping" ask directly.
- Opening verbs: Designed ×2 (alert system, Haddee schemas); all others unique.
- Numbers: 34% → 4% appears once; 89 vs 90 labeled as medians; "15 hours too slow" given with its 901 min vs 1.8 min basis.
