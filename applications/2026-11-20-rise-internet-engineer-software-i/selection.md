# Selection — Rise Internet, Engineer, Software I (Req 4206)

## NewsBreak title
Software Engineering Intern. The JD is a general "Engineer, Software I" role (web apps, automations, integrations, Python APIs) built with AI coding tools. It is not AI/LLM product work as such, and it is not backend-only, so the default title fits best.

Header city: Mountain View, CA (JD is Irving, TX or TX-Remote with no Bay option, so the default applies).

## Items used
- nb-fastapi-backend (believable): first commit, 89 REST endpoints, 7 Kubernetes CronJobs on EKS, ~1,450 offline tests gating CI. JD: Python APIs, Kubernetes, writing tests, CI/CD.
- nb-llm-pipeline (believable): embeddings, LLM scoring, LLM duplicate check, 11-day production shadow, filler 34% → 4%. JD plus: LLM APIs, data pipelines, evaluation practices.
- nb-agentic-search (default, verb changed to "Shipped"): fixed RAG first turn, capped tool-calling agent on follow-ups, 20/20 logged queries. JD plus: tool calling, agents, RAG.
- nb-third-party-proxy + nb-dramabreak-stripe (fused): nine integrations server-side, zero API credentials, Stripe webhook as only fulfillment path. JD: integration, webhooks, authentication.
- nb-catalog-cache: AI-agent-written cache keyed per user (13.2 MB each, never hit) → shared 10.9 MB copy as the pod neared 512 MiB. JD: "independently verify code, including AI-generated code".
- nb-cronjob-outage + nb-observability (fused): 5-day silent outage, job and scheduler deadlines, Prometheus/Grafana. JD: support what you ship, on-call, monitoring.
- hd-langchain-apis (llm), hd-lead-mvp + hd-mentor-process (fused): schemas, REST APIs, LangChain; 8-intern team, PR reviews, Git.
- za-mock-interview (sole, with auth), za-demos-contracts (fused with recruiter iteration): JD's "partner with teams, triage requests with stakeholders".
- cm-nl-safety: LLM research as fill.
- pj-jobbing: Claude Code agent skills plus Python scripts, a validator that sends failures back. JD required item: hands-on agentic coding tool use.
- pj-codingplans: LLM coding plans testing (KV caching, long context). Changed "nerfed" to "cut" for tone.
- Skills: Python/TypeScript first; Claude Code / AI coding tools, LLM tool calling / agents, MCP, RAG in the second row (JD required and plus items). PostgreSQL / MySQL from the JD's stack. Certifications row kept.

## Items skipped
- nb-llm-failure: strong debugging story, but NewsBreak is capped at 6 and the cache bullet already covers verifying AI-written code.
- nb-jira-process (docs, specs): the JD values documentation, but it lost to the six technical bullets. Worth raising in an interview.
- nb-swiftui-app, nb-live-activities, nb-ads-max, nb-dramabreak-ads, nb-app-store: iOS / ads, not this JD.
- nb-eks-standup: overlaps the backend and outage bullets.
- pj-my-av, pj-wisconsin-autonomous, pj-cs537-os, ld-ece-fellow: less relevant than the two LLM-tooling projects.

## Page-fill check

- Pages: 1
- Bottom margin: 25.92 pt (0.36 in, `shared/preamble.tex`)
- Last content yMax: 759.97 pt
- Unused height: 792 − 25.92 − 759.97 = 6.11 pt (pass, 0–12)
- Visual check (pdftoppm at 110 dpi): no empty strip, clipping, overlap or cramped text; no widows.
- Changes: No content changes; compiled as written.

## Critique pass (source, then rendered page)
- Opening verbs: Designed ×2 (NewsBreak, Haddee), everything else once.
- Weakest line: codingplans (in-progress side project). Kept: it shows hands-on LLM tool evaluation, which the JD lists as a plus. Swap for ld-ece-fellow or pj-cs537-os only if the page overflows.
- "nerfed" changed to "cut" (tone rule).
- Numbers: 13.2 MB is framed per user and "never hit", so it does not read as a small gain.
- Widows: none on the rendered page. "Filler alerts" kept: it is the inventory's approved wording for the 34% → 4% metric.
