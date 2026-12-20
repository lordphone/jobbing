# Selection — neurohire.ai, AI & ML Engineer

## NewsBreak title

**AI Engineer Intern** — "AI & ML Engineer ... develop intelligent systems ... integrate AI/ML models into applications"; the NewsBreak LLM pipeline and search are AI product work. Plain "NewsBreak" heading. Header Mountain View, CA (remote, United States).

## Items used

- nb-llm-pipeline: bge embeddings, LLM 0–100 importance scoring, LLM same-story check; hand-graded alerts, prompt ablation, 11-day production shadow; filler 34% → 4% (printed "low-value alerts"). "Evaluate model performance", "validation techniques".
- nb-agentic-search: substring + Mongo `$text` + bge vector (hybrid), capped tool-calling agent, 20/20 logged queries.
- nb-retired-detector: 19 hours of production shadow, 901 min (15 h) from first article; corroboration kept as offline ground truth. Printed as a "detector", not a model, because it was corroboration-based.
- nb-llm-failure: 65% failure rate, Langfuse, 2048-token cap sized against p95 1,197 of successful reads. "Traced" and "sized", not "fixed" (no post-deploy confirmation).
- nb-fastapi-backend + nb-swiftui-app (installs): 89 endpoints, ~1,450 offline tests. "Integrate AI/ML models into applications".
- nb-eks-standup + nb-observability: EKS day 3, Docker, Prometheus / Grafana. "Docker, and model deployment practices".
- hd-langchain-apis (first: LLM features), hd-lead-mvp + hd-mentor-process.
- za-mock-interview + za-auth-db (AI scoring with recruiters), za-demos-contracts.
- pj-my-av pipeline + training (two lines, as the inventory allows): PyTorch, data preprocessing, CUDA, Vertex AI. cm-nl-safety + cm-psc: Bayesian estimation, probability, multi-turn LLMs.
- Coursework: Machine Learning, Large Language Model Systems, Data Science for Software Engineering; Large Language Models in Practice, Algorithms, Data Structure & Programming III.

## Skipped / gaps

- nb-catalog-cache, nb-cronjob-outage: systems work, less ML relevance; NewsBreak max of 6 reached.
- Not in inventory, not claimed: scikit-learn, Pandas, TensorFlow, Keras, Hugging Face, Azure, MLOps tooling, NLP / CV as listed skills.
- cu-traffic-data: off by default rule. pj-jobbing: dropped for the second research line.

## Verification

- tectonic → 1 page, Letter 792 pt. Bottom margin 25.92 pt. Last content yMax 761.96 pt → 4.12 pt unused (passes).
- Rendered and viewed at 70 dpi: no clipping, overlap, or empty strip.

## Critique pass

- First compile spilled Skills to page 2 with widows ("nothing.", "adaptation.", "frame processing."): tightened the search, ZenAI, research, and my-av lines. That left 18 pt; added a one-line za-demos-contracts bullet.
- "Story-detection model" corrected to "breaking-news detector" (it counted publishers, it was not a trained model). "Serves these models" changed to "behind these features".
- Weakest line: the EKS deploy / monitoring bullet. Kept: the JD lists Docker and deployment practices.
- Opening verbs: "Developed" opened three bullets; the PSC line now opens "Co-developed" (true to the PhD collaboration).
