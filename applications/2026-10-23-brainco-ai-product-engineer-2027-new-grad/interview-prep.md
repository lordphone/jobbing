# First-round prep — Brain Co. AI Product Engineer, 2027 New Grad

**Fri Nov 20, 1:00–1:20 PM PT, Google Meet (meet.google.com/mkc-oryu-hez), with Anjelica Ambrosini, Technical Recruiter.** Her email also says a separate invite with a Zoom link is coming. Check which link the calendar invite has.

20 minutes with a recruiter. Expect roughly: 2 min intro, 3–4 min tell me about yourself, 3–4 min why Brain Co. / why this role, maybe one project question, 3 min logistics, 4–5 min your questions. Keep every answer under 90 seconds. She is screening for fit, communication and logistics, not technical depth, so lead with outcomes and users, and save the token counts for when she asks a follow-up.

Pick 2 questions from the list at the bottom. Ask about next steps last.

## What they care about (from the JD)

- Ship to production for real users, not demos ("every project here ships to production")
- Turn customer problems into product requirements; work directly with PMs and customers
- Evaluate AI outputs, iterate on real feedback, improve reliability
- Full stack: Python, TypeScript, React, REST APIs, SQL, cloud
- Ownership, ambiguity, moving fast
- Domain: regulated institutions (government, insurance, health, finance), where a wrong answer is costly. Atlas = their platform: customer control, secure by design, not locked into one model.

## Tell me about yourself (~60–90 s)

- CMU M.S. in Software Engineering, graduating May 2027. Before that, CS + CE at UW–Madison.
- This summer, AI Engineer Intern at NewsBreak on SportsBreak, a small team building a sports app 0→1. Sole backend author and primary iOS engineer. Shipped to the App Store, ~6,000 installs.
- Built the LLM features end to end: a search agent with citations, a personalized breaking-news alert pipeline, a morning digest that ~81% of users viewed.
- Before that: led an 8-intern team at Haddee shipping a React / FastAPI web app, and was sole engineer at ZenAI, an LLM mock-interview startup where I iterated with clients until three companies signed contracts.
- Bridge: what I like most is the part after the model works — measuring it on real traffic and making it reliable enough to trust. That's why Brain Co.

## Company research (brain.co, read 2026-11-20)

Every page on brain.co (45 pages incl. 19 blog posts) plus outside press. Their old domain braincompany.ai redirects there.

**Basics**
- Founded 2024. Origin: Jared Kushner and Elad Gil, Feb 2024. Eric Wu (ex-Opendoor) is co-founder and chairman. Co-founders Dan Ashton, Mircea Pasoi, Revant Kapoor. **Dan Ashton is CEO** (named so in the Oct and Nov 2026 press releases).
- $30M Series A, Sept 2025, led by Elad Gil and Affinity Partners. Angels include Karpathy, Patrick Collison, Ali Ghodsi, Brian Armstrong. Later rounds are rumored but unconfirmed. Don't cite a valuation.
- ~40 engineers mid-2026 per an intern's blog; hackathon post says they're "entering scaling mode." SF office near Oracle Park. Also NY, London, Abu Dhabi, Doha, Dubai.
- Press coverage leans on the Kushner / Gulf-investor angle. **Don't bring it up.** If she does, stay neutral and steer back to the work.

**What they sell (site restructured Nov 18)**
- Verticals in the nav: Government, Insurance (incl. health plans), Finance, Enterprise.
- Software: **Product Packs** (prebuilt industry workflows = software + domain models + rule libraries + tests), **Mission Control** (track quality vs. experts, cost per task, human review, model routing), **Knowledge Brain** (organization's documents, rules and expert-approved corrections), all on **Atlas** (Knowledge Builder, Decision Engine with findings linked to evidence, deployment platform with App builder + agent runtime, per-task model router).
- Pitch: first workflows live in weeks. Enterprise page: 3 days to prototype, 3 weeks live on real data, 3 months to full production.
- Customers named: **Tishman Speyer** (Nov 11, investor reporting across assets and funds), **Knighthead Life** (Oct 1, annuity new-business transfers and in-force servicing), Humain partnership (Sept 2026, Saudi). Earlier press: Sotheby's, Warburg Pincus. Microsoft Ignite 2026 booth + Microsoft Marketplace listing.
- Case-study numbers on their pages: state agency 30%+ less time per benefits application review, AI caught 100% of known issues vs. 50–75% manually; P&C claim next-step decision 6 h → 30 min; annuity intake-to-issue 27 → 8 days (7 docs vs. 36 rules); growth-equity fund LP reports two weeks → under 30 min.

**How engineers work (from their blog)**
- **"AI product engineer" is a title on their deployed team.** "Deployed at Brain Co." (two engineers): roughly 70% engineering, 20% client management, 10% other. Sample week: build a PoC, fly onsite to unblock a data request, then tune a model. Scoping sessions and user shadowing. Expect travel.
- **Agent-heavy engineering** (Nov 18 post): Linear ticket → background agent writes the PR. PR Babysitter fixes CI, Macroscope reviews, Validation Agent tests, Smokey investigates incidents (read-only). Claude Code + Codex in remote sandboxes. ~4,000 auto-approved PRs/month in one repo, but security, migrations and architecture stay human. Design post: "coding agents now build most of our interfaces alongside forward-deployed engineers."
- **Deterministic beats agentic when rules are fixed** (care-gap post): agent loop 36% → 62% F1. Deterministic extract → normalize → one LLM call hit 94.5% F1, 28 → 3 min. Agents kept for open-ended work.
- **"Build the context, then call the agent"** (MCP post): table-of-contents tools + planner/writer split took accuracy 64% → 91%.
- **Explainability for regulated work**: LLM-generated IF-THEN rule engines evaluated against expert rules. Bayesian confidence scores decide what goes straight through vs. to a human ("staged autonomy," permitting).
- **"Nobody Wrote Down the User"**: read a 200-page RFP for the real users, sequence work by how costly a wrong guess is, hand off decision rationale and evals. "We're not a dev shop."
- Culture words: Ownership ("everyone ships"), Speed, Proximity ("learn the work from the inside"), Impact. Intern shipped to production on day one.

**Where your work lines up (use these, don't recite them)**
| Their idea | Your story |
|---|---|
| Deterministic pipeline beats a free-roaming agent | Search API: deterministic RAG on the first question, capped agent only on follow-ups. Entity resolution done deterministically after measuring embeddings, 20/20 queries |
| Evaluate against experts, staged autonomy, human review | Alert pipeline: hand-graded, categorical gate, 11 days of production shadow before it sent anything, 34% → 4% |
| Agents write the code, humans review | You directed and reviewed coding agents at NewsBreak. Agent-cache story: tests passed, cache never hit, 78× smaller after fix |
| Find the user, iterate with the customer | ZenAI: worked with recruiters on scoring, iterated until three companies signed |
| Ownership, everyone ships | Sole backend author, first commit → 89 endpoints, shipped to the App Store |

## Why Brain Co.

- Their whole approach is AI that has to be right before it's trusted: evaluate against experts, keep humans on consequential decisions, automate in stages. That's the part I enjoyed most at NewsBreak, where my alert pipeline ran 11 days in production shadow before it sent a single push.
- I read the post on deterministic pipelines vs. agents and it matched what I ended up doing on search: fixed RAG first, a capped agent only on follow-ups. I like that the team picks the architecture by the problem.
- The AI Product Engineer role is the full loop: sit with the customer, build, evaluate, ship. At ZenAI I did the customer half; at NewsBreak the production half. I want both, and I like that it ships to real institutions, not demos.
- Don't claim you use their product.

## Stories to have ready (pick by question)

| They ask | Lead with | Key numbers |
|---|---|---|
| Project you're proud of / walk me through | `nb-llm-pipeline` + `retired-detector` | detector deleted after 19 h (stories 15 h old, 20/26 alerts >6 h stale); rebuilt as LLM scoring + categorical gate; 11 days shadow; filler 34% → 4% |
| Evaluating AI outputs | `nb-llm-pipeline` (hand-graded; filler and real news both scored 89–90 → added happened / speculative / no-event gate) | 34% → 4% |
| Integrating AI into a real system | `nb-agentic-search` | RAG on turn 1, capped tool agent on follow-ups (≤3 hops, ≤4 calls/hop, 45 s), server-resolved citations, 20/20 logged queries that returned nothing before |
| Reliability / debugging | `nb-llm-failure` | another team's pipeline, 65% failure rate; Langfuse showed unbounded reasoning hitting 16,384 tokens; sized a 2,048-token cap that truncates 0% of successes |
| Customers / requirements | `za-demos-contracts` | demos, fast iteration with clients and recruiters; three 200–500-person companies signed |
| Ownership / ambiguity | `nb-ownership` + `nb-fastapi-backend` | sole full-time engineer for ~3 weeks; first commit → 89 endpoints, 7 CronJobs on EKS, ~1,450 tests in CI |
| Working with AI tools | `agent-cache` | agent-written cache keyed per user, hit rate zero; re-keyed on content, 78× smaller, 9.0 → 0.89 ms |
| Mistake | `retired-detector` | net −882 lines, 2 days after writing it |

## Gaps to fill before the call

These are the follow-ups most likely to land where the inventory has no answer. Think through them out loud once:

- Conflict / disagreement with a teammate or manager — no story yet. If asked, the closest is `nb-jira-process` (reopened two closed security tickets with evidence) — only use it if you can say who was involved and how it went.
- retired-detector: why corroboration seemed right at first, and whether anyone pushed back on deleting it.
- agent-cache: why tests didn't catch it, how you noticed memory climbing.
- What you'd do in your first months at Brain Co. — keep it to "learn one customer's workflow deeply, ship something small to production fast."

## Logistics (if asked)

- Graduation: M.S., May 2027. Earliest start May 15, 2027.
- Work authorization: Canadian citizen on F-1; can work on OPT or TN. Sponsorship: No (OPT / TN).
- Location: hybrid SF Bay Area is fine — already in Mountain View. Willing to relocate.
- Eligibility line says bachelor's Spring 2027; the "Thrive if" line says bachelor's or master's. If it comes up, you finish an M.S. in May 2027.
- Salary: no range posted. Ask for their range first; don't name a number.

## Questions to ask them

Best two for a recruiter:
- Is the new-grad AI Product Engineer on the deployed team the blog describes? How much travel or onsite time should I expect?
- How are new grads placed: one vertical or pod, or rotating? Is there a mentor setup like the intern post described?

If there's time:
- The Nov 18 post says agents write a lot of the code. What do you look for in an engineer when agents do the typing?
- What does a strong first six months look like for a new grad?
- What are the next steps, and who would I meet?

Logistics she may raise: the role is SF, but they have offices in NY, London and the Gulf. You're willing to relocate and travel.
