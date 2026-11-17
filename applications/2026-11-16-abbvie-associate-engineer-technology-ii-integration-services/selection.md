# AbbVie — Associate Engineer, Technology II (Integration Services) — R00153547 — selection

## NewsBreak title
Backend Engineer Intern — JD is APIs, middleware, and data exchange between systems; he was sole backend author. Heading plain "NewsBreak". Header city Mountain View, CA (Irvine; Mountain View is the default).

## Used
- nb-fastapi-backend (believable): first commit → 89 REST endpoints, 129 Pydantic models (request / response validation), ~1,450 offline tests in CI ("Build and configure API integrations", "Test integrations")
- nb-third-party-proxy: nine third-party integrations moved server-side, zero credentials in the iOS binary ("secure, reusable integrations", "external partners"); SportsBreak link on the backend bullet
- nb-dramabreak-stripe: Stripe web checkout, signature-verified webhook as the only trusted fulfillment, idempotent with 60 s stale-pending reclaim ("standards for security, error handling")
- nb-cronjob-outage + nb-observability: 5-day silent scheduled-job outage, ImagePullBackOff + Forbid concurrency explained in plain words, paired deadlines; Prometheus + Grafana ("Monitor and troubleshoot")
- nb-llm-failure: DeepInfra HTTP 402 swallowed by bare `except`, model-id fallback (PR #250); 65% failure rate traced in Langfuse to an unbounded reasoning loop ("review logs and error messages, diagnose failures")
- nb-jira-process: 34 contract-first API specs, ~10,000 lines of docs, Jira backlog ("technical specs, interface catalogs, runbooks", "track work in team tools")
- hd-langchain-apis, hd-lead-mvp, hd-mentor-process: schemas + REST APIs, Agile sprints, user stories ("Agile ceremonies")
- za-mock-interview, za-auth-db, za-demos-contracts: auth / DB, worked with recruiters and clients ("gather requirements with business partners")
- cm-nl-safety: fill (rule: keep research before leaving empty space)
- pj-jobbing; pj-wisconsin-autonomous (encoders): real-time data integration between hardware and the Jetson
- Skills: Python / Java / SQL / JavaScript first (JD names all four); APIs & Data row; Git, Agile/Scrum, Jira; AWS / GCP

## Skipped
- iOS items (nb-swiftui-app, nb-server-driven-ui, nb-live-activities, nb-app-store, nb-ads-max): not the JD
- nb-llm-pipeline, nb-agentic-search, nb-retired-detector, nb-morning-digest: LLM product work, weaker than integration items here
- nb-catalog-cache, nb-eks-standup: performance / infra depth; EKS is in Skills
- nb-dramabreak-ads, nb-coaching-marketplace, nb-cross-dept, nb-ownership
- cm-psc, pj-my-av, pj-codingplans, ld-ece-fellow; pj-cs537-os (tried, overflowed the page)

## Fit gaps (not claimed)
Postman, API gateways, middleware platforms (TIBCO, Boomi, MuleSoft, Kong, Azure Integration Services), EDI, XML, file transfer (not in inventory). Not added.

## Page-fill check
- 1 page; bottom margin 0.36in (25.92 pt) → content limit 766.08 pt
- iterations: 93.0 pt unused → added Research (cm-nl-safety), Wisconsin Autonomous, OS coursework → 2 pages → removed OS coursework → still 2 pages (Wisconsin wrapped) → shortened Wisconsin → fits but CMU coursework wrapped to a one-word line → swapped Data Science for SE for Software Refactoring (one line) and restored the full Wisconsin "encoders" line
- final: last content yMax 759.37 pt → unused 6.7 pt; itemsep 0.7 pt (template)
- visual: rendered at 70 dpi; no empty strip, clipping, overlap, or cramped text

## Critique pass
- Weakest line: Research (LLM safety specs); kept as fill, no stronger unused integration item fits.
- Tone: replaced Kubernetes jargon (ImagePullBackOff, Forbid concurrency) with plain words ("a failed image pull left the job stuck, so every later run was skipped").
- ZenAI second bullet reworded from "Gathered requirements" to "Worked with recruiters ... iterated with clients" to stay with inventory wording.
- Opening verbs: all distinct except none repeated more than once.
