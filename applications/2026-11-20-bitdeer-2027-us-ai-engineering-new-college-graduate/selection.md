# Selection — Bitdeer, 2027 US AI Engineering – New College Graduate

**NewsBreak title:** AI Engineer Intern — the program is "AI Engineering" and spans the AI Agent Platform, model serving and MLOps tracks; the strongest evidence is the LLM pipeline and agentic search work. Heading plain "NewsBreak" (not a 0→1 / ventures JD).
**Header city:** Mountain View, CA (San Jose / Austin; Bay allowed).

## Bullets

NewsBreak (6):
1. nb-llm-pipeline — Kubernetes CronJob, ~1,200 LLM calls/day, bge embed, LLM score, LLM same-story check, 11-day shadow, filler 34% → 4% (by count).
2. nb-agentic-search `design`/`grounded` — fixed RAG on turn 1, bounded tool agent (≤3 hops, 5 tools), SSE, server-resolved citations. JD: agent platform, tool integration, RAG.
3. nb-llm-failure `llm` + `honest` — 65% failure rate, Langfuse, 16,384-token ceiling, 2,048 cap vs p95 1,197. JD: LLMOps / inference reliability.
4. nb-eks-standup + nb-observability — EKS day 3, Helm, Jenkins, HPA 2–4 at 70% CPU, 7 CronJobs, Prometheus / Grafana. JD: Kubernetes, Helm, Prometheus, Grafana.
5. nb-fastapi-backend `believable` + nb-ownership — sole backend author, 89 endpoints, ~1,450 offline tests in CI, ~6,000 installs; SportsBreak linked.
6. nb-cronjob-outage — 5-day silent outage, stuck image pull, paired job and scheduler deadlines. JD: cluster lifecycle, operations.

Haddee (2): hd-lead-mvp `default`; hd-langchain-apis `llm`.
ZenAI (1): za-mock-interview `sole` + za-auth-db.
Research (1): cm-nl-safety (multi-turn LLMs; JD lists AI Research as a track).
Projects (2): pj-my-av (PyTorch training on CUDA and Vertex AI, streaming inference → training/inference platform); pj-jobbing (agents).
Skills: Cloud Native row second with the JD's Kubernetes / Helm / Terraform / Prometheus / Grafana; Go listed second (JD's first language). Certifications kept.
Coursework: CMU Distributed Systems, Large Language Model Systems, Machine Learning. UW Operating Systems, Large Language Models in Practice, Algorithms, Computer Architecture.

## Skipped

- nb-catalog-cache, nb-third-party-proxy: good, but less AI-cloud specific than the six picked.
- nb-retired-detector, nb-jira-process, iOS / ads items: low fit.
- hd-mentor-process, za-demos-contracts, cm-psc, pj-codingplans, pj-cs537-os, pj-wisconsin-autonomous, ld-ece-fellow: no room / lower fit.
- Istio, OpenStack, Argo Workflows, message queues (beyond Redis Streams): in the JD, not in inventory, not claimed.

## Page-fill check

- Compiled with tectonic (2026-11-20 finish pass): **1 page**.
- Page height 792 pt, bottom margin 25.92 pt, last-content yMax 760.20 pt (pdftotext -bbox), **unused height 5.88 pt** (pass: 0–12).
- Visual check (pdftoppm render at 110 dpi): no empty strip at the bottom, no clipping, overlap or cramped text. No widows: the longest last lines are "loop ... 1,197 tokens." and "traffic for 11 days ... 34% to 4%."
- Changed in the finish pass: nothing; the source passed as written.
- Left as is: "filler alerts" is the inventory's own wording (newsbreak.md believable line) and the 34% → 4% before/after gives it context.

## Critique pass

- Opening verbs: Built ×2 (pipeline, my-av), Designed ×2, Led ×1, others once. OK.
- Trimmed to fit the estimate: dropped "45 s limit" and "the model cannot author" from the search bullet, the Helm-env clause from the failure bullet, and the CI tool list from the backend bullet.
- Numbers: 34% → 4% before/after; 65% failure has its token context; ~6,000 installs absolute.
- Weakest line: research (control/safety). Kept as fill; the JD lists an AI Research track and it is the next-best unused LLM item.
