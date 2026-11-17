# Esri — Software Development Engineer in Test I (SDET), ArcGIS Enterprise (5269847007) — selection

JD focus: automated quality engineering for ArcGIS Enterprise (distributed, multi-node). Write test frameworks and CI pipelines, integration / regression tests through the API, daily scheduled runs with results dashboards, peer review of test code, coverage and CI analysis, framework-level troubleshooting, quality advocacy. Requirements: 1+ yr Java / JavaScript / TypeScript / HTML / CSS, CI/CD (Git, GitHub Actions, Jenkins), test design, Vitest / Playwright / Puppeteer, refactoring sensibilities. Master's and large-project experience preferred; GIS a plus. Board token: Greenhouse `esri`.

## NewsBreak title
Software Engineering Intern — no specialised title fits an SDET JD. Heading plain "NewsBreak". Header city Mountain View, CA (Redlands is not a header option; default).

## Used
- nb-fastapi-backend: 89 endpoints, suite 25 → ~1,450 fully offline tests, 1:1 test-to-production lines (as "as many lines of tests as production code")
- nb-eks-standup (gate fact) + nb-fastapi-backend (Motor fake): ruff / pyright / pytest gate in GitHub Actions added after two tests sat red on main while Jenkins only built the image; fake reproduces the production-only `$meta` failure that killed a search leg behind HTTP 200, raise is the regression guard
- nb-agentic-search (entities + eval harness facts): harness against the real committed catalog, 0 → 20/20 P@1 on logged queries that returned nothing, 28/28 recall
- nb-llm-pipeline (shadow): 11 days of formal reviews in production shadow, 4,100+ decision rows, filler 34% → 4%
- nb-jira-process (audit): reopened two closed security tickets with line-level evidence; "a status field is not evidence of a code change" (quality advocacy)
- nb-cronjob-outage: troubleshooting a scheduled job that silently stopped running (JD: "deploy and schedule integration tests to run daily")
- hd-lead-mvp + hd-langchain-apis; hd-mentor-process (PR reviews, testing protocols → "peer reviews of test code")
- za-mock-interview + za-auth-db (React / Next.js for the JS/TS requirement)
- cm-psc: fill
- pj-jobbing: validator that checks every agent's output and reruns failures (test-automation flavour)
- pj-codingplans: task-specific tests (KV caching, long context, needle-in-a-haystack); "nerfed" rewritten as "cut caching"
- Skills: TypeScript, JavaScript, Java first (JD order); Testing & CI/CD row second; both AWS certifications kept
- Coursework: CMU Foundations of SE, Software Refactoring (JD: refactoring), Distributed Systems (multi-node); UW Software Engineering, Algorithms, Data Structure & Programming III

## Skipped
- nb-eks-standup networking chain, nb-llm-failure, nb-catalog-cache, nb-observability: debugging/infra, less test-specific than the chosen six
- nb-swiftui-app "no iOS test target" fact: reads as a gap on an SDET resume
- nb-dramabreak-ads (mitmproxy verification): kept mitmproxy in Skills only; six-bullet cap
- pj-my-av: dropped to fit after codingplans and research were added
- cm-nl-safety, pj-cs537-os, pj-wisconsin-autonomous, ld-ece-fellow: off-JD

## Fit gaps (not claimed)
Vitest, Playwright, Puppeteer, DOM manipulation, Java professional work, GIS / ArcGIS. Not added. Skills lists Java / HTML / CSS (in inventory) but no bullet backs Java.

## Page-fill check
- 1 page; bottom margin 0.36in (25.92 pt) → content limit 766.08 pt
- iterations: 78.5 pt unused → added research, codingplans, audit doc clause → 2 pages → dropped my-av → 10.5 pt; verb fix pushed jobbing to 3 lines (2 pages) → reverted that one verb → 10.5 pt
- final: last content yMax 755.61 pt → unused 10.5 pt
- visual: no empty strip, no clipping, overlap, or cramped text

## Critique pass
- Weakest line: research (control theory, not testing); kept as fill, nothing test-related left unused that fits
- Opening verbs: eval-harness bullet changed "Built" → "Created" so "Built" opens only two bullets (backend, jobbing); "Led" twice (Haddee)
- Widow fixed: "line-level evidence." (added the team-doc clause)
- Tone: codingplans "nerfed" → "cut caching"
- Skills: no redundant testing entries (dropped "Unit Testing" / "TDD" next to pytest)
