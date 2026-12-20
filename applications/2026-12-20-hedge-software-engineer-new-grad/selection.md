# Selection — Hedge (Hedge Specialty), Software Engineer, New Grad (Ashby de6b724a)

## NewsBreak title

**Software Engineering Intern** — the posting title is "Software Engineer, New Grad". The product is AI agents, but the role is general software engineering (tools, background jobs, integrations, tests). Plain "NewsBreak" heading: a founder-led startup, but not a new-ventures or incubation team. Header city Mountain View, CA (San Francisco role).

## Items used

- nb-llm-pipeline: LLM scoring, final LLM same-story judge (no user gets two alerts for one event), decision log (one row per item with why it fired or not), 11-day shadow, filler 34% → 4%. Maps to "make decisions like these visible" and "tests that ... measure how often our agents get the details right".
- nb-fastapi-backend + nb-swiftui-app: first commit to 89 endpoints, ~1,450 offline tests, Motor fake that reproduces the production cluster's pre-4.4 `$meta` failure as the regression guard; ~6,000 installs and 1,119 peak DAU. Maps to "something you built that someone else used" and "writing tests".
- nb-agentic-search: fixed retrieval on turn 1, capped tool-calling agent after, server-resolved citations (model emits only an index), 20/20 logged queries. Maps to "show where it came from".
- nb-morning-digest: re-sourced onto clusters so bullets carry a source index (10/10 linked); 5,026 users ≈ 81% of 6,215 lifetime users.
- nb-dramabreak-stripe: signature-verified webhook as only trusted fulfillment, idempotent, 60s stale-pending reclaim. Maps to "integrations that recover from interruptions without ... sending a request twice".
- nb-cronjob-outage + nb-live-activities: 5-day silent CronJob outage fixed with paired deadlines; iOS drops a start push with no `aps.alert` while APNs returns 200, fixed by raising on the sender. Maps to "how you tracked down a difficult bug".
- hd-lead-mvp + hd-mentor-process; hd-langchain-apis (short).
- za-mock-interview + za-auth-db; za-demos-contracts + scoring iteration from user testing and recruiters (maps to "what changed after you saw someone use it").
- pj-jobbing: agents plus validators that send failed output back. pj-my-av (short). cm-nl-safety as the fill line.
- Coursework: Foundations of Software Engineering, Distributed Systems, Large Language Model Systems; Algorithms, Software Engineering, Large Language Models in Practice.

## Skipped / gaps

- Not in inventory, not claimed: PDF parsing or document extraction pipelines, email ingestion, insurance domain.
- nb-llm-failure, nb-retired-detector: good, but six NewsBreak bullets is the cap; the Stripe and debugging lines map more directly to idempotent integrations and bug hunting.
- nb-eks-standup, nb-catalog-cache, nb-observability: infra, lower fit.
- iOS UI, ads, Jira, coaching marketplace: off-JD. cm-psc: control theory, weaker than cm-nl-safety.
- cu-traffic-data: left off by the default rule.

## Verification

- tectonic → 1 page, Letter 792 pt. Bottom margin 25.92 pt (0.36 in). Last content yMax 757.79 pt → 8.29 pt unused (passes).
- Rendered and viewed: no clipping, overlap, or empty strip.

## Critique pass

- "Built" opened four bullets: changed the pipeline line to "Designed" and the ZenAI line to "Engineered".
- Widows fixed: "returned success." and "after 60 seconds.". Stripe line no longer claims "a retried event never grants a purchase twice"; it says idempotent, as the inventory does.
- Digest line: dropped "up from 0/6" (the inventory's before figure is ambiguous); "81% of the app's users" printed as "81% of all users" (lifetime users).
- "Watched user-testing sessions" changed to "iterated ... from user-testing sessions" to match the inventory wording.
- Weakest line: the Haddee schemas/API line. Kept as a one-line fill; it still shows LLM product APIs.
