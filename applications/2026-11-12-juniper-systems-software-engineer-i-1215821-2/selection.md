# Juniper Networks (HPE Jobsathpe board) — Systems/Software Engineer I — 1215821-2 — selection

Same req as the acjobsite posting 1215821 (applications/2026-11-12-hpe-systems-software-engineer-i-1215821). The two job descriptions are word-for-word identical (diffed from the Workday API), so both folders carry the same resume; this looks like one req posted twice. The description itself names Hewlett Packard Enterprise; the routing-protocol list (OSPF, BGP, IS-IS, MPLS, VPLS) points to the Juniper networking group.

## NewsBreak title
Software Engineering Intern — general "Systems/Software Engineer" JD; none of the specialised titles fit. Heading plain "NewsBreak". Header city Mountain View, CA (Sunnyvale onsite).

## Used
- nb-eks-standup (day3 + image facts): DNS / TLS / admission-policy chain, two-stage amd64 image after the pymongo C extension SIGILL on arm64 ("networking concepts", "Linux", "debug")
- nb-cronjob-outage: 5-day silent CronJob outage, paired deadlines ("identifies, logs, and debugs assigned issues")
- nb-llm-failure (infra): Redis Streams stall killing an asyncio batch, unbounded reasoning loop, Helm env shadowing the default
- nb-live-activities: iOS drops a start push with no alert payload while APNs returns 200; sender now raises (protocol-level debugging)
- nb-fastapi-backend: 89 endpoints, ~1,450 offline tests, Motor fake reproducing a production-only failure ("test methodologies white box")
- nb-catalog-cache + nb-observability: per-user cache key found as pod memory neared 512 MiB; Prometheus and Grafana on the EKS nodes
- hd-lead-mvp, hd-langchain-apis (schemas / REST APIs), hd-mentor-process
- za-mock-interview + za-auth-db
- pj-cs537-os (two lines: pthread quicksort, xv6 syscall entry points + clone wrapper): operating systems, C
- pj-wisconsin-autonomous: hardware integration ("determines hardware compatibility")
- pj-my-av: fill
- Coursework: Operating Systems, Algorithms, Data Structure & Programming III (JD: "algorithms and data structures", "operating systems"); Distributed Systems at CMU
- Skills: Python, Go first (JD names Python, GoLang); Linux first in the systems row

## Skipped
- nb-agentic-search, nb-llm-pipeline, nb-morning-digest: LLM product work, not this JD
- iOS feature items, nb-dramabreak-*, nb-third-party-proxy: less relevant than the systems debugging lines
- cm-psc, cm-nl-safety, pj-jobbing, pj-codingplans, ld-ece-fellow
- Computer Architecture (coursework): dropped so the coursework line does not wrap

## Fit gaps (not claimed)
L2/L3 protocols, Ethernet switching, routing protocols (OSPF, BGP, IS-IS, MPLS, RSVP, L2VPN / L3VPN, VPLS), FreeBSD, Go work (Go is a listed skill only). Not added.

## Page-fill check
- 1 page; bottom margin 0.36in (25.92 pt) → content limit 766.08 pt
- iterations: first build 2.0 pt unused but with four widows → fixed → 25 pt → Prometheus / Grafana and ZenAI iteration added → 0.3 pt, coursework line wrapped → dropped Computer Architecture → 13.7 pt → itemsep 0.7 → 1.0 pt
- final: last content yMax 755.06 pt → unused 11.0 pt
- visual: no empty strip, no clipping, overlap, or cramped text

## Critique pass
- Weakest line: my-av (ML project for a systems / networking JD); kept as fill, nothing stronger left in inventory for this JD
- Widows fixed: "the code default.", "query failure.", "the EKS nodes.", "Jetson" in skills, "III" in coursework
- Skills row label "Data" held FastAPI / REST APIs → renamed "Data & Backend"
- Opening verbs: none more than twice
