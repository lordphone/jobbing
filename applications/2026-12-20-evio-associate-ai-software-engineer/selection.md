# Selection — Evio, Associate AI Software Engineer (Greenhouse 4765515005)

## NewsBreak title

**AI Engineer Intern** — the JD title is "Associate AI Software Engineer": "help build cloud-based applications and AI-enabled tools using Python, SQL, and AWS", connect APIs to enterprise AI tools, test AI-assisted workflows. Plain "NewsBreak" heading. Header city Mountain View, CA (remote US).

## Items used

- nb-fastapi-backend (believable) + nb-ownership / nb-swiftui-app (installs): Python REST APIs, 89 endpoints on AWS EKS, ~1,450 offline tests, ruff / pyright / pytest CI gate ("Python REST APIs", "unit and integration tests", "automated checks").
- nb-agentic-search: RAG first turn, capped tool-calling agent on follow-ups, server-resolved citations so the model cannot author a URL ("verify that responses include only approved data fields"), entity resolution 20/20 logged queries ("test AI-assisted workflows against known answers").
- nb-llm-pipeline (gate + believable): embeddings, LLM scoring and dedupe, hand-graded alerts, 11-day production shadow, filler 34% → 4% (printed "low-value alerts").
- nb-catalog-cache: cache code was written by an AI agent and he wrote tests for it ("verify generated code before submitting it for review"); 13.2 MB per user → one 10.9 MB copy. "Reviewed" is backed by "the code was clean and he wrote tests for it".
- nb-llm-failure + nb-cronjob-outage: "use logs and monitoring to investigate failures". "Traced" (no post-deploy confirmation).
- nb-third-party-proxy + nb-swiftui-app (Firebase auth) + nb-jira-process (34 API specs): zero third-party keys in the binary, sign-in, "document API behavior".
- hd-langchain-apis (first: AI APIs), hd-lead-mvp + hd-mentor-process.
- za-mock-interview + za-auth-db + za-demos-contracts: PostgreSQL, auth, LLM app.
- pj-jobbing (Claude Code agents, validators), pj-codingplans (tests LLM providers against needle-in-a-haystack and long-context checks; "nerfed" rewritten as "weakened"), pj-my-av (fill).
- Coursework: Large Language Model Systems, Machine Learning, Foundations of Software Engineering; Large Language Models in Practice, Software Engineering, Algorithms.

## Skipped / gaps

- Not in inventory, not claimed: AWS Lambda, API Gateway, S3, Redshift, Codex, healthcare / PHI work, role-based access patterns. Terraform is in skills.md and listed in Skills, but no bullet claims Terraform work.
- nb-eks-standup, nb-observability (Prometheus / Grafana in Skills), nb-catalog fan-out (25–30 → 1), iOS / ads / Stripe items: space went to AI testing and API lines.
- cm-* research: dropped when the page ran to two pages; codingplans and my-av fit better.
- cu-traffic-data (SQL): off by default (2026-11-04 rule).

## Verification

- tectonic → 1 page, Letter 792 pt. Bottom margin 25.92 pt. Last content yMax 761.57 pt → 4.51 pt unused (passes).
- Rendered and viewed: no empty strip, clipping, overlap or cramped text.

## Critique pass

- First build ran to 2 pages: dropped my-av, then tightened the alert bullet ("before launch" removed, ending "34% to 4%" no longer on its own line) and dropped Jenkins from Cloud & DevOps (Grafana was alone on a line); that freed room to bring my-av back.
- "Claude Code" split across the AI & LLM wrap: tied it and added "/ AI coding tools" (skills.md entry), which the JD asks about.
- codingplans: "nerfed" (slang) replaced with "weakened caching or heavily quantized their models".
- Weakest line: my-av (driving ML, not AI tooling). Kept as fill; nothing stronger left that fits.
- Opening verbs: Built ×2, Designed ×2, others once. No one- or two-word last lines.
