# NewsBreak (ParticleMedia)

- official title: Engineering Intern
- printed title: pick one from the list below to match the JD; do not invent another
  - Software Engineering Intern — default; general SWE / "software engineer" JDs. Print "SWE Intern" only if the JD itself says SWE.
  - Engineering Intern — official title; use when no other title fits (for example infra or mobile)
  - Backend Engineer Intern — JD is backend, APIs, or services; he was the sole backend owner and most of the work was backend
  - Full-Stack Engineer Intern — JD is full-stack / fullstack; iOS + FastAPI from the first commit, primary iOS engineer and sole backend owner
  - iOS Engineer Intern — JD is iOS / Swift / SwiftUI; primary iOS engineer, App Store, Live Activities
  - AI Engineer Intern — JD is AI / ML / LLM / agents as product work; the intern work was written with AI
- default printed title: Software Engineering Intern
- team: Venture / NexBreak
- venture team: builds NewsBreak's new products (new ventures); he was a generalist software engineer placed on whichever venture the team needed, not tied to one product — SportsBreak (primary), DramaBreak, `nbot-curator-server`, newsletter tool
- heading: print plain "NewsBreak" by default. Append " (Venture Team)" only when the JD is about new products, new ventures, 0→1 work, or founder / incubation-style teams (for example Retell AI's Founders Initiatives). Do not carry it over from a template.
- dates: May 11, 2026 -- August 14, 2026
- location: Mountain View, CA (in-office)
- primary: SportsBreak iOS + `sportsbreak-service`
- SportsBreak App Store link: https://apps.apple.com/app/id6762649287 — on every resume, hyperlink the name "SportsBreak" in the iOS / SwiftUI bullet to this page (`\href{https://apps.apple.com/app/id6762649287}{SportsBreak}`); name the app there rather than "a consumer sports app"
- secondary: DramaBreak (iOS + `aigc-service`), `nbot-curator-server`, newsletter tool
- DramaBreak App Store link: https://apps.apple.com/app/id6758861738 — when a resume names DramaBreak, hyperlink the name to this page (`\href{https://apps.apple.com/app/id6758861738}{DramaBreak}`)
- stack: Python 3.12, FastAPI, MongoDB/Motor, Pydantic, Swift/SwiftUI, Firebase, APNs, Amplitude, AppLovin MAX, Kubernetes/EKS, Helm, Jenkins, Docker, GitHub Actions, Langfuse, Prometheus, Grafana, RAG
- grew the app with the team
- numbers on resumes (the general rule is in `.agents/skills/resume/SKILL.md`):
  - fine to print: ~6,000 installs, 1,119 peak daily users, 89 REST endpoints, 25–30 requests → 1, 11 days of shadow testing, ~5,000 digest users, nine integrations
  - interview-only: 20/20 and every other search test score, cache sizes and 78×, test counts and run time, line / view / router / PR / commit counts, token counts, filler percentages, binary sizes, latency in ms or µs
  - do not pair 1.4K App Store ratings with ~6,000 installs or the daily users: the ratings were counted after the internship and the ratio looks implausible

---

# Ownership

## nb-ownership

tags: leadership, fullstack
facts:
- sole full-time engineer on SportsBreak iOS + backend from ~2026-06-12 (Vivek last activity) until Khalil joined ~2026-07-01; onboarded Khalil
- primary iOS engineer and majority owner of the iOS app (his corrections, 2026-10-22 and 2026-12-28)
- sole backend owner (his words, 2026-12-28; replaces "sole backend author")
- team of ~6
- authored 344 PRs across 5 repos, 340 merged
- opened backend repo with first commit on 2026-05-12
- iOS 43,695 lines / 222 Swift files; backend 61,661 lines / 257 py files
approved:
- default: Shipped SportsBreak to the App Store as the team's primary iOS engineer and sole backend owner; the app reached ~6,000 installs and 1,119 peak daily active users.
- onboarding: Kept SportsBreak's iOS app and backend moving as its only full-time engineer for nearly three weeks, then onboarded the next engineer.

---

# Backend

## nb-fastapi-backend

tags: backend, api, testing
facts:
- first commit 2026-05-12
- Python 3.12 / FastAPI / MongoDB (Motor)
- 89 endpoints (53 GET, 18 POST, 10 DELETE, 8 PUT) across 27 routers
- 129 Pydantic models, 29 repositories, 26 collections, ~48 indexes
- 7 Kubernetes CronJobs
- 10 runtime dependencies; no ORM, no Redis, no Celery
- ~62k lines backend; `app/` 29,680 vs `tests/` 29,628 (1:1 line ratio)
- test suite grew 25 → ~1,450 (his last commit; later main includes others' tests)
- fully offline in 0.17s — no Mongo, no Firebase, no network
- hand-written Motor fake deliberately reproduces the production cluster's pre-4.4 `$meta` failure (that mismatch silently killed a search leg behind HTTP 200 on 2026-07-22)
- the raise is the regression guard
- ruff + pyright (pinned 1.1.410) + pytest CI gate
- 99.7% return-type / 99.5% parameter annotation coverage
approved:
- default: Built the app's FastAPI and MongoDB backend from its first commit to 89 REST endpoints on AWS Kubernetes (EKS), with automated tests, linting, and type checks in CI.
- testing: Built a test suite for the backend that runs without a database or network, and made it reproduce a production database error that had silently broken part of search.

## nb-eks-standup

tags: infra, kubernetes, ci
facts:
- production EKS on day 3 (Helm, Jenkins, corp-internal ingress)
- diagnosed DNS → TLS → admission-policy chain blocking iOS on public networks; real fix was a public domain (`api.sportsbreak.ai` live 2026-05-22)
- found stale ArgoCD app pinning `v0.1.0` with `prune: true, selfHeal: true` that would have wiped Jenkins deploys
- 7 CronJobs; HPA min 2 / max 4 at 70% CPU
- two-stage amd64 image (pymongo bson C extension SIGILLs on arm64)
- ruff / pyright / pytest GitHub Actions gate added after two tests had been red on `main` (Jenkins previously only built the image)
- Helm 689-line values against an external org chart
- unconfirmed: whether he created the EKS cluster or deployed to an existing one; say "deployed", not "stood up"
approved:
- default: Deployed the backend to production on AWS Kubernetes (EKS) in the first week using Helm and Jenkins, and later added automated tests, linting, and type checks to CI.
- networking: Traced a chain of DNS, TLS, and cluster-policy problems that blocked iOS users on public networks, and fixed it by moving the API to a public domain.

## nb-third-party-proxy

tags: backend, mobile, security
facts:
- migrated nine third-party integrations server-side (SportsDataIO ×3, YouTube Data v3, SerpApi, DeepInfra LLM + embeddings, NBot public + internal, internal comment classifier, APNs)
- iOS binary ships zero third-party API credentials
- ESPN proxy rolled back 2.5 hours later — ESPN public API has no key, so the proxy added latency and a health dependency for nothing
approved:
- default: Moved nine third-party integrations to the backend so the iOS app ships with no third-party API keys.

## nb-catalog-cache

tags: backend, infra, performance
facts:
- World tab ~25–30 client requests → 1 backend call (day 5); 3-second per-source budget
- cache was 13.2 MB per user keyed per user (hit rate structurally zero)
- re-keyed on content / `curator_id` → 10.9 MB shared, 78× smaller
- 15 µs shallow vs 127 µs deep copy (8.6×); home-load copy 9.0 ms → 0.89 ms
- 512 MiB pod; uncapped catalog would OOM (CACHE_MAX_ENTRIES 10,000 implied ~111 GB)
- catalog 97 → 206 topics; section ~53 KB resident / ~9 KB serialized; full catalog ~11 MB resident / ~1.9 MB JSON
- first-page payload 2.8 MB / ~4.7 s → 20 sections ≈ 0.27 MB
- 168 of 206 topics previously unreachable without paging
- cache code was written by an AI agent; the code was clean and he wrote tests for it
- found the per-user key after the pod's memory climbed toward the 512 MiB limit as the app grew (not caught before production)
- unconfirmed: whether the per-user cache shipped in his own code; do not present it as someone else's bug
approved:
- default: Cut loading the World feed from 25–30 network requests to one backend call, and replaced per-user cached copies with one shared copy so memory no longer grew with every user.

## nb-cronjob-outage

tags: infra, kubernetes, debugging
facts:
- 5-day silent outage of the `push-live-activities` CronJob
- empty image tag → ImagePullBackOff (non-terminal) → Job stayed Active → Forbid concurrency skipped every later run
- fixed with paired Job `activeDeadlineSeconds` and scheduler `startingDeadlineSeconds` (SVC#93)
- fixed the mechanism, not the detection (no cron success/duration metrics)
approved:
- default: Found why Live Activity updates had silently stopped for five days (one stuck Kubernetes job blocked every later run) and added time limits so it cannot block the schedule again.

## nb-observability

tags: infra, kubernetes, observability
facts:
- he set up Prometheus and Grafana for the SportsBreak backend
- Prometheus collected metrics from the AWS EC2 instances (EKS nodes) the backend ran on
- Grafana for dashboards
- which metrics, how many dashboards, and any alerts are not recorded yet; do not invent them
- not CronJob success/duration metrics (see nb-cronjob-outage)
approved:
- default: Set up Prometheus metrics and Grafana dashboards for the SportsBreak backend on EKS.

---

# iOS / mobile

## nb-swiftui-app

tags: mobile, frontend, fullstack
facts:
- primary iOS engineer
- 43,695 lines, 233 views, 12 view models, 26 service types, 196 previews
- iOS 18+, iPhone-only, 28 SwiftPM pins, no CocoaPods
- Firebase auth: Google + Apple + email/password; guest-first anonymous sessions upgraded via `link()`
- analytics catalog: ~50 custom events at first ship; 72 names; 76 queryable in Amplitude by Aug 2026
- 74 typed emit methods, server-side allowlist
- binary with zero third-party API keys (after proxy migration)
- App Store listing: https://apps.apple.com/app/id6762649287
- the app reached peak DAU 1,119 (2026-08-10) and 5,999 installs by 2026-08-11 (Amplitude)
- 1.4K App Store ratings as of 2026-10-01 (public listing; after the internship ended)
- grew the app with the team
- no iOS test target and no CI
- unconfirmed: why 5,999 installs and 6,215 lifetime users (nb-morning-digest) differ
approved:
- default: Primary iOS engineer for SportsBreak, a SwiftUI app with ~6,000 installs; built sign-in with Google, Apple, and email, plus product analytics.

## nb-server-driven-ui

tags: mobile, frontend
facts:
- built the server-driven UI
- backend registry has 27 widget types; iOS has 31 widget renderer files
- World feed paging, topics catalog, search sections, region bucketing
- unknown widget/section kinds dropped rather than failing a page
- a new catalog surface does not require an App Store release
approved:
- default: Built a server-driven UI so new content sections can go live in the iOS app without an App Store release.

## nb-app-store

tags: mobile
facts:
- live to users ~20 days into the internship (~2026-05-31; correction from Lordphone, 2026-11-20 — replaces "launched 2026-06-17")
- 3+ FIFA/World Cup trademark rejections (06-10, 06-12, 06-15); a release was approved 2026-06-17 — unclear which release these were
- cut the hero World Cup feature to launch at all
- worked with legal for guidance while stuck on the trademark rejections (see nb-cross-dept)
- ATT rejection: SwiftUI `.onChange` does not fire for its initial value, so cold launch skipped the prompt; moved to `didBecomeActive`
- custom product page ASO approved 2026-07-15 after one rejection
- #129 App Store Sports chart
- unconfirmed: whether the World Cup feature was cut for the first launch (~2026-05-31) or the 2026-06-17 release
approved:
- default: Got SportsBreak live on the App Store about three weeks into the internship, and worked with legal through later trademark rejections.

## nb-live-activities

tags: mobile
facts:
- ActivityKit Live Activities + widget extension
- shared ScoreboardKit compiled into both targets; removed ~380 lines of bespoke scoreboards
- Live Activity push-to-start had never worked: iOS drops a start push with no `aps.alert` while APNs returns HTTP 200; fixed by raising on the sender
- went down a rabbit hole of irrelevant leads before finding the real cause (APNs 200 meant logs showed no problem)
- general, across his debugging: AI tools have repeatedly claimed with confidence to have found a bug's cause, then contradicted themselves one turn later after reading log output
approved:
- default: Shipped live scores on the lock screen with ActivityKit, and fixed remote start, which had never worked because iOS silently drops start pushes that have no alert text.

## nb-ads-max

tags: mobile, ads
facts:
- migrated SportsBreak (and DramaBreak) to AppLovin MAX with Liftoff/Mintegral mediation
- root cause: `NSClassFromString` adapter instantiation → linker dead-stripped static archives
- proved `-ObjC` fix: binary 28.36 → 36.19 MB (+7.5 MB) and adapter symbols 0 → 2
- native fill 1/3 → 5/0 in one session
- `app-ads.txt` SportsBreak 62 → 1,332 records, recovering three days of silently discarded Liftoff bids
approved:
- default: Migrated the app's ads to AppLovin MAX and found why partner ad networks failed to load: the build was stripping out their code.
- app-ads: Fixed the app's list of authorized ad sellers (app-ads.txt), recovering bids that had been silently discarded for three days.

## nb-morning-digest

tags: llm, mobile, frontend
facts:
- Catch Me Up personalized morning digest — live 2026-07-14
- ~1,341 generations/day
- 5,026 unique users via `catch_me_up_digest_view` ≈ 81% of 6,215 lifetime users
- digest bullets use a cluster `source` index (10/10 bullets linked vs 0/6 → 5/6 on the old sourceless markdown)
- SWR caching on the digest path
approved:
- default: Shipped a personalized LLM morning digest of sports news, seen by ~5,000 users.
- citations: Shipped a personalized LLM morning digest seen by ~5,000 users, and linked its bullets to their source articles.

## nb-manual-broadcast

tags: mobile, backend
facts:
- manual segment-broadcast tool, live
- World Cup notifications were faster than other sports apps (Real Sports) and arrived a minute before FOX broadcasted a goal
- LeBron-to-76ers 2026-07-24: 117 people, 90 phones buzzed
- unconfirmed: how often alerts beat FOX and how it was timed
approved:
- default: Built a tool for sending push alerts to chosen groups of users, used live during the World Cup.

---

# LLM / search / alerts

## nb-retired-detector

tags: llm, backend
facts:
- first breaking-news detector used corroboration (how many publishers covered a story)
- 19 hours of production shadow: pipeline 1.8 min p50 vs 901 min (15 h) from the story's first article
- 20 of 26 would-be alerts >6 h old; 35 fires = 21 distinct stories; 12 UFC vs 1 NFL
- most-corroborated item (5 publishers) was UFC card-filler
- deleted the detector, 1,003-line calibration harness, and tests — net −882 lines — 2 days 1 hour after writing them
- kept corroboration as offline ground truth ("useless at t=0, useful at t+15h")
approved:
- default: Tested my first breaking-news detector on production traffic, found it flagged stories hours too late, and replaced it with LLM scoring of each article on arrival.

## nb-llm-pipeline

tags: llm, backend, infra
facts:
- designed ingest → embed → LLM-score → select → LLM same-story dedupe → APNs in the same CronJob run (~2 min ingest-to-decision)
- embed: DeepInfra `BAAI/bge-base-en-v1.5` (not an LLM), L2-normalized; cosine shortlists near-duplicates against that user's last 3 days — not corpus clustering
- score: DeepSeek-V4-Flash, one call per article, temperature 0; categorical `happened / speculative / no_event` + 0–100 importance; model never sees topic or season
- select: percentile vs that topic's rolling 7-day score distribution (not article/publisher count), plus an absolute score floor so a quiet topic cannot promote its least-bad item
- low-water bar: 90th percentile if that user has been quiet 20h, else 98th
- quiet hours: UTC 07:00–12:00; alerts in the window are dropped, not deferred
- final LLM same-story judge so a user does not get two notifications for the same event; cosine >= 0.84 same / < 0.70 different / 0.70–0.84 one LLM call per pair
- notifications are personalized to topic followers
- caps: 2/day and 1/topic per user — 1/topic sits on top of the daily cap
- trending path for users who follow nothing: national curator only, best-scoring item of the run, absolute score >= 65, 1/day
- 5% rollout hash (`sha1(uid) % 100`) is a blast-radius control, not an A/B; cohort was pre-set to 100% so flipping dry_run could not half-apply
- deliver: APNs fan-out plus an in-app inbox row per user
- decision log: one row per item with why it fired or did not (`sent` / `below_bar` / `not_event` / `no_audience` / `all_suppressed`)
- Kubernetes CronJob; ~1,200 LLM calls/day; DeepSeek-V4-Flash; `bge-base-en-v1.5`
- production shadow: 11 consecutive days of formal reviews (2026-07-31 → 08-10)
- 4,100+ decision rows in the shadow window
- `NEWS_ALERTS_DRY_RUN` flipped to false — shipped, live sends
- filler by count: 34% → 4%
- filler device-weighted: 29% → 3%
- hand-graded alerts: nothing-happened scored median 89 vs 90 for confirmed events, so added a categorical `happened / speculative / no_event` gate
- 13% of good alerts blocked by the gate
- 127-alert holdout: 36% blocked vs 37% on the tuned day
- prompt ablation: category block alone catches 52% of filler
- rejected a "multi-event = roundup" rule that caught 91% of filler but killed the day's two highest-reach real alerts (218 and 123 devices) to remove ~40 devices of filler
- temp 0 re-score: most scores identical; 4 crossed the alert line
- live send rate: 1.8 median/day, cap 2/day and 1/topic, all users
- 2/day cap held over 11,745 user-days with zero violations
- quiet hours shipped 2026-08-10 (`SVC#152`); dedupe threshold stayed 0.78
- the point is that he fixed the bad alerts; live vs shadow does not matter to him (2026-12-28). Say the fix in words, and do not claim the filler percentages or 1.8 sends/day were measured on live sends
- unconfirmed: dedupe "stayed 0.78" vs the 0.84 / 0.70 cutoffs
approved:
- default: Built a personalized breaking-news alert pipeline that scores articles with an LLM and filters out duplicate stories; tested it on production traffic for 11 days before sending alerts to users.
- design: Designed a news-alert pipeline that judges each article against its topic's recent history, limits each user to two alerts a day, and uses an LLM to avoid alerting twice on the same story.
- backend: Built a scheduled Kubernetes job that scores new articles with an LLM, picks the ones worth sending to each user, and delivers push notifications.
- quality: Fixed a news-alert pipeline that kept picking low-value alerts: importance scores alone could not separate real events from articles where nothing had happened, so I added a check that filters those out.

## nb-agentic-search

tags: llm, search, backend
facts:
- shipped 2026-08-07 — `POST /api/v1/search/answer`, one SSE endpoint, two modes, split on who decides how many retrievals
- turn 1 (committed search): deterministic RAG — code plans retrieval; zero model-initiated retrievals; 1 streaming answer + 1 concurrent suggestion, neither given `tools`
- turn 2+ (in-chat follow-up): the model picks tools; ≤3 hops, ≤4 calls/hop, 45s wall clock
- 5 whitelisted tools: `search_articles`, `find_games`, `scores_on_day`, `standings`, `resolve_entities`
- hybrid retrieval underneath: substring + Mongo `$text` + `BAAI/bge-base-en-v1.5` vector, fused by RRF (k=60), 7-day half-life recency floored at 0.2, cosine floor 0.62
- any retrieval leg failing degrades to the survivors; only all legs failing is a 500
- entity resolver is the query rewriter: pass catalog display names to the index, not the question words — raw "how did the dodgers do last night" retrieved WNBA / Godzilla noise; "Los Angeles Dodgers" did not
- question-shaped gate: bare entity lookups skip the LLM (most real `search_submit` traffic)
- evidence floor before answering, re-applied on turn 2+
- server-resolved citations by index — model emits `[n]` only, cannot author a URL; unresolvable index dropped
- DeepSeek-V4-Flash over DeepInfra (not Claude); native tool calling verified against the live gateway before the loop was fixed
- SSE streaming; conversation state client-held (no PII at rest); 20 req/min per uid
- TTFT 0.85s vs 2.53s full answer — single-run, not p95
- 23 problems found by manual grounding spot-check
- ~62% of corpus invisible to in-process vector index (20,000 of 53,639 docs)
- Amplitude: 187 unique search users lifetime
- multi-turn conversations with suggested follow-ups
- deterministic span-based entity resolution over 206-entity catalog
- 0% → 100% P@1 on real logged queries that previously returned nothing
- 28/28 recall, 20/20 P@1, 0/10 zero-result
- 0.4 ms per resolve
- rejected embeddings: cosine returns one blurry neighbour where span matching returns both teams
- eval harness runs against the real committed catalog, not a fixture
- unconfirmed: whether the 20 test queries were picked before or after building the resolver
approved:
- default: Built an LLM search feature that answers sports questions with cited sources and handles follow-ups; combined keyword and vector search, and matched team names so plain-English questions find the right articles.
- agent: Built the follow-up mode of an LLM search feature, where the model chooses among five tools for articles, games, scores, and standings, with limits on steps and time.
- citations: Designed LLM search answers so the server looks up every cited source, which keeps the model from inventing links.
- entities: Added team and topic name matching to search, so plain-English questions that used to return nothing now find the right articles.

## nb-llm-failure

tags: llm, infra, debugging
facts:
- another team's LLM pipeline (`nbot-curator-server`, 1,661-commit repo); helped debug it
- 10 commits / 7 PRs
- earlier outage: DeepInfra HTTP 402 ($0 balance) swallowed by bare `except:`; PR #250 model-id fallback across 4 call sites
- ~65% run-failure rate
- Redis streams: one `read_article` stall killed an `asyncio.gather` batch
- Langfuse: unbounded reasoning loop, `enable_thinking`, no `max_tokens`, runaways at 16,384; one trace 701 s / 16,384 tokens / empty JSON
- successful reads: min 354 / p50 684 / p95 1,197 / max 1,197
- sized 2048-token cap (truncates 0% of observed successes)
- binomial predicted 49–66% vs observed 65%
- Helm env shadowed the code default
- timeout raise labeled a band-aid in the PR body with a pre-registered falsification test
- no post-deploy confirmation that the failure rate dropped
approved:
- default: Helped debug another team's LLM pipeline in which about 65% of runs were failing; used Langfuse traces to find a reasoning loop with no output limit.

---

# Cross-team / process

## nb-cross-dept

tags: leadership, stakeholders
facts:
- quick, startup-style environment
- title was Engineering Intern, but he was entrusted with major ownership
- communicated with multiple departments
- especially legal, when the app needed best practices or guidance
- legal example 1: guidance while the App Store launch was stuck on FIFA / World Cup trademark rejections (see nb-app-store)
- legal example 2: stripped live chat out of the app because the team did not have the monitoring tools for it yet
- what legal specifically advised, and his exact part in each decision, are not recorded; do not invent them
approved:
- default: Worked across multiple departments in a startup-style team, especially legal when the app needed best-practice guidance.

## nb-dramabreak-ads

tags: mobile, ads
facts:
- minority contributor on a mature codebase: 43 of 565 iOS commits (7.6%), 13 of 1,049 backend
- 20 PRs, 19 merged; 20/20 targeted the correct base branch
- rewarded/interstitial unlock, per-drama `iaa`/`iap`/`iaap` contract (default `iap`)
- promo-code redemption with atomic `max_uses`
- MSP dummy bid tokens until `bidLoaderProvider` registered — verified with mitmproxy
- invalid `Package.resolved` for 6 weeks; −3 lines unblocked SPM for the team
- black screen after rewarded ads: AVPlayer resource contention
- notification-driven rewarded-ad preload removed ~10 s cold-auction wait
- native feed ads stayed on MSP after the MAX migration
- ran an A/B test: showed users different menu options and read click-through rate in Amplitude on DramaBreak (winner, lift, and sample size not recorded)
approved:
- default: On DramaBreak, helped migrate ads to AppLovin MAX and traced a black screen after rewarded ads to a video-player resource conflict.

## nb-dramabreak-stripe

tags: backend, mobile
facts:
- Stripe web checkout shipped (backend +389, iOS +194)
- signature-verified webhook as only trusted fulfillment; idempotent with 60s stale-pending reclaim; US-gated
approved:
- default: Shipped Stripe web checkout with verified webhooks, built so a repeated payment event cannot fulfill the same order twice.

## nb-jira-process

tags: leadership
facts:
- built the SPR Jira board unprompted when asked for "a running list"; it became the canonical backlog
- 145 issues on the board; 75 reported / 46 assigned / 56 closed
- SPR-13 / SPR-15: he closed both himself in a June tidy-up, then reopened on 2026-08-05 with line-level evidence that the security fixes were absent
- 34–35 contract-first API wire specs; ~10,180 lines of documentation he authored
- onboarded the team's second engineer (Khalil Ibrahim) end to end
approved:
- default: Set up the team's Jira backlog unprompted, wrote API specs before implementation, and onboarded the second engineer.
- audit: Checked two closed security tickets against the code, found the fixes missing, and reopened them with evidence.

## nb-coaching-marketplace

tags: fullstack
facts:
- coaching marketplace built for SportsBreak: profiles, reviews, booking; ~5,500 lines across both repos
- flag-disabled for App Store submission and never turned back on
- verified no deep link or notification could open a coaching screen behind the flag
approved:
- default: Built a coaching marketplace with profiles, reviews, and booking across the iOS app and backend, kept behind a feature flag and not released.
