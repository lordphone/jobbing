# Selection — Nexxen, Data Engineer

## NewsBreak title

**Software Engineering Intern** — the default; "Data Engineer" has no matching printed title, and the work asked for is pipelines plus backend services (same choice as the Cisco Data & AI role). Plain "NewsBreak" heading. Header city Mountain View, CA (Bellevue, not Bay; default).

## Items used

- nb-llm-pipeline: ingest → embed → LLM score → LLM dedupe in a Kubernetes CronJob, ~1,200 LLM calls/day, per-item decision log, 4,100+ shadow decision rows, 34% → 4%. "Build and maintain ... data pipelines", "monitor ... data quality". Embedding (bge) is not credited to an LLM.
- nb-agentic-search (retrieval facts): substring + Mongo `$text` + vector fused by RRF; failed legs degrade to survivors; 20/20 entity resolution.
- nb-fastapi-backend: 89 endpoints, 26 collections, 7 CronJobs, ~1,450 offline tests, CI gate. "Clean, tested code".
- nb-catalog-cache: 13.2 MB per user → one 10.9 MB copy near the memory limit; 25–30 requests → 1. Performance.
- nb-llm-failure + nb-cronjob-outage: "help troubleshoot production issues". "Traced" for the LLM pipeline (no post-deploy result); "fixed" for the CronJob.
- nb-eks-standup + nb-observability + nb-swiftui-app (72-event catalog): Docker, Kubernetes, AWS EKS, Prometheus / Grafana (extra credit), "self-serve analytics".
- hd-langchain-apis, hd-lead-mvp; za-mock-interview, za-auth-db, za-demos-contracts.
- pj-jobbing (first in Projects): Claude Code agent skills, the JD's top AI-tool ask ("particularly Claude (e.g., Claude Code)"). pj-my-av: ML data pipeline, training, streaming inference ("productionizing ... machine learning models"). pj-codingplans: LLM evaluation. cm-nl-safety: multi-turn LLMs.
- Coursework: Distributed Systems, Data Science for Software Engineering, Machine Learning; Algorithms, Operating Systems, Large Language Models in Practice.

## Skipped / gaps

- Not in inventory, not claimed: Spark, Hadoop / HDFS, Kafka, Vertica, ClickHouse, Ray, MLflow, Superset, Looker, GitLab, Athena, Kinesis. Asks "2+ years of data engineering experience"; weak on the big-data stack, flag.
- cu-traffic-data (SQL on large-scale traffic data): the closest data-engineering fact, but off under the 2026-11-04 default rule. Flagged.
- Large Language Model Systems cut from CMU coursework (its wrap left a three-word line). Helm and CI/CD dropped from the Infra row (Helm stays in a bullet) to keep it to one line.
- iOS, ads, Stripe, coaching marketplace: off-JD.

## Verification

- tectonic → 1 page, Letter 792 pt. Bottom margin 25.92 pt (0.36 in). Last content yMax 762.40 pt → 3.68 pt unused (passes).
- Rendered and viewed: no clipping, overlap, or empty strip.

## Critique pass

- First build passed (5.7 pt) but had widows ("return nothing.", "for a rerun.", "Prometheus, Grafana" wrap, CMU coursework wrap). Fixed by tightening those lines, then used the space for the second ZenAI bullet and codingplans.
- codingplans: inventory "nerfed" printed as "cut caching" (tone rule).
- Weakest line: Haddee team-lead bullet. Kept; the remaining unused items (iOS) are weaker for a data role.
