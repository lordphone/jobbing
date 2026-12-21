# Selection — Mercor, Member of Technical Staff, Fraud Engineering

## NewsBreak title
**Backend Engineer Intern** — JD: "Build backend and data systems that detect fraud in real time and scale with the platform", "strong Python and SQL, and experience building production systems at scale". Heading plain "NewsBreak".

## Header
New York, NY — the posting lists New York City only (on-site 5 days), with no Bay option.

## Items used
- NewsBreak 1 — nb-llm-pipeline (shadow, decision log): per-item decision log, 11 days of production shadow, 4,100+ decision rows, filler 34% → 4%. Maps to "real-time detection", "prove it works, and automate enforcement when the data supports it".
- NewsBreak 2 — nb-llm-pipeline (gate + rejected rule): nothing-happened median 89 vs 90; categorical gate; rejected "multi-event = roundup" rule that caught 91% of filler but killed the two highest-reach real alerts. Precision / false-positive judgment; "let the data decide".
- NewsBreak 3 — nb-retired-detector: 19 hours of production shadow, 901 min p50 (~15 h) vs 1.8 min pipeline; kept corroboration as offline ground truth. "Form hypotheses, run experiments".
- NewsBreak 4 — nb-fastapi-backend (believable). Python, production systems.
- NewsBreak 5 — nb-third-party-proxy + nb-dramabreak-stripe (signature-verified webhook as the only fulfillment, idempotent). Platform integrity / payments partner.
- NewsBreak 6 — nb-ownership (believable). Ownership of production at scale.
- Haddee — hd-lead-mvp (agile) + hd-mentor-process; hd-langchain-apis (llm).
- ZenAI — za-mock-interview (with-auth, sole); za-demos-contracts (contracts) + recruiter-scoring fact.
- Research — cm-psc (default, lowercased name) + cm-nl-safety: probabilistic safety under uncertainty, Bayesian estimators, multi-turn LLMs. Quantitative / research mindset.
- Projects — pj-my-av (ML hands-on), pj-jobbing (LLM agents in production use, validators).
- Skills — Languages row leads with Python, SQL (JD names both); ML & AI row second; Certifications row kept.
- Coursework — CMU: ML, Data Science for SE, LLM Systems; UW: Algorithms, LLMs in Practice, Operating Systems.

## Items skipped
- nb-agentic-search: strong, but the alert-pipeline evaluation story maps better to detection; space.
- nb-llm-failure, nb-catalog-cache, nb-eks-standup, nb-cronjob-outage, nb-observability: infra detail, lower value here.
- nb-jira-process (security ticket audit): considered for integrity; cut for space after the Stripe fulfillment line.
- Mobile items (nb-swiftui-app, nb-live-activities, nb-ads-max, nb-server-driven-ui): not in JD.
- ld-ece-fellow, pj-codingplans, pj-wisconsin-autonomous: less relevant.
- China Unicom SQL: left off resumes by default (his rule).

## Page-fill check
- Pages: 1
- Bottom margin: 25.92 pt; page height 792 pt
- Last content yMax: 761.46 pt
- Unused height: 4.62 pt (within 0–12)
- Visual check: rendered at 80 dpi; no empty strip, clipping, overlap or cramped text.

## Critique pass
- First render had "Built" opening four bullets; changed alert pipeline to "Designed" and my-av to "Trained". Built ×2, Designed ×2 now.
- Widows fixed: CMU coursework spilling "Distributed Systems" (dropped that course), "real alerts." on the gate bullet, "Stripe" alone on the Backend row, "4%." on the alert bullet.
- Filled the freed space with cm-psc in the research line, user stories / PR reviews in Haddee, and the recruiter-scoring fact in ZenAI.
- Weakest line: the SportsBreak installs line. Kept: it is the scale / ownership proof the JD asks for ("production systems at scale").
