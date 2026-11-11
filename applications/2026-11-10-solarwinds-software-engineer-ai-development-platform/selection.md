# Selection — SolarWinds, Software Engineer (AI Development Platform) (GH 4750006005)

## NewsBreak title

**AI Engineer Intern.** JD: agent harnesses, orchestration, custom MCP / tool integrations, agent evaluation and telemetry. Heading: plain "NewsBreak". Header city: Mountain View, CA (Austin posting).

## JD → items

| JD ask | Items |
|---|---|
| Agent harnesses, tool integrations, orchestration | nb-agentic-search (`grounded`: bounded tool loop, 5 tools), pj-jobbing (skills, sub-agents, validators) |
| Testing and evaluation of agents, regression checks; how you tested agent behavior and handled uncertain outputs | nb-llm-pipeline (`believable`, 11-day shadow), nb-agentic-search (`entities` + eval harness on real catalog), server-resolved citations |
| Telemetry, usage, cost controls | nb-llm-failure (`honest`: Langfuse traces, sized token cap) |
| Least privilege, secrets, human approval | nb-third-party-proxy, pj-jobbing (never types passwords, submits only after explicit approval) |
| Coding, testing, CI | nb-fastapi-backend `believable` |
| LLM APIs, model gateways | nb-agentic-search (DeepSeek over DeepInfra in Skills) |

## Bullets

NewsBreak (6): nb-llm-pipeline `believable`; nb-agentic-search `grounded`; nb-agentic-search `entities` + eval-harness fact; nb-llm-failure `honest` (cap sized, no fix claimed); nb-fastapi-backend `believable`; nb-third-party-proxy + "DeepInfra LLM + embeddings".
Haddee (2): hd-lead-mvp `agile` + hd-mentor-process; hd-langchain-apis `llm`.
ZenAI (1): za-mock-interview + za-demos-contracts.
Research (1): cm-nl-safety (fill; LLM work).
Projects (2): pj-jobbing (harness + human-approval facts), pj-codingplans.
Skills: AI & Agents first (tool calling / agents, MCP, Claude Code, RAG, Langfuse); Certifications kept.
Coursework: CMU LLM Systems, Foundations of SE, Distributed Systems; UW LLMs in Practice, Software Engineering, Operating Systems.

## Skipped

- nb-ownership: SportsBreak named in the proxy bullet instead; app metrics less relevant to a platform team.
- nb-catalog-cache, nb-server-driven-ui, mobile and ads items: lower fit.
- nb-eks-standup, nb-cronjob-outage: dropped for space; Kubernetes in Skills.
- Prometheus/Grafana, DeepSeek / DeepInfra dropped from Skills to stop row wraps.

## Page-fill check

- 1 page. Bottom margin 0.36in (25.92 pt) → content limit 766.08 pt. Last content yMax ≈ 760.61 pt. Unused ≈ 5.47 pt.
- Rendered at 80 dpi: no empty strip, clipping, overlap, or cramped text.
## Critique pass

- Weakest line: research (LLM → formal specs). Kept as fill.
- Opening verbs: Built ×5 → alert "Developed", search "Designed", backend "Grew", ZenAI "Engineered"; now Designed ×2, no other repeats.
- Two jobbing entries merged into one bullet; codingplans shortened ("nerfed" removed).
- MCP is in Skills (inventory) but no bullet shows an MCP server he built; not claimed beyond Skills.
