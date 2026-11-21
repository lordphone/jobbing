# Freeform — Software Engineer (Greenhouse 7691540003) — selection

JD focus: software for autonomous metal 3D-printing factories: controls integration, high-rate data acquisition / storage / retrieval, GPU / FPGA computing, geometry pipelines; C/C++ or Rust; high-performance systems (hardware control, embedded, telemetry); Linux; physical-world hardware; fast, ambiguous environments; top academics / leadership. Hawthorne (LA), on-site 5 days.

## NewsBreak title
Software Engineering Intern: general "Software Engineer" JD. Heading plain "NewsBreak". Header city Mountain View, CA (LA-only posting, so the default applies).

## Used
- nb-catalog-cache (payload + fan-out facts): first page 2.8 MB (~4.7 s) → ~0.27 MB, 25–30 client requests → 1 backend call under a 3-second per-source budget (data retrieval performance)
- nb-catalog-cache (copy + key facts): 9.0 ms → 0.89 ms by shallow copies, per-user 13.2 MB → shared 10.9 MB near the 512 MiB pod limit
- nb-fastapi-backend: 89 endpoints over 26 collections, ~1,450 offline tests (storage and retrieval)
- nb-eks-standup + nb-observability: day-3 EKS, two-stage amd64 image after the C extension SIGILL on arm64, Prometheus / Grafana (telemetry)
- nb-cronjob-outage: reliability of scheduled jobs
- nb-llm-failure: Redis Streams stall in an asyncio batch, unbounded reasoning loop
- hd-lead-mvp + hd-langchain-apis; za-mock-interview
- cm-psc (with LuGre / ice facts) and cm-nl-safety (Bayesian real-time friction adaptation): control and estimation, closest to "integrate control algorithms"
- pj-wisconsin-autonomous (encoders): hardware sensing streamed to an NVIDIA Jetson in real time
- pj-my-av: real-time steering / speed prediction, CUDA, streaming inference (GPU computing)
- pj-cs537-os: C with pthreads (systems-level language)
- Skills: C first; Systems & Hardware row (Linux, Jetson, CUDA, Docker, Kubernetes, AWS); Data & ML row; Monitoring & CI row; both AWS certifications kept
- Coursework: CMU Distributed Systems, Machine Learning, Foundations of SE; UW Computer Architecture, Operating Systems, Algorithms

## Skipped
- LLM / iOS / ads items: off-JD
- pj-jobbing, pj-codingplans: space; less relevant to factory software
- "Bayesian estimation" in Skills: dropped (it caused a row widow and is already in the research bullet)
- nb-fastapi-backend regression-fake clause: cut to fit

## Fit gaps (not claimed)
C++ / Rust proficiency (C is coursework only), FPGAs, microcontrollers, RTOS, embedded firmware, industrial automation, geometry processing. None added. Basic qual "proficiency in C/C++ or Rust" is a stretch.

## Page-fill check
- Compiled with tectonic: 1 page; bottom margin 0.36in (25.92 pt), so the content limit is 766.08 pt
- Last content yMax 759.11 pt, unused 6.97 pt (pass: 0 to 12 pt)
- First compile: 1 page, unused 6.97 pt (pass). No changes.
- Visual check (pdftoppm at 110 dpi): no empty strip, clipping, overlap, cramped text, or widow lines.

## Critique pass
- Weakest line: ZenAI web-app bullet. Kept as one line; no stronger systems item fits.
- Opening verbs: Cut ×2, Built ×2; others once.
- "a feed's first-page payload": the inventory does not name the surface precisely for this number, so the bullet does not name it.
- Widows fixed: backend ("regression guard."), ZenAI ("Supabase."), my-av ("Vertex AI.", "inference.").
