# Fortinet — Early Careers: Embedded Software Engineer (24969) — selection

JD focus: WiFi team, Enterprise Wireless. Proficient C, Linux kernel / driver development for WiFi chipsets, WiFi security protocols, basic networking protocols and system design. 802.11 / 802.1x a plus. B.S. CS/CE/EE required, master's preferred. "Must be authorized to work in the U.S. without sponsorship."

## NewsBreak title
Software Engineering Intern — the JD is an "Embedded Software Engineer" role; no specialised title (backend, full-stack, iOS, AI) fits. Heading plain "NewsBreak". Header city Mountain View, CA (Sunnyvale onsite).

## Used
- nb-eks-standup (day3 + image facts): DNS / TLS / admission-policy chain, two-stage amd64 image after pymongo's C extension SIGILLed on arm64 ("networking protocols", Linux, architecture-level debugging)
- nb-live-activities: iOS drops a start push with no alert payload while APNs returns 200; sender now raises (protocol-level debugging)
- nb-third-party-proxy: nine integrations moved server-side, zero third-party credentials in the binary (the only security-flavoured item; JD says "Secured" products and security protocols)
- nb-cronjob-outage: 5-day silent CronJob outage, paired deadlines
- nb-llm-failure (infra): Redis Streams stall killing an asyncio batch, unbounded reasoning loop, Helm env shadowing the code default
- nb-fastapi-backend: 89 endpoints, ~1,450 offline tests, Motor fake reproducing a production-only failure
- hd-lead-mvp + hd-langchain-apis (schemas / REST APIs); hd-mentor-process
- za-mock-interview + za-auth-db (incl. iteration from user testing, used as page fill)
- cm-psc: stochastic-systems research, fill and master's-level signal
- pj-cs537-os (two lines: pthread quicksort in C; xv6 syscall entry points + clone wrapper): strongest C / kernel evidence. No speedup, full kernel threading, or sole-ownership claim
- pj-wisconsin-autonomous (encoders): hardware integration with an NVIDIA Jetson, closest thing to embedded
- Coursework: UW Operating Systems, Computer Architecture, Algorithms; CMU Distributed Systems, Foundations of SE, Software Refactoring
- Skills: C first; Linux and NVIDIA Jetson first in row 2; both AWS certifications kept

## Skipped
- nb-catalog-cache, nb-observability: cut for the third-party/security line; six NewsBreak bullets max
- nb-llm-pipeline, nb-agentic-search, nb-morning-digest, nb-retired-detector: LLM product work, off-JD
- iOS feature items, nb-ads-max, nb-dramabreak-*, nb-coaching-marketplace, nb-jira-process, nb-cross-dept: off-JD
- pj-my-av: dropped to fit after research was added (ML project, weakest for an embedded C role)
- cm-nl-safety, pj-jobbing, pj-codingplans, ld-ece-fellow: off-JD or space

## Fit gaps (not claimed)
Linux kernel / device-driver development beyond the xv6 coursework, WiFi chipsets, 802.11 / 802.1x, WiFi security protocol implementation, C++. Not added.

## Page-fill check
- 1 page; bottom margin 0.36in (25.92 pt) → content limit 766.08 pt
- iterations: first build 50.1 pt unused → added research → spilled to 2 pages → dropped my-av → fixed two widows (third-party bullet, research) → 23.3 pt → added the ZenAI user-testing clause → 9.9 pt
- final: last content yMax 756.17 pt → unused 9.9 pt
- visual: no empty strip, no clipping, overlap, or cramped text

## Critique pass
- Weakest line: ZenAI web-app bullet (web stack, not embedded). Kept: nothing stronger left in inventory for a C / kernel JD; the remaining candidates (my-av, LLM items) are further off
- Widows fixed: "credentials." on the third-party bullet (named the integrations to fill the line), "including on ice." on research (shortened)
- Opening verbs: "Led" twice (Haddee); no verb more than twice
- POSIX threads was drafted into Skills, then removed: not in inventory/skills.md
- No stage lists; numbers carry context (5-day outage, 65% failure rate, 89 endpoints / ~1,450 tests)
