# Selection — Twitch, Software Engineer I, Payments (San Francisco, TW9327, Greenhouse 8943553002)

## NewsBreak title

**Backend Engineer Intern.** The JD asks to "design and develop commerce/payments platform and services" and to own services end to end. Heading: plain "NewsBreak". Header city: Mountain View, CA (SF Bay).

## JD → items

| JD ask | Items |
|---|---|
| Payments / commerce domain (bonus) | nb-dramabreak-stripe (Stripe web checkout, signature-verified webhook as the only trusted fulfillment, idempotent with 60-second stale-pending reclaim) |
| Data modeling and schema design | nb-fastapi-backend (129 Pydantic models, 26 collections, ~48 indexes); hd-langchain-apis (schemas and REST APIs) |
| Detailed technical documentation | nb-jira-process (34 contract-first API specs, ~10,000 lines of docs, Jira backlog, onboarding) |
| Architect, build, operate services; AWS | nb-ownership `believable`; nb-eks-standup (EKS day 3, ArgoCD catch); nb-cronjob-outage |
| Security of services | nb-third-party-proxy (zero third-party credentials in the binary) |
| Design and code reviews | hd-mentor-process (PR reviews) |
| Data structures, algorithms | UW Algorithms, Data Structure & Programming III |

Go, Java in Skills only (no work bullet claims them). Ruby and C++ are not in inventory; not claimed.

## Bullets

NewsBreak (6): nb-ownership `believable`; nb-fastapi-backend with data model counts + test growth; nb-dramabreak-stripe; nb-jira-process `default`; nb-third-party-proxy + nb-eks-standup; nb-cronjob-outage.
Haddee (3): hd-lead-mvp `agile`; hd-langchain-apis `llm`; hd-mentor-process.
ZenAI (2): za-mock-interview `sole` + za-auth-db; iteration + recruiters + za-demos-contracts.
Projects (2): pj-jobbing; pj-cs537-os.
Skills: Python, Go, Java first; Backend & Data with Stripe; Cloud & CI/CD; Testing & Tools; Certifications kept.
Coursework: CMU Distributed Systems, Foundations of SE, Software Refactoring. UW Algorithms, Data Structure & Programming III, Operating Systems.

## Skipped

- nb-catalog-cache, nb-llm-failure: good backend lines but less payments-relevant than Stripe and docs; page full.
- nb-llm-pipeline, nb-agentic-search: LLM product work, not commerce.
- iOS items: not a payments-platform signal (DramaBreak named only for the Stripe line).
- Research, pj-my-av, pj-codingplans, ld-ece-fellow: lower fit.

## Page-fill check

- 1 page. Bottom margin 0.36in (25.92 pt) → content limit 766.08 pt. Last content yMax 764.89 pt. Unused 1.19 pt.
- First pass had a "rerun." widow; shortened jobbing, which left 14.6 pt, then filled with the ArgoCD catch on the EKS bullet.
- Rendered at 70 dpi: no empty strip, clipping, or overlap.

## Critique pass

- Opening verbs: Shipped (×2), Built, Wrote, Migrated, Diagnosed, Led, Designed, Broke down, Engineered, Iterated, Automated, Implemented.
- Stripe line: removed the repeated "fulfillment ... fulfillments"; now "idempotent processing with a 60-second reclaim of stale pending checkouts".
- Numbers: data-model counts are absolute scale; tests have a 25 baseline; docs counts are absolute.
- Weakest line: Haddee mentoring bullet; kept because the JD asks for design and code reviews.
