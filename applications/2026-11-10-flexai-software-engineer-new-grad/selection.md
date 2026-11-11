# Selection — FlexAI, Software Engineer, New Grad (93ada67c)

## NewsBreak title

**Backend Engineer Intern.** The work is "design and build highly reliable, resilient infrastructure products", "design and build APIs to drive ... platform features", "debug issues and improve system performance". That is backend / services / infra; he was sole backend author. Heading: "NewsBreak (Venture Team)", because the JD lists "0-to-1 creation" and the application form knocks out on start-up experience. Header city: Mountain View, CA (San Jose, Bay Area).

## JD → items

| JD ask | Items |
|---|---|
| At least one internship, ideally high-growth startup or infra | nb-ownership (`believable`), za-mock-interview (VC-backed startup), hd-lead-mvp |
| Reliable, resilient infrastructure; reliability, scalability, security | nb-eks-standup (`day3`), nb-cronjob-outage, nb-observability, nb-third-party-proxy |
| Design and build APIs | nb-fastapi-backend (`believable`), hd-langchain-apis |
| Debug issues and improve system performance | nb-catalog-cache (`default`), nb-llm-failure (Redis Streams / asyncio stall, Langfuse) |
| 0-to-1, idea to deployment, ownership | nb-ownership, hd-lead-mvp, za-mock-interview `sole` |
| Python, Go, Java, JavaScript | Languages row (Go and Java from inventory skills) |
| AI coding tools (Claude, Codex) | pj-jobbing (Claude Code skills, Sonnet sub-agents); Tools row |
| AI compute infrastructure, any GPU, any cloud | pj-my-av (local CUDA + GCP Vertex AI), pj-codingplans (KV caching, quantization) |
| Data structures, algorithms | pj-cs537-os; UW Operating Systems, Algorithms, Computer Architecture |
| Shipped side projects | pj-jobbing, pj-my-av, pj-codingplans |

## Bullets

NewsBreak (6): nb-ownership `believable`; nb-fastapi-backend `believable`; nb-eks-standup `day3` + Helm / Jenkins; nb-catalog-cache `default`; nb-llm-failure (65%, Redis Streams stall killed an asyncio batch, Langfuse unbounded loop at 16,384) + nb-cronjob-outage; nb-third-party-proxy + nb-observability.
Haddee (2): hd-lead-mvp + hd-mentor-process; hd-langchain-apis `llm`.
ZenAI (2): za-mock-interview `sole` + za-auth-db; za-demos-contracts `contracts` + client iteration.
Projects (4): pj-jobbing, pj-my-av, pj-codingplans, pj-cs537-os.
Skills: Languages (Python, Go, Java, JavaScript first, per the JD and the form's language question); Backend & Infra; Data & AI; Tools with Claude Code / AI coding tools; Certifications kept.
Coursework: CMU Distributed Systems, Large Language Model Systems, Foundations of SE. UW Operating Systems, Algorithms, Computer Architecture.

## Skipped

- nb-llm-pipeline, nb-agentic-search, nb-morning-digest: LLM product work; infra and API lines fit better.
- nb-swiftui-app, nb-server-driven-ui, nb-live-activities, nb-ads-max, nb-app-store, nb-dramabreak-*: mobile.
- nb-jira-process, nb-cross-dept, nb-coaching-marketplace: lower fit.
- research (cm-*), pj-wisconsin-autonomous, ld-ece-fellow: lower fit than the projects.

## Constraints

- nb-llm-failure: states what was found, not a confirmed fix.
- Rippling createdOn is 2026-04-02 (posting has been up since spring). Flagged.

## Page-fill check

- 1 page. Bottom margin 0.36in (25.92 pt) → content limit 766.08 pt. Last content yMax 755.02 pt. Unused 11.06 pt.
- itemsep loosened from 0.7pt to 0.85pt after inventory fill (four projects) left 12.55 pt.
- Rendered at 80 dpi: no empty strip, clipping, or overlap.

## Critique pass

- Weakest line: OS coursework. Kept as fill; it backs the DS&A ask.
- Opening verbs: every bullet opens with a different verb.
- Widows: fixed "every later run." (rewrote the debugging bullet to three full lines), "contracts.", and the "Langfuse" skills wrap (Redis Streams moved into the bullet).
