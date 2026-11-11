# Selection — Cadence, Software Engineer II, Innovus R&D (R57068)

## NewsBreak title

**Software Engineering Intern** (default). The JD is C/C++ algorithm work in Innovus routing (structural routing (bus routing, constrained routing); "Debug routing issues and improve quality of results, runtime, and robustness"); none of backend / full-stack / iOS / AI fits. Heading: plain "NewsBreak". Header city: Mountain View, CA (San Jose posting).

## JD → items

| JD ask | Items |
|---|---|
| Algorithms for bus routing and constrained routing | nb-llm-pipeline (selection under constraints: LLM score gated on the topic's 7-day percentile, per-user caps 2/day and 1/topic; filler 34% → 4% in production shadow); nb-agentic-search entity resolution (deterministic span-based, 206-entity catalog, 0.4 ms, 20/20) |
| Debug routing issues, robustness | nb-llm-failure + nb-cronjob-outage; nb-eks-standup `day3` (DNS → TLS → admission-policy chain) + nb-live-activities (start push dropped with no alert while APNs returns 200) |
| Runtime / memory | nb-catalog-cache (per-user key 13.2 MB → shared 10.9 MB near a 512 MiB pod limit) |
| Large-scale software development | nb-ownership |
| Research / optimization | cm-psc, cm-nl-safety |
| C/C++ on Linux | pj-cs537-os; Linux in Skills. C++ not in inventory; not claimed |
| Algorithms / data structures foundation | UW Algorithms, Data Structure & Programming III, Computer Architecture |

## Bullets

NewsBreak (6): nb-ownership `believable`; nb-llm-pipeline (constrained selection, 34% → 4%); nb-agentic-search entities; nb-llm-failure + nb-cronjob-outage; nb-eks-standup `day3` + nb-live-activities; nb-catalog-cache per-user key fix.
Haddee (1), ZenAI (1), Research (2), Projects (2), Skills, Coursework: same as the power-routing resume (2026-11-10-cadence-software-engineer-ii-power-routing).

## How this differs from the power-routing resume (R57067)

R57067 leads with performance (fan-out and payload cut, cache) and keeps the backend line; this one leads with constrained selection and carries more debugging (CronJob outage, DNS/TLS chain, APNs) for "debug routing issues", and drops the payload and backend lines.

## Skipped

- nb-fastapi-backend, catalog fan-out / payload: used in R57067; debugging lines fit "debug routing issues" better here.
- nb-server-driven-ui, nb-morning-digest, nb-ads-max, nb-dramabreak-*, nb-third-party-proxy, nb-jira-process, nb-app-store, nb-cross-dept, nb-coaching-marketplace: product / mobile; lower fit.
- pj-jobbing: lower fit than OS / ML projects.

## Constraints

- C++, VLSI CAD, physical design, Tcl / Perl: not in inventory; not claimed. Weak fit, flagged.
- MS required: he is an M.S. candidate (May 2027).
- nb-llm-failure: states the diagnosis, not a confirmed fix.

## Page-fill check

- 1 page. Bottom margin 0.36in (25.92 pt) → content limit 766.08 pt. Last content yMax 758.2 pt. Unused 7.9 pt.
- Rendered at 70 dpi: no empty strip, clipping, or overlap.

## Critique pass

- Weakest line: my-av. Kept as fill, as in R57067.
- Pipeline bullet trimmed from 3 lines to 2 (dropped "rolling", "runs") and its tense fixed ("cutting").
- Failure-rate bullet opens with "Traced" so "Debugged"/"Diagnosed" are not stacked; no verb opens more than two bullets.
- The 11,745 user-days cap figure left out as precision trivia.
