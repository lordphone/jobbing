# Selection — Twitch, Software Engineer I, Product Engineering - Discovery & Recommendations (TW9364)

## NewsBreak title
**Full-Stack Engineer Intern** — JD: "We are looking for a full-stack product-minded engineer who wants to own features from the ranking logic ... to what the users see on screen". Heading plain "NewsBreak".

## Header
Mountain View, CA — San Francisco posting.

## Items used
- NewsBreak 1 — nb-ownership (believable) + nb-live-activities (ActivityKit, shared ScoreboardKit across both targets). Owns features end to end; bonus "mobile experiences on iOS".
- NewsBreak 2 — nb-agentic-search: hybrid retrieval (substring, Mongo $text, bge vector) fused by RRF with 7-day half-life recency; entity resolution 20/20. Maps to "retrieve and rank content", "embedding-based models", "vector search".
- NewsBreak 3 — nb-llm-pipeline: embed, LLM-score, percentile vs topic's rolling 7-day distribution; 11-day production shadow; filler 34% → 4%; rejected the roundup rule that caught 91% of filler but killed the two highest-reach real alerts. Maps to "pushed back on a launch because..." and ranking logic.
- NewsBreak 4 — nb-catalog-cache (25–30 requests → 1 call; first page 2.8 MB → ~0.27 MB) + nb-server-driven-ui (27 widget types, no App Store release). Maps to "build the home feed ... front-end surfaces that present recommendations".
- NewsBreak 5 — nb-fastapi-backend (believable, shortened) + nb-morning-digest (5,026 users). Tests gating CI ("Care about quality").
- NewsBreak 6 — nb-swiftui-app (72-event analytics catalog, typed emit methods) + nb-dramabreak-ads (A/B test on menu options, click-through in Amplitude; no winner or lift claimed). Maps to "Run experiments", "analyzing or running online experiments".
- Haddee — hd-lead-mvp + hd-mentor-process (user stories, PR reviews); hd-langchain-apis. React front end.
- ZenAI — za-mock-interview (iterated scoring and UI from user testing: product intuition); za-demos-contracts.
- Projects — pj-my-av (streaming inference: ML serving), pj-jobbing (AI tooling with validators: "habit of checking its output"), cm-nl-safety, ld-ece-fellow (fill).
- Skills — Languages lead with Python, Go, Java, TypeScript (JD: Go, Java, Python; React); Search & ML row for retrieval / embeddings; Certifications kept.
- Coursework — CMU: ML, Distributed Systems, Data Science for SE; UW: Algorithms, Data Structure & Programming III, Mobile Computing Lab (JD: data structures, algorithms, distributed systems).

## Items skipped
- nb-eks-standup, nb-cronjob-outage, nb-llm-failure, nb-observability: infra detail, lower value for a product team.
- nb-ads-max, nb-dramabreak-stripe, nb-third-party-proxy: not about discovery.
- pj-codingplans: tried as a fourth project; spilled to two pages.
- GraphQL, Flink, Kafka, Spark, OpenSearch, DynamoDB: not in inventory, not claimed.

## Page-fill check
- Pages: 1
- Bottom margin: 25.92 pt; page height 792 pt
- Last content yMax: 762.29 pt
- Unused height: 3.79 pt (within 0–12)
- First compile left 59.44 pt; filled with Live Activities, the rejected-filter judgment, Haddee process, research and ECE fellow lines.
- Visual check: rendered at 80 dpi; no empty strip, clipping, overlap or cramped text.

## Critique pass
- "Built" opened three bullets; analytics bullet → "Instrumented".
- Removed first-person "and I" from two NewsBreak bullets; fixed the "alerts." and "widget." widows and "Supabase" alone on the Full Stack row.
- Weakest line: ECE Fellow. Kept as fill; codingplans was the stronger candidate but did not fit.
- Flag: JD says "1+ years of industry software development experience (internships do not count toward this)".
