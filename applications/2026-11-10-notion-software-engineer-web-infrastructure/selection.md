# Selection — Notion, Software Engineer, Web Infrastructure

## NewsBreak title
Software Engineering Intern (default). The JD title is "Software Engineer"; the work is web client performance, which none of the specialized titles fits better.

## Used
- nb-ownership + nb-swiftui-app + nb-server-driven-ui → bullet 1 (SportsBreak link, primary iOS / sole backend, ~6,000 installs, 1,119 peak DAU, 27 widget types, unknown kinds drop). Client-side resilience.
- nb-catalog-cache → bullet 2 (25–30 requests → 1 call, 3 s per-source budget, first page 2.8 MB / ~4.7 s → ~0.27 MB in 20 sections) and bullet 3 (per-user key 13.2 MB → shared 10.9 MB, home-load copy 9.0 ms → 0.89 ms). Maps to "client loading", "caching", "measuring impact".
- nb-fastapi-backend (regression fake) + nb-observability → bullet 4. Maps to "tests, dashboards, and guardrails that catch regressions".
- nb-ads-max + nb-live-activities → bullet 5 (linker dead-stripping, +7.5 MB delta; APNs 200 drop). Debugging approach; dead-stripping is closest inventory fact to bundling.
- nb-jira-process → bullet 6 (34 specs, ~10,000 lines docs, Jira, onboarding). Maps to "document what you learn".
- hd-lead-mvp + hd-mentor-process, hd-langchain-apis → Haddee (React / Next.js web app).
- za-mock-interview, za-demos-contracts → ZenAI (React / Next.js, UI iteration).
- cm-psc → research (fill).
- pj-jobbing → AI-enabled engineering tools, with validators that check agent output.

## Skipped
- nb-llm-pipeline, nb-agentic-search, nb-retired-detector, nb-llm-failure: LLM product work, not web performance.
- nb-eks-standup, nb-cronjob-outage, nb-third-party-proxy: backend infra; less relevant than client load work.
- nb-dramabreak-*, nb-app-store, nb-morning-digest, nb-manual-broadcast, nb-coaching-marketplace: lower fit.
- TTFT 0.85 s vs 2.53 s (agentic search): single run, not p95; left out.
- pj-my-av, pj-wisconsin-autonomous, pj-cs537-os, ld-ece-fellow: lower fit than jobbing.
- No browser devtools / bundler / React profiling claims: not in inventory.

## Page-fill check
- First build spilled to 2 pages (Projects). Shortened the backend, Haddee and ZenAI bullets (removed widows) and dropped SSE and Agile/Scrum from Skills.
- Pages: 1. Bottom margin 0.36in (25.92 pt) → content limit 766.08 pt. Last content yMax 757.88 pt. Unused 8.2 pt.
- Visual check: no strip, overlap, or clipping.

## Critique pass
- Weakest line: research bullet (not web related); kept as fill since cutting it leaves a gap and no stronger web item remains.
- Opening verbs: "Built" opens 2 bullets; others distinct.
- Numbers: each has a baseline (before → after or absolute scale).
- Skills: Backend & Infra row wraps to two lines; kept because dropping an entry leaves ~21 pt unused.
