# Selection — Intuitive Surgical, Software Engineer – Emulation and Automated Test (SmartRecruiters 744000159724349)

## NewsBreak title

**Software Engineering Intern.** The posting title is "Software Engineer" (not "SWE"), so the full form. The work is automated test, the da Vinci emulator, test rigs and CI, and debugging integrated systems. Heading: plain "NewsBreak". Header city: Mountain View, CA (Sunnyvale, fully onsite).

## JD → items

| JD ask | Items |
|---|---|
| Build and support an automated test framework, informal CI | nb-fastapi-backend (~1,450 offline tests), nb-eks-standup (CI gate added after red tests on main) |
| Emulate components faithfully | nb-fastapi-backend `regression` (hand-written MongoDB fake that reproduces the production cluster's failure) — closest real analog |
| Debug integration of multiple software systems | nb-ads-max (linker dead-stripping, -ObjC proof), nb-live-activities (APNs 200 vs dropped push), nb-eks-standup `day3` (DNS / TLS / admission policy), nb-llm-failure, nb-cronjob-outage |
| Physics models, sensors, embedded computers | cm-psc (3-DOF vehicle simulations, LuGre tire models, ice), cm-nl-safety (Bayesian road-friction estimators), pj-wisconsin-autonomous `encoders` (wheel-speed encoders, V/F converters, Jetson) |
| CS fundamentals, systems | pj-cs537-os (C, pthreads, xv6 syscalls); UW Operating Systems, Computer Architecture, Algorithms |
| Python and C++ | Python throughout; C++ is not in inventory (C only; pj-cs537-os notes say C, not C++), not claimed |
| Learn large evolving systems | nb-llm-failure (another team's 1,661-commit repo) |

## Bullets

NewsBreak (6): nb-ownership `believable`; nb-fastapi-backend + `regression` fake; nb-eks-standup (CI gate + `day3`); nb-ads-max (root cause + proof, no fill numbers); nb-live-activities (push-to-start fix); nb-llm-failure + nb-cronjob-outage.
Haddee (1): hd-lead-mvp `agile` + hd-mentor-process (PR reviews, Git workflows, testing protocols).
ZenAI (1): za-mock-interview `sole` + za-auth-db.
Research (1): cm-psc + cm-nl-safety Bayesian estimators (fused; LLM spec mapping left out).
Projects (3): pj-cs537-os, pj-wisconsin-autonomous `encoders`, pj-my-av.
Skills: Languages (Python, C first); Testing & CI second; Systems (Linux, Docker, EKS, Jetson); Certifications kept.
Coursework: CMU Distributed Systems, Foundations of SE, Software Refactoring. UW Operating Systems, Computer Architecture, Algorithms.

## Skipped

- nb-llm-pipeline, nb-agentic-search, nb-morning-digest, nb-catalog-cache, nb-server-driven-ui: product / LLM work; six-bullet cap.
- hd-langchain-apis, za-demos-contracts: web / LLM product, lower fit.
- pj-jobbing, pj-codingplans, ld-ece-fellow: lower fit than the embedded and OS projects.
- "Unit Testing" removed from Skills (redundant with pytest).

## Constraints

- JD requires Python and C++; C++ is not in inventory. Weak-fit flag.
- "Bachelor's + 2 years or Master's with no experience": his M.S. (May 2027) meets the Master's path.
- Export-control notice (EAR); Canadian citizen, so not an embargoed-country national. No citizenship or clearance requirement stated.
- Live Activity: the fix is "raising on the sender" (inventory wording), stated as such.

## Page-fill check

- 1 page. Bottom margin 0.36in (25.92 pt) → content limit 766.08 pt. Last content yMax 758.23 pt. Unused 7.85 pt.
- First build: 7.85 pt unused but a two-word widow ("production cluster."). Fixed it, fused the Bayesian estimator fact into the research bullet to refill, then trimmed "grew its suite from 25 to" when the backend bullet wrapped to three lines.
- Rendered at 80 dpi: no empty strip, clipping, or overlap.

## Critique pass

- "Built" opened three bullets (backend, ZenAI, OS project): ZenAI → "Engineered".
- Weakest line: my-av (ML). Kept as fill; it carries streaming inference and GPU training, and no unused item is closer to emulation.
- Numbers: +7.5 MB binary delta and 0 → 2 adapter symbols are the proof of a fix, stated with what they compare.
