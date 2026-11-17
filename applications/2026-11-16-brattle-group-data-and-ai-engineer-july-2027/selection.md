# The Brattle Group — Data and AI Engineer, July 2027 — selection

## NewsBreak title
AI Engineer Intern — JD is applied AI / ML / LLM workflows (embeddings, RAG, classification, model evaluation). Heading plain "NewsBreak". Header city Mountain View, CA (San Francisco office).

## Used
- nb-llm-pipeline (believable + shadow + gate): bge embeddings, LLM scoring, LLM duplicate check, 11-day production shadow on 4,100+ decision rows, filler 34% → 4%; hand-graded alerts, categorical gate, rejected the 91% "roundup" rule that killed the two highest-reach real alerts ("embeddings, classification, model evaluation", "document assumptions, surface limitations", "explain how you evaluated performance and limitations")
- nb-agentic-search: RAG over hybrid retrieval (substring + Mongo $text + bge vector, RRF), server-resolved citations, entity resolution 20/20 ("retrieval-augmented generation", "vector search")
- nb-retired-detector: 19 hours of production data, 15 h too slow, corroboration kept as offline ground truth (practical judgment from imperfect data)
- nb-llm-failure (honest): 65% failure rate, Langfuse traces, binomial 49–66% vs observed 65% ("foundational statistics", "troubleshoot issues")
- nb-fastapi-backend: Python backend, 89 REST endpoints, ~1,450 offline tests in CI ("testing and reproducible workflows")
- hd-langchain-apis: LangChain resume parsing (text extraction from documents), schemas; hd-lead-mvp + hd-mentor-process: PR reviews, Git ("code review")
- za-mock-interview + za-demos-contracts: working AI-enabled application, recruiter input on scoring
- cm-nl-safety, cm-psc: research (multi-turn LLMs, Bayesian estimators, evaluation vs Adaptive MPC); "academic, collegial" team, applied R&D
- pj-my-av (short + pipeline facts): PyTorch, data pipeline over 33 h of video, GCP Vertex AI; pj-jobbing: agent workflow with a validator
- Skills: Python, SQL, NumPy, PyTorch first; AI row RAG / embeddings / hybrid retrieval; Git, pytest

## Skipped
- iOS items (nb-swiftui-app, nb-server-driven-ui, nb-live-activities, nb-app-store, nb-ads-max): not the JD; SportsBreak link rule applies only when an iOS bullet is printed
- nb-eks-standup, nb-cronjob-outage, nb-catalog-cache, nb-observability, nb-third-party-proxy: infra / backend depth
- nb-jira-process, nb-cross-dept, nb-dramabreak-*, nb-morning-digest, nb-coaching-marketplace
- cu-traffic-data (China Unicom SQL traffic analysis): strong SQL fit, but inventory says leave it off resumes by default
- pj-codingplans: dropped for space; pj-cs537-os, pj-wisconsin-autonomous, ld-ece-fellow

## Fit gaps (not claimed)
pandas, scikit-learn, notebooks / Jupyter, Azure, PDF / scan OCR extraction (not in inventory). Not added.

## Page-fill check
- 1 page; bottom margin 0.36in (25.92 pt) → content limit 766.08 pt
- iterations: first build 2 pages → shortened gate bullet (dropped 89 vs 90), shortened my-av to two lines, dropped GitHub Actions so the tools row fits one line
- final: last content yMax 760.63 pt → unused 5.5 pt; itemsep 0.7 pt (template)
- visual: rendered at 70 dpi; no empty strip, clipping, overlap, or cramped text

## Critique pass
- Tone: replaced the undefined "filler" with "alerts about non-events" / "non-events" (same fact: nothing-happened alerts).
- Opening verbs: "Built" was ×5 → search "Developed", backend "Grew", ZenAI "Engineered", my-av "Trained"; now Built ×1, Developed ×2.
- Accuracy: hybrid retrieval legs printed as substring, full-text, and vector (inventory), not "keyword".
- Weakest line: Grew the Python backend; kept as the only testing / CI evidence (JD lists testing and reproducible workflows).
