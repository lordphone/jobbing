# Selection — Relling Systems, Robotics Software Engineer - New Grad (a31f91ae)

## NewsBreak title

**Software Engineering Intern** (default). No robotics title in the list; the JD is general software across perception / planning / control, tests, diagnostics and debugging. Heading: plain "NewsBreak". Header city: Mountain View, CA (SF in person).

## JD → items

| JD ask | Items |
|---|---|
| Software connecting perception, planning, control | cm-psc (control, vehicle sim), cm-nl-safety (Bayesian estimators, real-time friction adaptation), pj-my-av (perception → steering / speed prediction) |
| Tests, diagnostic tools, logs that make intermittent failures reproducible | nb-fastapi-backend (`regression`: Motor fake reproduces the production failure), nb-observability |
| Comfort debugging across software and hardware interfaces | nb-live-activities (APNs 200 vs iOS drop), nb-ads-max (linker dead-strip, binary delta), nb-cronjob-outage, nb-eks-standup `day3`, nb-llm-failure, pj-wisconsin-autonomous (encoders → Jetson) |
| Python or C++ fundamentals | Python throughout; C via pj-cs537-os. C++ not in inventory; not claimed |
| ROS / computer vision / robot motion | my-av (video → steering / speed), Wisconsin Autonomous rover; ROS not in inventory, not claimed |
| Tell what failed and how you tested the fix | the debugging bullets each state cause and fix |

## Bullets

NewsBreak (6): nb-fastapi-backend `regression` + nb-ownership (sole backend author); nb-live-activities (push-to-start root cause, SportsBreak link); nb-cronjob-outage; nb-ads-max `default` (NSClassFromString reworded to "loaded by name at runtime"); nb-llm-failure (Redis Streams stall + Langfuse); nb-eks-standup `day3` + nb-observability.
Haddee (1): hd-lead-mvp `agile` + hd-mentor-process.
ZenAI (1): za-mock-interview `sole` + za-demos-contracts `contracts`.
Research (2): cm-psc (+ LuGre, ice); cm-nl-safety (Bayesian estimators first).
Projects (3): pj-my-av (`short` + streaming inference); pj-wisconsin-autonomous `encoders`; pj-cs537-os.
Skills: Robotics & ML row (PyTorch, CUDA, OpenCV, Jetson, Bayesian estimation, Linux); Testing & Infra row. Certifications kept.
Coursework: CMU Machine Learning, Distributed Systems, Foundations of SE. UW Operating Systems, Computer Architecture, Algorithms, Mobile Computing Laboratory.

## Skipped

- nb-llm-pipeline, nb-agentic-search, nb-morning-digest: LLM product work; the JD wants debugging and systems.
- nb-catalog-cache, nb-server-driven-ui, nb-swiftui-app, nb-third-party-proxy, nb-dramabreak-*: product features, lower fit.
- hd-langchain-apis, za-auth-db: web features; Haddee / ZenAI cut to one line each to make room for research and hardware projects.
- pj-jobbing, pj-codingplans, ld-ece-fellow: low fit. cu-traffic-data: resume rule.

## Constraints

- No C++ or ROS in inventory; flagged as weak fit on those asks.
- nb-llm-failure states the diagnosis, not a confirmed fix.

## Page-fill check

- 1 page. Bottom margin 0.36in (25.92 pt) → content limit 766.08 pt. Last content yMax 758.9 pt. Unused 7.2 pt.
- Rendered at 80 dpi: no empty strip, clipping, or overlap.

## Critique pass

- Weakest line: ZenAI (web app). Kept at one line; the role history needs it and no stronger robotics item is unused.
- Opening verbs: Developed ×2 (PSC, my-av); others once.
- Stage list: the DNS → TLS → admission-policy chain written as prose ("a DNS, TLS, and admission-policy chain").
- Jargon: `NSClassFromString` replaced with "loaded by name at runtime"; "ImagePullBackOff / Forbid concurrency" replaced with "one stuck image pull kept a job active so the scheduler skipped every later run".
- Widows fixed: "HTTP 200." (bullet 1); my-av cut to two lines.
