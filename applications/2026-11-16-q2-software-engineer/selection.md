# Q2 — Software Engineer (Digital Banking) — REQ-12953 — selection

## NewsBreak title
Full-Stack Engineer Intern — JD: "develop, implement, and support fullstack solutions", "container-based front-end and back-end components". Heading plain "NewsBreak". Header city Mountain View, CA (Austin-only posting; skill rule: Austin is not a header option).

## Flags
- "Applicants must be authorized to work for any employer in the U.S. We are unable to sponsor or take over sponsorship of an employment Visa at this time." He would rely on OPT (later TN); OPT is not employer-specific, TN is. His form answer to sponsorship stays No by default.
- Vue.js is the JD's first stack item; not in inventory, not claimed. React / Next.js cover "or other modern Javascript framework".

## Used
- nb-ownership (believable + window): shipped SportsBreak, primary iOS engineer, sole backend author, ~6,000 installs, 1,119 peak DAU, onboarded the next engineer ("assist and mentor teammates")
- nb-fastapi-backend (believable) + nb-eks-standup: FastAPI/MongoDB from first commit to 89 REST endpoints, 7 CronJobs, Docker on AWS EKS, ~1,450 offline tests gating CI ("container-based ... back-end components", "Python")
- nb-catalog-cache (default): 25–30 client requests → 1 backend call; per-user cache 13.2 MB → shared 10.9 MB as pod neared memory limit ("live production systems")
- nb-server-driven-ui: 27 widget types, no App Store release for new surfaces, unknown kinds dropped (front end + back end together)
- nb-third-party-proxy: nine integrations (SportsDataIO, YouTube Data v3, DeepInfra LLM ...) behind the backend, zero third-party credentials ("integrate with internal and external services")
- nb-cronjob-outage: 5-day silent outage, paired deadlines ("support, maintain, and resolve problems ... in live production")
- hd-lead-mvp (Agile, 0→1, React/Next.js), hd-langchain-apis (schemas, REST APIs), hd-mentor-process (PR reviews, mentoring)
- za-mock-interview (sole + with-auth), za-auth-db + za-demos-contracts (user-testing iteration, client iteration, three 200–500-person companies)
- pj-jobbing, pj-codingplans, ld-ece-fellow: fill
- Skills: JavaScript first, then TypeScript, Python, SQL (JD: "Python and SQL a plus"); React/Next.js first in frameworks; Docker/Kubernetes for containers; Agile; certifications kept
- Coursework: CMU Distributed Systems (micro-services), Foundations of SE, Software Refactoring; UW Software Engineering, Algorithms, Mobile Computing Laboratory

## Skipped
- LLM product items (nb-llm-pipeline, nb-agentic-search, nb-morning-digest, nb-llm-failure): not the JD's focus; 6-bullet cap
- nb-eks-standup day-3 bullet, nb-observability, nb-jira-process: lower priority than the full-stack lines
- iOS-only items (nb-live-activities, nb-ads-max, nb-app-store), DramaBreak items
- research (cm-psc, cm-nl-safety), pj-my-av, pj-wisconsin-autonomous, pj-cs537-os: off-JD

## Page-fill check
- iterations: first build 42.3 pt unused with two widows → fixed both, split Haddee schemas/APIs into a LangChain bullet, added ECE fellow → 13.4 pt → itemsep 0.5 → 0.8 pt → 10.4 pt
- pages: 1; page height 792 pt; bottom margin 0.36 in = 25.92 pt; last content yMax 755.63 pt
- unused height: 792 − 25.92 − 755.63 = 10.45 pt
- visual check (70 dpi render): no empty strip, no clipping or overlap, no widows

## Critique pass
- Weakest line: ECE fellow (non-technical). Kept as fill below the two projects; no unused full-stack inventory item fits without exceeding the 6-bullet NewsBreak cap.
- Opening verbs: "Built" opens two bullets (limit two); others distinct.
- Numbers: cache line leads with "never hit because it was keyed per user" so the MB numbers read as a fix, not a small gain.
- Skills: no Vue.js (not in inventory).
