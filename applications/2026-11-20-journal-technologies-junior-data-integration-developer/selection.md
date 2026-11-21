# Journal Technologies — Junior Data Integration Developer — selection

## NewsBreak title
Backend Engineer Intern — JD is data integration, ETL, SQL databases, scripts and job monitoring; he was sole backend author. Heading plain "NewsBreak". Header Mountain View, CA (LA / Logan / Victoria / remote US; not Canada-only).

## Used
- nb-fastapi-backend: 89 endpoints over 26 collections, 7 CronJobs, ~1,450 offline tests ("databases used in integration processes", "scripts ... automation")
- nb-third-party-proxy: nine third-party data integrations moved server-side, zero credentials in the app ("connect various data sources and systems", "data security")
- nb-llm-pipeline: scheduled pipeline that ingests, embeds, scores, and logs why each item was or was not sent; 4,100+ rows, 11 days, filler 34% → 4% ("ETL", "data validation and quality checks")
- nb-cronjob-outage + nb-observability: 5-day silent job outage, Prometheus / Grafana ("monitor data integration jobs and report on failures")
- nb-llm-failure: 65% run-failure rate in another team's pipeline via Langfuse ("report on failures")
- nb-jira-process: 34 API specs, ~10,000 lines of docs, Jira backlog ("documentation for data flows and mappings")
- hd-langchain-apis (schemas + APIs, resume parsing), hd-lead-mvp
- za-mock-interview + za-auth-db (PostgreSQL, database interactions), za-demos-contracts
- cm-nl-safety (fill)
- pj-jobbing: validator that checks every research file and returns failures ("data quality"); pj-my-av pipeline variant ("data transformations")
- Skills: SQL first, then Python / Java (JD's scripting examples); Data row with PostgreSQL, MySQL, MongoDB
- Coursework: Data Science for Software Engineering, Distributed Systems, Foundations of SE; Data Structure & Programming III, Algorithms, Software Engineering

## Skipped
- cu-traffic-data (SQL on large-scale traffic data): closest SQL evidence, but China Unicom is off resumes by default (his rule, 2026-11-04). Worth adding if he wants it for this role.
- Agentic search, catalog cache, iOS items: NewsBreak capped at 6

## Fit gaps (not claimed)
SSIS / Talend / Informatica, T-SQL, XML, GDPR / HIPAA compliance work, court / justice domain.

## Page-fill check
- Compiled with tectonic: 1 page. Bottom margin 25.92 pt (0.36 in), last-content yMax 759.94 pt, unused height 6.14 pt (pass, 0–12).
- Visual check (pdftoppm, 110 dpi): no empty strip, clipping, overlap, cramped text, or bullet widows.
- Changed: CMU coursework wrapped with "Engineering" alone; added Software Refactoring so the second line reads "Foundations of Software Engineering". Pipeline bullet: "filler alerts" (undefined jargon) → "no-event alerts". Height unchanged.

## Critique pass
- Opening verbs: Built ×2 (backend, ZenAI), Designed ×2 (pipeline, Haddee schemas); my-av changed to "Developed"
- Pipeline bullet: dropped "embed" jargon detail and LLM names, kept the decision log because it reads as data validation
- Trimmed pipeline and jobbing bullets that were close to 3 lines
