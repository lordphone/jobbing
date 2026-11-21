# Fortinet — Early Careers: Software Developer Engineer (24983) — selection

JD focus: FortiSwitch software (hardware switches and FSW-VM), C/C++ on Linux, bug fixing in shipped products, networking (TCP/IP, L2/L3, VLANs, routing, sockets), Python / shell scripting, Git, CI/CD, AI-assisted development tools. Sunnyvale. "Must be authorized to work in the U.S. without sponsorship."

## NewsBreak title
Software Engineering Intern: the JD is a general "Software Developer Engineer" role and no specialised title fits. Heading is plain "NewsBreak". Header city is Mountain View, CA (Sunnyvale).

## Used
- nb-eks-standup (day3 + image facts) + nb-observability: DNS / TLS / admission-policy chain, two-stage amd64 image after the pymongo C extension SIGILL on arm64, Prometheus / Grafana (networking, Linux, debugging)
- nb-live-activities: iOS drops a start push with no alert payload while APNs returns 200 (protocol-level debugging of a shipped product)
- nb-cronjob-outage: 5-day silent CronJob outage, paired deadlines
- nb-catalog-cache: per-user key (13.2 MB each) → shared 10.9 MB, pod near 512 MiB; reviewed the AI-written cache code and wrote its tests (AI-assisted development)
- nb-llm-failure (infra): Redis Streams stall, unbounded reasoning loop, Helm env shadowing the default
- nb-fastapi-backend + nb-third-party-proxy: 89 endpoints, nine integrations moved server-side, ~1,450 offline tests gating merges
- hd-lead-mvp + hd-langchain-apis (schemas / REST APIs) + hd-mentor-process (PR reviews, Git workflows, testing protocols), fused into one bullet
- za-mock-interview + za-auth-db
- pj-cs537-os (one bullet, merged in the finish pass): pthread quicksort in C; xv6 syscall entry points and sys_clone wrapper (team project, no sole-ownership or speedup claim)
- pj-wisconsin-autonomous (encoders): hardware integration
- pj-jobbing: Claude Code agent skills + Python (AI-assisted development tools)
- Skills: C first; Bash for shell scripting; Linux, NGINX, Docker, Kubernetes; Git, pytest, CI/CD, Claude Code; both AWS certifications kept
- Coursework: UW Operating Systems, Computer Architecture, Algorithms; CMU Distributed Systems, Foundations of SE, Software Refactoring

## Skipped
- Research (cm-psc, cm-nl-safety): off-JD; the C / systems projects fit better
- pj-my-av, pj-codingplans: off-JD for a switch-software role
- nb-llm-pipeline, nb-agentic-search, iOS feature items, nb-ads-max, nb-dramabreak-*, nb-jira-process: off-JD or space
- mitmproxy and Unit Testing in Skills: dropped (row widow, redundant with pytest); separate AI Tools row merged into the Testing & Tools row to fit

## Fit gaps (not claimed)
C++, Ethernet switching / VLANs / routing protocols (STP, LACP, OSPF, BGP), socket programming, KVM / VMware, kernel drivers. None added.

## Page-fill check
- Compiled with tectonic: 1 page; bottom margin 0.36in (25.92 pt), so the content limit is 766.08 pt
- Last content yMax 765.82 pt, unused 0.26 pt (pass: 0 to 12 pt)
- First compile (coordinator, 2026-11-20): 1 page, unused -0.24 pt (ran 0.24 pt into the bottom margin). Fix: merged the OS-coursework and xv6 project bullets into one bullet (same facts, one fewer item gap). Recompiled: 1 page, unused 0.26 pt.
- Visual check (pdftoppm at 110 dpi): no empty strip, clipping, overlap, cramped text, or widow lines.

## Critique pass
- Weakest line: ZenAI web-app bullet. Kept: nothing closer to a C / networking JD remains in inventory.
- Opening verbs: Built ×2 (backend, jobbing); others once.
- First EKS draft had a two-word widow ("public-domain fix."); rewrote it to trace the chain in one clause and added the image and monitoring facts.
- Haddee had a widow second bullet; fused the PR-review / mentoring facts into the first bullet.
- Numbers: 13.2 MB "each" vs one shared 10.9 MB copy keeps the per-user comparison explicit.
