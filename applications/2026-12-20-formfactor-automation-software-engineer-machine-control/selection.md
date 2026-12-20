# Selection — FormFactor, Automation Software Engineer (Machine Control) (JR101342)

## NewsBreak title

**Software Engineering Intern** — default; the JD is machine-control software ("design, develop, test, and maintain robust machine control software"), not backend, full-stack, AI or iOS work. Plain "NewsBreak" heading (not a new-venture role). Header city Mountain View, CA (Livermore is in the Bay Area).

## Fit note

The JD's core languages are C# and C++; neither is in `inventory/skills.md`, so neither is claimed. C (OS coursework) and the hardware/vision items carry the "robotics, sensors, data acquisition, machine vision" side. Weak-to-moderate fit.

## Items used

- nb-fastapi-backend + nb-swiftui-app (installs): 89 endpoints, 7 CronJobs, ~1,450 offline tests, CI gate. "Testing activities ... software quality."
- nb-llm-pipeline: 11-day production shadow with daily formal reviews, filler 34% → 4%. Framed as validation before launch ("equipment testing, commissioning, and validation").
- nb-llm-failure: 65% failure rate, Langfuse, 2,048-token cap truncating 0% of observed successes. "Identify root causes." No claim that the rate dropped (no post-deploy confirmation).
- nb-cronjob-outage: 5-day silent outage, failed image pull, paired job and scheduler deadlines. "Minimize equipment downtime."
- nb-catalog-cache: 13.2 MB per user → one 10.9 MB copy; 25–30 requests → 1. "Improve ... performance."
- nb-eks-standup + nb-observability: EKS day 3, Docker, Helm, Jenkins, Prometheus, Grafana.
- hd-lead-mvp + hd-mentor-process (fused); hd-langchain-apis.
- za-mock-interview + za-demos-contracts (fused); za-auth-db.
- pj-wisconsin-autonomous (encoders): sensors, real-time data acquisition, NVIDIA Jetson — closest match to "robotics, motion control, sensors, and data acquisition".
- pj-my-av: PyTorch, video frames, streaming inference — closest to machine vision.
- cm-psc: control under uncertainty, vehicle simulations — closest to motion control.
- pj-cs537-os: C, pthreads, mutexes, condition variables, xv6 syscalls — system-level, Windows/OS knowledge proxy. No speedup or completed kernel threading claimed.
- Coursework: Foundations of Software Engineering, Distributed Systems, Machine Learning; Operating Systems, Computer Architecture, Data Structure & Programming III, Algorithms, Software Engineering.

## Skipped

- C#, C++, .NET, Windows, MES, industrial protocols: not in inventory.
- cm-nl-safety: LLM spec mapping, less relevant than cm-psc here.
- nb-agentic-search, nb-morning-digest: LLM product work, off-JD.
- iOS items (Live Activities, ads, server-driven UI), Stripe, coaching marketplace, Jira: off-JD.
- pj-jobbing, pj-codingplans, ld-ece-fellow: lower fit than the four hardware/systems projects.
- cu-traffic-data: off by default rule (2026-11-04).

## Verification

- tectonic → 1 page, Letter 792 pt. Bottom margin 0.36 in = 25.92 pt. Last content yMax 762.17 pt → 3.91 pt unused (passes).
- Rendered and viewed: no clipping, overlap, or empty strip.

## Critique pass

- First build ran 2 pages (Skills spilled). Cut and tightened lines, then refilled: overshot to 86.9 pt unused, so added back the cache bullet, the Haddee API bullet and the ZenAI auth bullet.
- my-av: moved "on CUDA and GCP Vertex AI" next to "Trained" so it does not read as inference hardware.
- "Algorithms" alone on the UW coursework line → added Software Engineering so the line is not a one-word tail.
- GitHub Actions dropped from Cloud & Infra so Grafana did not wrap alone.
- Weakest line: the Haddee LangChain API bullet (web/LLM work). Kept as page fill; nothing unused in inventory is closer to machine control.
- Opening verbs: Fixed ×2, Developed ×2; no verb more than twice. No one- or two-word bullet tails.
