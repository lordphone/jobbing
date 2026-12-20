# Selection — Senseye, AI Engineer (Workable 56F6BB2046)

## NewsBreak title

**AI Engineer Intern** — the JD is "AI Engineer", building and evaluating deep learning models; the NewsBreak work used here is LLM scoring, retrieval, and evaluation. Plain "NewsBreak" heading. Header city Mountain View, CA (Austin-only posting, so the default applies).

## Items used

- nb-llm-pipeline: embed (bge), LLM score, LLM duplicate check; 11-day production shadow; filler 34% → 4% ("Run experiments carefully", "design evaluations that reflect real-world use"). Only scoring and the duplicate check are credited to an LLM.
- nb-llm-pipeline (gate facts): hand-graded alerts, nothing-happened median 89 vs 90 for confirmed events, categorical gate, 127-alert holdout. Maps to "why a good test score isn't the same as a working product".
- nb-retired-detector: 19 hours of production data, 901 min p50 (15 h) from first article, kept corroboration as offline ground truth. Maps to "write up what you found, including negative results".
- nb-agentic-search: keyword + `$text` + vector retrieval; rejected embeddings after measuring against span matching; 20/20 logged queries.
- nb-llm-failure: 65% failure rate, Langfuse traces, unbounded reasoning loop, 2048-token cap vs p95 1,197. Worded "diagnosed" and "sized", not "fixed" (no post-deploy confirmation).
- nb-fastapi-backend + nb-ownership + nb-swiftui-app (installs): 89 endpoints on EKS, ~1,450 offline tests in CI. Maps to "clean, tested Python".
- hd-lead-mvp + hd-mentor-process; hd-langchain-apis (short).
- za-mock-interview + za-auth-db; za-demos-contracts + scoring iteration with recruiters.
- pj-my-av (two lines): PyTorch CNN-GRU on 20-frame video, 33 hours of Comma2k19, shuffling and temporal windowing, 240×320 frames, local CUDA + Vertex AI, streaming inference. Strongest match for video data and training models yourself.
- cm-nl-safety and cm-psc: graduate research, multi-turn LLMs, Bayesian estimators, PSC vs Adaptive MPC.
- Coursework: Machine Learning, Large Language Model Systems, Data Science for Software Engineering; Large Language Models in Practice, Algorithms, Data Structure & Programming III.

## Skipped / gaps

- Not in inventory, not claimed: self-supervised / contrastive learning, Weights & Biases, multi-GPU training, TensorFlow, scikit-learn, healthcare data.
- iOS, ads, Stripe, Live Activities, Jira, coaching marketplace: off-JD.
- nb-eks-standup, nb-cronjob-outage, nb-catalog-cache: infra, weaker than the evaluation items for this JD.
- pj-jobbing: tried as a fill line; it pushed the page to two, so cut.
- cu-traffic-data: left off by the default rule.

## Verification

- tectonic → 1 page, Letter 792 pt. Bottom margin 25.92 pt (0.36 in). Last content yMax 759.97 pt → 6.11 pt unused (passes).
- Rendered and viewed: no clipping, overlap, or empty strip.

## Critique pass

- Widows fixed: "shipping." on the gate bullet, "adaptation." on research, "inference." on the my-av training line.
- Dropped "over live video frames" from the my-av line; the inventory says streaming inference only.
- Removed OpenCV from Skills (no work behind it for this JD).
- "Filler alerts" printed as "low-value alerts"; "corroboration" printed as "publisher-count".
- Weakest line: the Haddee schemas/API line. Kept as one line to fill the page; the alternative (pj-jobbing) overflowed.
- Opening verbs: Designed, Built, Developed each appear twice; none more.
