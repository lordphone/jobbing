# Selection — Esri, Spatial Data Engineer I (Greenhouse 5330537007)

## NewsBreak title

**Software Engineering Intern** — default. The JD is a data-engineering role ("Write and maintain Python and SQL scripts for data processing and loading"), not backend services or AI product work. Plain "NewsBreak" heading. Header city Mountain View, CA (Redlands-only posting; default rule).

## Items used

- nb-llm-pipeline: scheduled Python pipeline (ingest, embed, LLM score, LLM dedupe), one decision row per item, 4,100+ rows over 11 days of production shadow, filler 34% → 4%. Maps to "automate processes for acquiring and loading" and quality review. Embedding is bge, so only scoring and dedupe are credited to an LLM.
- nb-fastapi-backend + nb-ownership + nb-swiftui-app (installs): 26 collections, ~48 indexes, 129 Pydantic models, 89 endpoints, ~1,450 offline tests, ~6,000 installs. Maps to "data specifications ... into database models and tables".
- nb-agentic-search: hybrid retrieval (substring, `$text`, vector, RRF), 206-entity catalog, entity resolution as query rewriter, 20/20 logged queries. Closest inventory analogue to geocoding search (free text → catalog entity).
- nb-third-party-proxy: nine third-party integrations (SportsDataIO ×3, YouTube Data v3, ...) moved server-side, zero credentials in the binary. Maps to working with vendor data sources.
- nb-catalog-cache: 25–30 requests → 1; 13.2 MB per user → one 10.9 MB shared copy.
- nb-eks-standup + nb-observability + nb-cronjob-outage: EKS day 3, Docker/Helm/Jenkins, Prometheus/Grafana, 5-day CronJob outage (push-live-activities, so "notification job").
- hd-langchain-apis (first, for schemas), hd-lead-mvp + hd-mentor-process (Agile sprints; JD lists Scrum).
- za-mock-interview + za-auth-db (PostgreSQL, database interactions), za-demos-contracts.
- pj-my-av `pipeline` variant (data pipeline over 33 hours of footage), pj-jobbing (validators that check every research file — data-quality loop), cm-nl-safety (fill).
- Coursework: Data Science for Software Engineering, Distributed Systems, Machine Learning; Algorithms, Data Structure & Programming III, Operating Systems.

## Skipped / gaps

- cu-traffic-data (China Unicom, SQL on large-scale traffic data, district-level patterns): the most on-point SQL / spatial-ish fact in the inventory, but left off under the 2026-11-04 default rule. Flagged.
- Not in inventory, not claimed: GIS, ArcGIS / ArcMap, geocoding, OpenStreetMap, TIGER/Line, HERE / TomTom, stored procedures, ETL tools.
- iOS items (Live Activities, ads, App Store), Stripe, coaching marketplace, Jira process, retired detector, LLM failure debugging: lower fit for a data role.
- cm-psc, codingplans, cs537, Wisconsin Autonomous, ECE fellow: lower fit.

## Verification

- tectonic → 1 page, Letter 792 pt. Bottom margin 0.36 in = 25.92 pt. Last content yMax 762.46 pt → 3.62 pt unused (passes).
- Rendered and viewed (full page and bottom crop): no clipping, overlap, empty strip, or cramped text.

## Critique pass

- First compile ran to 2 pages (Skills spilled): merged Skills to four rows and dropped research, then 32.9 pt was empty, so research came back and the Practices row was restored.
- Search bullet ended with a one-word line ("nothing."): rewrote as "Built hybrid search (keyword, full-text, and vector) ..." to fit two lines; used the freed line to add Prometheus / Grafana to the deploy bullet.
- Corrected "scheduled data job" to "scheduled notification job" (the outage was the push-live-activities CronJob), and "nine third-party data integrations" to "nine third-party integrations, including three SportsDataIO data feeds" (APNs and LLM APIs are not data feeds).
- Weakest line: the cache bullet (performance, not data loading). Kept: it shows data sizing on a memory-limited service and there is no stronger unused data fact outside China Unicom.
- Opening verbs: Designed ×2, Built ×2, others once. No widows of one or two words. No skill outside inventory/skills.md.
