# Visa — Software Engineer (Payments Products) — selection

## NewsBreak title
Software Engineering Intern — JD title is "Software Engineer"; the GenAI / RAG work is carried by the bullets rather than an AI title. Heading plain "NewsBreak" (product team, not a new-venture JD).

## Used
- nb-agentic-search (default + design): RAG over hybrid retrieval, tool-calling agent on follow-ups, 20/20 previously empty queries ("conversational AI, RAG architectures")
- nb-agentic-search (grounded): index-only citations, failed retrieval legs degrade to survivors, SSE ("model robustness", "error handling", "resilience")
- nb-llm-pipeline (believable / gate): embeddings, LLM scoring, LLM duplicate check, hand-graded categorical gate, 11-day production shadow, filler 34% → 4% ("evaluation", "AI components within enterprise applications")
- nb-llm-failure (llm + honest): 65% failure rate, Langfuse, 16,384 ceiling, 2,048 cap vs p95 1,197 ("common robustness issues in AI systems")
- nb-fastapi-backend (believable): 89 endpoints, 7 CronJobs on AWS EKS, ~1,450 offline tests in CI ("CI/CD", "automate testing and deployment")
- nb-ownership + nb-third-party-proxy: shipped SportsBreak, ~6,000 installs, nine integrations server-side, zero API keys in the app ("security", "API and integration")
- hd-langchain-apis, hd-lead-mvp + hd-mentor-process: LangChain features; React MVP, PR reviews ("Agile/Scrum", "React")
- za-mock-interview + za-auth-db, za-demos-contracts: LLM web app, auth / session / DB
- cm-nl-safety: multi-turn LLMs mapped to formal specs (NLP preferred qualification)
- pj-my-av (pipeline + training facts): PyTorch training, data preprocessing, streaming inference ("TensorFlow, PyTorch", "data preprocessing")
- Skills: Python, Java, JavaScript first (JD: Java, Python, NodeJS); AI row second; Kubernetes, Docker, Redis Streams (JD names Kubernetes, Docker, Redis)

## Skipped
- nb-catalog-cache, nb-eks-standup, nb-cronjob-outage, nb-observability: infra depth; the backend bullet covers EKS / CI
- nb-morning-digest: a third LLM product line; search + alerts cover GenAI better
- nb-jira-process, nb-cross-dept: process; weaker than the AI lines for this JD
- iOS-only items (nb-swiftui-app detail, nb-live-activities, nb-ads-max, nb-app-store, nb-server-driven-ui): not the JD
- pj-jobbing, pj-codingplans: no room after research + my-av; my-av backs the PyTorch / preprocessing preferences
- cm-psc, ld-ece-fellow, pj-cs537-os, pj-wisconsin-autonomous

## Fit gaps (no inventory backing, not claimed)
NodeJS, C#, C++, Angular, TensorFlow, scikit-learn, fine-tuning, model compression, cryptography / SSDLC. Not added.

## Page-fill check
- 1 page; bottom margin 0.36in (25.92 pt) → content limit 766.08 pt
- first build 6.2 pt unused; after critique edits 20.3 pt → added auth / session / DB to the ZenAI bullet
- final: last content yMax 759.23 pt → unused 6.9 pt; itemsep 0.7 pt (template)
- visual: no empty strip, no clipping, overlap, or cramped text

## Critique pass
- Weakest line: second ZenAI bullet (client demos); kept as the only customer-facing line, Visa asks for cross-functional work
- Opening verbs: "Built" was on 3 bullets → backend bullet now "Grew"
- Widows: search bullet ended "queries right." on its own line → dropped "(fused by RRF)" to keep it at 2 lines
- Robustness bullet opens "Made its answers robust" to tie it to the JD's robustness preference without restating it; every clause is a nb-agentic-search fact
