# Selection — Microsoft, Software Engineer II - Backend, Consumer Commerce Platform (200069480)

## NewsBreak title
**Backend Engineer Intern** — posting title "Software Engineer II - Backend"; JD is backend services, APIs, service contracts. Heading is plain "NewsBreak".

Header city: Mountain View, CA (Redmond-only posting; default).

## Items used
- **nb-fastapi-backend + nb-ownership** → NB 1: SportsBreak backend (linked), sole backend author, 89 endpoints, 7 CronJobs on EKS, ~1,450 offline tests gating CI.
- **nb-dramabreak-stripe + nb-dramabreak-ads (promo code)** → NB 2: Stripe web checkout, signature-verified webhook as only trusted fulfillment, idempotent with stale-pending reclaim; promo-code redemption with atomic max_uses (JD: redeem, fulfillment, transaction integrity).
- **nb-jira-process (API specs) + nb-third-party-proxy** → NB 3: 34 contract-first API specs; nine third-party integrations moved server-side, zero credentials in the binary (JD: service contracts, partner integrations, secure engineering).
- **nb-observability + nb-cronjob-outage** → NB 4: Prometheus / Grafana; 5-day silent CronJob outage (JD: metrics, dashboards, root causes).
- **nb-llm-pipeline** → NB 5: dry-run flag + hashed rollout cohort, 11 days shadow (JD: feature flags, deployment safety).
- **nb-catalog-cache** → NB 6: 25–30 requests → 1 call; per-user cache fix (JD: caching, performance / cost tradeoffs).
- **hd-lead-mvp + hd-mentor-process** → Haddee 1; **hd-langchain-apis** → Haddee 2.
- **za-mock-interview, za-demos-contracts** → ZenAI.
- **pj-jobbing** (AI-assisted engineering), **pj-cs537-os**, **pj-my-av**, **cm-nl-safety** (fill).
- Skills: Python / Java / JavaScript lead (JD language list); Backend & Data row with Stripe. Both AWS certifications kept.

## Items skipped
- nb-eks-standup, nb-llm-failure: good ops items, but NB is capped at 6 and commerce items (Stripe, promo code, API specs) are closer to Retail Federation.
- iOS items (nb-swiftui-app, nb-live-activities, nb-ads-max, nb-app-store, nb-server-driven-ui): client work.
- nb-agentic-search, nb-morning-digest: LLM product work, weaker here.
- cm-psc, pj-wisconsin-autonomous, pj-codingplans, ld-ece-fellow: weaker fit.
- No C#, Azure, queues / Service Bus, distributed tracing or on-call rotation in inventory; nothing claimed.

## Page-fill check
- Pages: 1
- Bottom margin: 0.36 in = 25.92 pt; page height 792 pt
- Last content bottom (pdftotext -bbox yMax): 763.01 pt
- Unused height: 3.07 pt
- Visual check: rendered at 70 dpi; no empty strip, clipping or overlap; not cramped.

## Critique pass
- First compile left 30 pt; added the research line.
- Opening verbs: Shipped (Stripe, alert pipeline) and Built (backend, jobbing) each open two bullets; no others repeat.
- Weakest line: research for a commerce backend role; kept as fill.
- Numbers: 13.2 MB vs 10.9 MB stated as per-user vs shared so it does not read as a weak gain.
