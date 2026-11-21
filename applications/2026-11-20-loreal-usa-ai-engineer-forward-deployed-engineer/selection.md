# Selection — L'Oréal USA, AI Engineer / Forward Deployed Engineer

**NewsBreak title:** AI Engineer Intern — JD title "AI Engineer", ML / GenAI / agentic workflows. Heading plain "NewsBreak".
**Header city:** New York, NY — the JD is Hudson Yards, NYC only, no Bay option.

## Bullets

NewsBreak (6):
1. nb-llm-pipeline — bge embed, LLM score, 7-day per-topic percentile gate, LLM same-story check, 11-day shadow on production traffic. JD: develop, evaluate, deploy LLM-powered applications.
2. nb-llm-pipeline `gate` — hand-graded alerts, nothing-happened median 89 vs 90 for confirmed events, categorical gate, filler 34% → 4%. JD: evaluating LLM applications.
3. nb-agentic-search — fixed RAG turn 1, bounded tool agent (≤3 hops, 5 tools), server-resolved citations. JD: agentic workflows, chaining LLMs.
4. nb-agentic-search `entities` — 20/20 logged queries, 206-entity catalog, embeddings ruled out by measurement.
5. nb-llm-failure — 65% failure rate via Langfuse, 2,048 cap vs p95 1,197. JD: monitoring models.
6. nb-ownership + nb-fastapi-backend — SportsBreak shipped (~6,000 installs), sole backend author, 89 endpoints, ~1,450 tests in CI. JD: testing, software engineering practices; SportsBreak linked.

Haddee (2): hd-langchain-apis `llm`; hd-lead-mvp `agile`.
ZenAI (2): za-mock-interview `sole` + recruiter scoring; za-demos-contracts `contracts` (JD: work with business stakeholders on use cases).
Research (1): cm-nl-safety (multi-turn LLMs, Bayesian estimators → statistics).
Projects (2): pj-my-av (PyTorch deep learning on GCP Vertex AI — JD names Vertex AI); pj-jobbing (agents).
Skills: GenAI & ML second; Cloud & MLOps names GCP, Vertex AI, Docker, Terraform, Jenkins, CI/CD, Git (all JD tools that are in inventory).
Coursework: CMU Machine Learning, Large Language Model Systems, Data Science for Software Engineering. UW Large Language Models in Practice, Software Engineering, Algorithms.

## Skipped

- nb-eks-standup, nb-cronjob-outage, nb-catalog-cache: infra; less relevant to an AI/DS role.
- iOS / ads items, nb-jira-process: low fit.
- cm-psc, pj-codingplans, pj-cs537-os, pj-wisconsin-autonomous, ld-ece-fellow: lower fit / no room.
- pandas, scikit-learn, SciPy, TensorFlow, LangGraph / CrewAI, Databricks, MLflow, DVC, diffusion models: in the JD, not in inventory, not claimed.

## Page-fill check

- Compiled with tectonic (2026-11-20 finish pass): **1 page**.
- Page height 792 pt, bottom margin 25.92 pt, last-content yMax 760.03 pt (pdftotext -bbox), **unused height 6.05 pt** (pass: 0–12).
- Visual check (pdftoppm render at 110 dpi): no empty strip at the bottom, no clipping, overlap or cramped text. No widows; shortest last line is "for 11 days before launch." Header is New York, NY because the JD is Hudson Yards only, with no Bay option.
- Changed in the finish pass: nothing; the source passed as written.
- Left as is: "filler alerts" is the inventory's own wording (newsbreak.md believable line) and the 34% → 4% before/after gives it context.

## Critique pass

- Opening verbs: Built ×2 (pipeline, my-av), Designed ×2, Led ×1, others once.
- Rewrote the pipeline bullet so the 7-day distribution reads as a selection gate, not as part of LLM scoring.
- Numbers: 89 vs 90 has its comparison; 34% → 4% stated once (bullet 2), not repeated in bullet 1.
- Weakest line: ZenAI contracts line (business, not technical). Kept: the JD stresses use-case shaping with business stakeholders.
