# Integrated Biosciences — Software Engineer, Robotics — selection

## NewsBreak title
Software Engineering Intern — JD: "This is a software engineering role with a robotics mandate. Most of the work is building systems". Heading plain "NewsBreak". Header city Mountain View, CA (Redwood City, Bay Area, onsite).

## Fit / flags
- Weak fit on the robotics core: the JD wants shipped robot software (manipulation, motion planning, control, learned policies; ROS/ROS2), hardware mounting/wiring/calibration, teleoperation, simulation (MuJoCo / Isaac). Inventory has none of ROS, manipulation, teleop, MuJoCo, imitation learning; not claimed. Closest real items: control/safety research in vehicle simulation, a video → steering/speed model, a rover sensor-integration project.
- Strong on the rest: full-stack systems, data pipelines, services/APIs, cloud (Docker, AWS), evaluation in production, AI agents and Claude Code.
- "Visa sponsorship available where applicable." Target start January–February 2027, before his May 2027 graduation; worth noting.

## Used
- nb-ownership (believable): SportsBreak, primary iOS + sole backend, ~6,000 installs, 1,119 peak DAU ("systems other people can run")
- nb-llm-pipeline (believable + shadow): embeddings, LLM scoring, LLM duplicate check, Kubernetes CronJob, 11 days production shadow, 4,100+ decision rows, filler 34% → 4% ("data pipelines", "evaluation", "establish success metrics")
- nb-agentic-search (default): fixed RAG on turn 1, capped tool-calling agent (≤3 hops, 5 tools), 20/20 logged queries ("AI agent harness")
- nb-fastapi-backend: first commit → 89 REST endpoints, Docker on AWS EKS, ~1,450 offline tests in CI ("testing, deployment")
- nb-eks-standup (day3): production EKS day 3 (Helm, Jenkins), DNS → TLS → admission-policy chain, public-domain fix ("provision, deploy, and manage cloud resources")
- hd-lead-mvp + hd-langchain-apis: full-stack React/Next.js/FastAPI/Supabase app, schemas + REST APIs
- za-mock-interview (sole + with-auth): 0→1 full-stack app with PostgreSQL ("from database ... through to the interfaces")
- cm-psc (default + ice) and cm-nl-safety (default): control/safety research, 3-DOF vehicle simulation, Bayesian estimators, LLM → formal specs (closest to "control stack", "simulation")
- pj-my-av: CNN-GRU from 1 s video, data pipeline over 33 h Comma2k19, CUDA + Vertex AI, streaming inference ("multimodal data, video pipelines")
- pj-wisconsin-autonomous (encoders): hardware integration on a rover, Jetson ("comfort with hardware")
- pj-jobbing: Claude Code agent skills + Python scripts, sub-agents, validator reruns ("AI coding tools such as Claude Code", "skills, automations, harnesses")
- Skills: Python first; ML & Hardware row (PyTorch, CUDA, Jetson, Bayesian estimation); AI & Agents row with Claude Code first, MCP; Stack row with React, PostgreSQL, Docker, AWS (JD's named stack); certifications kept
- Coursework: CMU Machine Learning, LLM Systems, Distributed Systems; UW Computer Architecture, Operating Systems, Algorithms

## Skipped
- nb-llm-failure: dropped to fit the page (weakest NewsBreak line for robotics)
- nb-catalog-cache, nb-cronjob-outage, nb-observability, nb-third-party-proxy: lower priority under the page limit
- iOS-only items, DramaBreak items, nb-jira-process, nb-cross-dept
- za-demos-contracts, hd-mentor-process, pj-codingplans, pj-cs537-os, ld-ece-fellow

## Page-fill check
- iterations: first build 2 pages (3 lines over) → fixed two widows, dropped nb-llm-failure, shortened my-av to two lines → 5.9 pt
- pages: 1; page height 792 pt; bottom margin 0.36 in = 25.92 pt; last content yMax 760.20 pt
- unused height: 792 − 25.92 − 760.20 = 5.88 pt
- visual check (70 dpi render): no empty strip, no clipping or overlap, no widows

## Critique pass
- Weakest line: ZenAI web-app bullet. Kept: one line of full-stack evidence from a separate employer; the robotics core has no stronger inventory item.
- Opening verbs: "Built" ×2 (alert pipeline, search API); my-av and jobbing reworded to "Developed" / "Automated" so no verb exceeds two.
- No ROS, MuJoCo, teleoperation, imitation learning or manipulation claimed (not in inventory).
- Langfuse and OpenCV remain in Skills without a bullet behind them; left as inventory skills relevant to AI tooling / vision.
