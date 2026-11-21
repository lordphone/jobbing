# Selection — Disney Entertainment & ESPN, Data Engineer I (10163612)

**NewsBreak title:** Backend Engineer Intern — data pipelines and services; he was the sole backend author. No data-engineer title exists in the list. Heading plain "NewsBreak".
**Header city:** Mountain View, CA (Santa Monica posting; pay table also lists SF, NY and Seattle; default).

## Bullets

NewsBreak (6):
1. nb-llm-pipeline — CronJob pipeline (ingest, embed, LLM-score), one decision row per item with why it fired (sent / below_bar / ...), 11-day shadow, 4,100+ rows, filler 34% → 4%. JD: batch pipelines, data quality checks, audit.
2. nb-fastapi-backend + nb-ownership — MongoDB backend, 89 endpoints, 26 collections, ~48 indexes, ~1,450 tests in CI; SportsBreak linked. JD: data modeling, testing plans.
3. nb-swiftui-app (analytics catalog: 72 events, typed emit methods, server-side allowlist) + nb-dramabreak-ads (A/B test read by click-through rate in Amplitude). JD: measuring subscriber movements and metrics. DramaBreak linked. Winner / lift not claimed (not recorded).
4. nb-cronjob-outage — 5-day silent outage. JD: monitoring rules, on-call triage.
5. nb-catalog-cache — 13.2 MB per user → 10.9 MB shared, 25–30 requests → 1. JD: performant ETLs.
6. nb-jira-process + nb-observability — Jira backlog, 34 API specs, ~10,000 lines of docs, Prometheus and Grafana. JD: detailed documentation, Scrum / Agile, monitoring.

Haddee (2): hd-langchain-apis `llm` (schemas); hd-lead-mvp `default` (Agile sprints).
ZenAI (1): za-mock-interview `sole` + za-auth-db (PostgreSQL, database interactions).
Research (1): cm-nl-safety (fill; Bayesian estimation).
Projects (2): pj-jobbing (validator over research files → data quality checks); pj-my-av `pipeline` (shuffling, temporal windowing, 240×320 frames).
Skills: Python and SQL first (basic qualifications); Data row second. Certifications kept.
Coursework: CMU Data Science for Software Engineering, Distributed Systems, Machine Learning. UW Algorithms, Data Structure & Programming III, Software Engineering.

## Skipped

- cu-traffic-data (SQL on traffic data): strong fit, but China Unicom stays off resumes by default (his rule, 2026-11-04). It goes on application-form work history.
- nb-agentic-search, nb-llm-failure: LLM-specific, less relevant to data engineering.
- iOS / ads items beyond the analytics catalog: low fit.
- ld-ece-fellow: tried as a third project line, replaced by research (more technical).
- Data warehousing tools (Snowflake, Spark, Airflow, etc.) are not named in the JD and not in inventory.

## Page-fill check

- Compiled with tectonic (2026-11-20 finish pass): **1 page**.
- Page height 792 pt, bottom margin 25.92 pt, last-content yMax 757.27 pt (pdftotext -bbox), **unused height 8.81 pt** (pass: 0–12).
- Visual check (pdftoppm render at 110 dpi): no empty strip at the bottom, no clipping, overlap or cramped text. No widows.
- Changed in the finish pass: nothing; the source passed as written.
- Left as is: "filler alerts" is the inventory's own wording (newsbreak.md believable line) and the 34% → 4% before/after gives it context.

## Critique pass

- Opening verbs: first draft opened four lines with Built; changed the pipeline bullet to Developed, jobbing to Created, my-av to Wrote. Built now opens one bullet.
- Weakest line: research (control/safety). Kept as fill after cutting ECE fellow.
- Numbers: 4,100+ rows and 34% → 4% in one bullet (two headline numbers); 72 events absolute.
