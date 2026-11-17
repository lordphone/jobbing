# Selection — Mercor, Software Engineer, Fraud (Platform Engineering)

## NewsBreak title

**Backend Engineer Intern.** JD: "Strong backend engineering fundamentals and comfort building production systems"; "backend systems that detect suspicious behavior". Heading plain "NewsBreak". Header city: Mountain View, CA (SF or NYC; Bay option).

## JD → items

| JD ask | Items |
|---|---|
| Own large ambiguous scopes, production backend | nb-ownership `believable`; nb-fastapi-backend `believable` |
| Detection systems; visibility into the effectiveness of prevention over time | nb-llm-pipeline (decision log with a reason per item, 11-day production shadow, 4,100+ decisions, filler 34% → 4%) |
| Identity verification, platform security | nb-third-party-proxy (zero third-party credentials in the iOS binary) + nb-swiftui-app (Firebase sign-in Google/Apple/email, guest-first sessions upgraded via `link()`); za-auth-db |
| Abuse prevention, payment integrity | nb-dramabreak-stripe (signature-verified webhook as only trusted fulfillment, idempotent) + nb-dramabreak-ads (promo-code redemption with atomic `max_uses`) |
| High-judgment approach to security | nb-jira-process `audit` (reopened closed security tickets with line-level evidence) + Jira backlog / 34 specs |
| Probabilistic reasoning | cm-psc + cm-nl-safety Bayesian estimators |
| Spotting providers acting against users' interests | pj-codingplans |

## Bullets

NewsBreak (6): nb-ownership `believable`; nb-fastapi-backend `believable`; nb-llm-pipeline (detection + decision-log framing); nb-third-party-proxy + nb-swiftui-app auth; nb-dramabreak-stripe + promo codes (DramaBreak hyperlinked); nb-jira-process `audit` + `default`.
Haddee (2): hd-lead-mvp `agile`; hd-langchain-apis `short`.
ZenAI (2): za-mock-interview `sole` + za-auth-db; za-demos-contracts `contracts`.
Research (1): cm-psc fused with cm-nl-safety Bayesian estimators.
Projects (2): pj-codingplans ("nerfed" reworded); pj-jobbing.
Skills: Backend & Data row with Stripe; an Identity & AI row (Firebase Auth / Sign in with Apple, tool calling, RAG, Bayesian estimation). Certifications kept.
Coursework: CMU Distributed Systems, Machine Learning, Data Science for Software Engineering. UW Algorithms, Operating Systems, Large Language Models in Practice.

## Skipped

- nb-agentic-search (20 req/min rate limit and server-resolved citations are security-flavored, but the line is mostly search), nb-catalog-cache, nb-eks-standup, nb-cronjob-outage, nb-llm-failure: lower fit than the security / integrity lines.
- iOS / ads items: not relevant.
- No fraud or abuse-prevention role in inventory; not claimed. JD asks 2+ years; he has internships only (flag).

## Page-fill check

- 1 page. Bottom margin 0.36in (25.92 pt) → content limit 766.08 pt. Last content yMax 760.14 pt. **Unused 5.94 pt.**
- Iterations: removed widows ("34% to 4%.", "adaptation."), which left 19 pt free; expanded the research bullet with the PSC result (outperformed Adaptive MPC) to fill.
- Rendered at 70 dpi: no empty strip, clipping, overlap, or cramped text.

## Critique pass

- "false-positive filler alerts" was interpretive and jargon; now "low-value alerts from 34% to 4% of sends".
- "LLM detection pipeline" said nothing about what it detects; now "LLM breaking-news detector".
- "put Firebase auth in front" was vague; now "shipped Firebase sign-in ... where guest sessions upgrade to accounts in place".
- Opening verbs: Shipped ×2, Built ×2, others once. No widows.
- Weakest line: Haddee API bullet (LLM features, not fraud). Kept: it shows schema and API design, and nothing unused fits better in one line.
