# Selection — Adobe 2027 University Graduate - Software Engineer (R172083)

JD: general new-grad SWE across web, mobile, data, platform. Emphasis on high-quality, testable code, full SDLC (design, code review, testing, debugging, deployment, documentation), AI-assisted tooling used with sound judgment, quality / performance / reliability, Java / Python / C++ / JavaScript.

## Header / titles

- Header city: Mountain View, CA (JD lists San Jose and San Francisco alongside NY, Seattle, Austin, Lehi).
- NewsBreak printed title: **Software Engineering Intern** — default for a general "Software Engineer" JD. The JD does not abbreviate to SWE, and no narrower title (backend, iOS, AI) fits a cross-org posting.
- NewsBreak heading: plain "NewsBreak" (not a new-ventures role).

## Used

| Bullet | Item ids | Facts |
|---|---|---|
| NB 1 | nb-ownership, nb-swiftui-app | primary iOS engineer, sole backend author, App Store, ~6,000 installs, 1,119 peak DAU |
| NB 2 | nb-fastapi-backend | first commit, 89 endpoints, 7 CronJobs on EKS, ~1,450 offline tests, ruff / pyright / pytest CI gate ("testable", "testing", "deployment") |
| NB 3 | nb-catalog-cache | 25–30 requests → 1 call, cache written by an AI agent and tested by him, per-user key never hit, shared copy as pod memory neared limit ("AI-assisted tooling … ensuring quality, correctness"; "performance") |
| NB 4 | nb-cronjob-outage | 5-day silent outage, ImagePullBackOff + Forbid, paired deadlines ("debugging", "reliability") |
| NB 5 | nb-agentic-search | SSE, RAG first turn, capped tool-calling agent, 20/20 logged queries |
| NB 6 | nb-jira-process | Jira backlog, 34 API specs, ~10,000 lines of docs, onboarded second engineer ("documentation", "collaborate") |
| Haddee 1 | hd-lead-mvp, hd-langchain-apis | 8 interns, Agile, React / Next.js / FastAPI / Supabase, GCP App Engine, schemas + REST APIs |
| Haddee 2 | hd-mentor-process | user stories, PR reviews ("code review"), testing protocols |
| ZenAI 1 | za-mock-interview, za-auth-db | sole engineer, 0→1, auth / session / DB |
| ZenAI 2 | za-demos-contracts, za-mock-interview | user testing, recruiters, three 200–500-person companies ("customer-focused") |
| Research | cm-nl-safety | NL → formal specs, Bayesian estimators |
| Projects | pj-codingplans, ld-ece-fellow | |

- Coursework: CMU — Foundations of Software Engineering, Distributed Systems, Software Refactoring; UW — Algorithms, Data Structure & Programming III, Operating Systems (JD: "data structures, algorithms").
- Skills: Languages first with the JD's named languages (Python, Java, JavaScript; C as nearest to C++); Testing & Tools row second for testing / CI / AI-assisted tooling; both AWS certifications kept.

## Skipped

- nb-llm-pipeline, nb-retired-detector, nb-llm-failure: AI-heavy; one AI bullet (search) is enough for a general SWE posting.
- nb-server-driven-ui, nb-live-activities, nb-app-store, nb-ads-max: mobile depth; the JD only lists mobile as one area among several.
- nb-eks-standup, nb-observability, nb-third-party-proxy: lower priority than the testing / debugging story; room limited by the 6-bullet cap.
- nb-dramabreak-*, nb-coaching-marketplace, nb-manual-broadcast, nb-morning-digest, nb-cross-dept: lower JD relevance.
- cm-psc: research kept to one line.
- pj-my-av, pj-wisconsin-autonomous, pj-cs537-os: ML / embedded / coursework; codingplans and ECE fellow fill the space.
- SwiftUI dropped from Skills to keep the Frameworks row to one line.

## Page-fill check

- Pages: 1
- Bottom margin: 0.36 in = 25.92 pt → content limit 792 − 25.92 = 766.08 pt
- Last content yMax: 756.78 pt
- Unused height: 9.3 pt (within 0–12)
- Visual check: rendered at 80 dpi; no empty strip, clipping, overlap, or cramped text.
- Iterations: first build spilled two lines to page 2; shortened the cache bullet and dropped SwiftUI from Skills, which left 22.7 pt; restored the CronJob fix detail to land at 9.3 pt.
