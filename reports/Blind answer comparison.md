# Blind comparison

For each question, pick A or B. Which one followed the writing rules is randomized per question and hidden.

## 1. Tell me about yourself.

### A

```text
I'm a Software Engineering master's student at CMU, graduating in May 2027 with a 4.0 GPA. This summer I was at NewsBreak, where I was the sole backend author and primary iOS engineer on SportsBreak, a sports app that reached about 6,000 installs and 1,119 peak daily users. I built its FastAPI and MongoDB backend from the first commit to 89 endpoints on AWS EKS, and an LLM breaking-news alert pipeline that ran in production shadow for 11 days. Then it went live. Before that I was the only engineer on an LLM mock-interview app at ZenAI, and I led an 8-intern team that shipped an MVP on GCP App Engine at Haddee Education. On the side I'm building codingplans, a site that tests LLM coding plans I paid for myself (Z.AI and Kimi among them) to show which providers nerfed caching or heavily quantized their models.
```

### B

```text
I'm a backend-leaning software engineer finishing an M.S. in Software Engineering at Carnegie Mellon (4.0 GPA, May 2027), after a B.S. in Computer Science and Computer Engineering at UW–Madison.

This summer I was a software engineering intern on NewsBreak's venture team in Mountain View, which builds new products. I spent most of it on SportsBreak, a sports news app. I opened the backend repo with its first commit and was its sole author. I grew it into a FastAPI and MongoDB service with 89 endpoints and 7 Kubernetes CronJobs on AWS EKS, backed by about 1,450 offline tests that gate every merge in CI. I was also the primary iOS engineer, and the app reached about 6,000 installs and 1,119 peak daily active users.

The work I liked most was LLM systems on that backend. I built a personalized breaking-news alert pipeline, ran it in shadow mode on production traffic for 11 days, and shipped it with filler alerts cut from 34% to 4%. I also built the app's search answer API: deterministic RAG on the first question, a capped tool-calling agent on follow-ups, and citations the server resolves so the model cannot make up a URL.

Before that I led an 8-intern team that took a React, Next.js, FastAPI and Supabase web app from 0 to 1 at Haddee Education, and I was the sole engineer on an LLM mock-interview app at ZenAI, a MiraclePlus (formerly YC China) F23 startup, where three 200–500-person companies signed contracts. At CMU I also did research in the Control & Learning Group, mapping natural-language instructions to formal safety specs with multi-turn LLMs.

I'm looking for a backend role where I own services end to end and the product depends on retrieval and LLMs being correct at scale.
```

## 2. Why do you want to work at Perplexity?

### A

```text
Perplexity is what finally broke my habit of Googling. This summer at NewsBreak I built a small version of the same thing: one SSE endpoint that answers sports questions from our article index, with citations the server resolves by index so the model can't write its own URL. Retrieval was the hard part. A raw question like "how did the dodgers do last night" pulled in WNBA and Godzilla articles until I had the entity resolver rewrite it into catalog names like "Los Angeles Dodgers." Mine streamed its first token in 0.85s and served 187 search users, so I've only seen this problem at small scale.
```

### B

```text
Perplexity is the product I actually use. It replaced my habit of Googling, so I already rely on it for the thing it promises: an answer I can trust because I can see where it came from.

I've also built a small version of that problem and learned how hard it is. At NewsBreak I shipped the search answer API for SportsBreak, one streaming SSE endpoint with two modes. The first question runs deterministic RAG, where code plans the retrieval and the model gets no tools. Follow-ups run a bounded agent with five whitelisted tools, at most three hops and 45 seconds. Retrieval underneath is hybrid (substring, Mongo text search and bge vector search, fused with RRF), and any leg that fails degrades to the ones that survive. Citations are resolved on the server: the model only emits an index, so it cannot author a URL.

The lessons I took from it are the ones that matter at Perplexity's scale. Retrieval quality usually decides answer quality. Raw "how did the dodgers do last night" pulled in WNBA and Godzilla noise until I made an entity resolver the query rewriter, and that took real logged queries that used to return nothing to 20 out of 20 correct. A manual grounding spot-check still found 23 problems, which told me evaluation and grounding never stop being work.

I want to spend my first years on exactly that backend, retrieval, ranking, citations and agent loops, for a product that millions of people use the way I do.
```

## 3. Describe your most complex project.

### A

```text
The most complex thing I've built is the personalized breaking-news alert pipeline for SportsBreak at NewsBreak. It's a Python Kubernetes CronJob that embeds and scores each article as it arrives (bge embeddings, DeepSeek-V4-Flash), compares the score to that topic's rolling 7-day distribution, drops same-story duplicates with a second LLM call, and pushes the rest to followers through APNs. The hardest problem was that the score couldn't tell news from filler. When I hand-graded alerts, items where nothing happened scored a median 89 and confirmed events scored 90. I tried a rule that treated multi-event articles as roundups. It caught 91% of filler, but it also killed the day's two highest-reach real alerts (218 and 123 devices) to remove about 40 devices of filler, so I dropped it. I added a categorical happened / speculative / no_event label to the scoring call and gated on that instead. After 11 days of shadow review on 4,100+ decision rows, it went live and filler fell from 34% to 4% of alerts. The gate also blocks 13% of good alerts.
```

### B

```text
The most complex system I've built is the personalized breaking-news alert pipeline for SportsBreak at NewsBreak, which I designed and shipped as a Kubernetes CronJob on our FastAPI backend.

Each run goes ingest → embed → LLM-score → select → LLM same-story dedupe → APNs, about two minutes from ingest to decision.

- Embed: every article gets a bge-base-en-v1.5 embedding, and cosine similarity shortlists near-duplicates against what that user saw in the last 3 days.
- Score: DeepSeek-V4-Flash scores each article once on arrival at temperature 0, with a categorical label (happened, speculative, no_event) plus a 0–100 importance score. The model never sees the topic or the season, so it cannot favor a sport.
- Select: an article fires only if it clears a percentile of that topic's rolling 7-day score distribution, plus an absolute floor so a quiet topic cannot promote its least-bad item. The bar drops from the 98th to the 90th percentile if a user has been quiet for 20 hours.
- Dedupe: above cosine 0.84 is the same story, below 0.70 is different, and anything in between gets one LLM call per pair, so a user is not notified twice about one event.
- Limits: 2 alerts a day and 1 per topic per user, quiet hours that drop alerts rather than defer them, and a trending path for users who follow nothing.
- Every item writes a decision-log row saying why it fired or did not (sent, below_bar, not_event, no_audience, all_suppressed).

The hard part was calibration, not plumbing. I ran it in shadow mode on production traffic for 11 days of formal reviews, over 4,100+ decision rows. Hand-grading showed that nothing-happened stories scored a median 89 against 90 for confirmed events, so the importance score alone could not separate them. That is why I added the categorical gate. I also rejected a "multi-event means roundup" rule that caught 91% of filler, because it would have killed that day's two highest-reach real alerts (218 and 123 devices) to remove about 40 devices of filler.

Then I flipped dry run off and it went live. Filler fell from 34% to 4% by count and from 29% to 3% device-weighted, at a median 1.8 sends per day, and the 2-per-day cap held over 11,745 user-days with zero violations.
```

## 4. Tell us about the hardest bug you've debugged.

### A

```text
At NewsBreak I helped debug another team's LLM pipeline, nbot-curator-server, which was failing about 65% of its runs. In its Redis streams, one stalled read_article call killed the whole asyncio.gather batch it was in. Langfuse traces showed the stalls: reasoning was enabled with no max_tokens, so some calls looped until they hit 16,384 tokens, and one trace ran 701 seconds and returned empty JSON. Successful reads topped out at 1,197 tokens, so I sized a 2048-token cap that would have truncated none of them. To check the theory, I modeled it as a binomial. It predicted a 49 to 66% run-failure rate against the 65% we saw. I also raised a timeout, but I labeled that a band-aid in the PR body and wrote down ahead of time the test that would prove my theory wrong. I left before anyone confirmed the failure rate dropped after the deploy.
```

### B

```text
At NewsBreak I helped debug another team's LLM pipeline (nbot-curator-server, a 1,661-commit repo) that was failing about 65% of its runs.

The first clue was in the code, not the logs. An earlier outage had been a DeepInfra HTTP 402 from a $0 balance, swallowed by a bare except, so failures in this pipeline could be silent. I also found that in Redis Streams one read_article stall could kill a whole asyncio.gather batch, so a single slow call took its batch with it.

To find why calls stalled, I went to the Langfuse traces. The model was running with enable_thinking and no max_tokens, so some reasoning loops never ended and ran until they hit 16,384 tokens. One trace took 701 seconds, used 16,384 tokens, and returned empty JSON. Successful reads were much smaller: p50 684, p95 1,197, max 1,197 tokens.

I sized a 2048-token cap against those numbers, which truncates 0% of the observed successes, and scoped it to the failing call path. Before trusting the story I checked that it explained the number: a binomial model of runaway calls predicted a 49–66% run-failure rate against the observed 65%. I also found that a Helm environment variable was shadowing the code default, so changing the code alone would not have changed production. Where I raised a timeout, I labeled it a band-aid in the PR body and wrote down a falsification test in advance.

I want to be straight about the ending: I left before the follow-up, so I don't have a post-deploy confirmation that the failure rate dropped. What made it hard was that nothing was obviously broken. The failures were silent, split across layers (model config, batching, deploy config), and I only got to a cause I trusted by measuring the token distribution and checking that it predicted the failure rate.
```

## 5. Tell us about a time you were wrong.

### A

```text
At NewsBreak I designed the first breaking-news detector for SportsBreak push alerts, and the idea behind it was wrong.

My detector used corroboration: if many publishers cover a story, it is probably big news. Before letting it send real alerts I ran it in shadow mode on production traffic. After 19 hours the data was clear. The pipeline itself was fast, 1.8 minutes median, but the median alert came 901 minutes (15 hours) after the story's first article, because corroboration only builds up after everyone has already written about it. 20 of the 26 would-be alerts were more than 6 hours old, and the most corroborated item, with 5 publishers, was filler about a UFC card.

So I deleted it: the detector, its 1,003-line calibration harness and its tests, 2 days and 1 hour after I wrote them, for net −882 lines. I kept corroboration as offline ground truth, because it is useless at the moment a story breaks but useful 15 hours later for checking what was real.

I rebuilt it as per-article LLM scoring on arrival, gated on a percentile of each topic's rolling 7-day score distribution, ran that in shadow for 11 days, and shipped it. Filler alerts fell from 34% to 4%.

What I took from it: attach to the problem, not the code, and get an idea in front of real data as early as possible. Shadow mode is why being wrong cost two days instead of a wave of stale notifications on users' phones.
```

### B

```text
My first breaking-news detector at NewsBreak was built on corroboration: if several publishers covered a story, it was probably big. I wrote it with a 1,003-line calibration harness and tests, and ran it in production shadow before it could send anything. Nineteen hours of data proved me wrong. Our pipeline picked up articles in 1.8 minutes (p50), but by the time enough publishers covered a story it was a median 901 minutes old, and 20 of the 26 alerts it would have sent were more than six hours stale. The most-corroborated item, with 5 publishers, was UFC card filler. A better threshold couldn't fix lag that came from the design, so 2 days and 1 hour after writing it I deleted the detector along with its harness and tests, net −882 lines. I kept corroboration as offline ground truth for grading alerts later, and rebuilt the live path to have an LLM score each article on arrival.
```

## 6. What are your most relevant skills for this role?

### A

```text
Python and FastAPI are my strongest. At NewsBreak I built SportsBreak's backend from its first commit to 89 REST endpoints across 27 routers, on MongoDB through Motor with 129 Pydantic models. Its test suite grew from 25 to about 1,450 tests that run fully offline in 0.17s, behind a ruff / pyright / pytest gate in GitHub Actions. I deployed it on Kubernetes (AWS EKS) with Helm and Jenkins, had it in production on day 3, and ran 7 CronJobs alongside it. I have less depth in relational databases: PostgreSQL through Supabase at ZenAI, and SQL for traffic-data analysis at China Unicom.
```

### B

```text
Building and owning backend services. At NewsBreak I opened a production FastAPI and MongoDB (Motor) service with its first commit and grew it to 89 REST endpoints across 27 routers and 7 Kubernetes CronJobs, as its sole author. I designed the data layer (129 Pydantic models, 29 repositories, 26 collections) and wrote 34 contract-first API specs for the clients.

Testing and code quality. The suite grew from 25 to about 1,450 tests that run fully offline in 0.17 seconds, against a hand-written Motor fake that reproduces a real production MongoDB failure so it cannot come back. Every merge is gated on ruff, pyright and pytest in GitHub Actions, and the code has 99.7% return-type annotation coverage.

Infrastructure and production debugging. I stood the service up on AWS EKS with Helm and Jenkins on day 3, set up Prometheus and Grafana, and diagnosed problems across layers: a DNS → TLS → admission-policy chain that blocked iOS clients on public networks, and a 5-day silent CronJob outage caused by a non-terminal ImagePullBackOff plus Forbid concurrency.

Performance. I fixed a cache that could never hit because it was keyed per user (13.2 MB each) by keying it on content, so one 10.9 MB copy is shared, and cut a 25–30 request client fan-out to one backend call.

Retrieval and LLM systems. I built a search answer API with hybrid retrieval (text, substring and bge vector search fused by RRF), deterministic RAG, a bounded tool-calling agent, SSE streaming and server-resolved citations, plus an LLM-scored alert pipeline that I calibrated in production shadow before shipping. I also diagnosed a 65% failure rate in another team's LLM pipeline through Langfuse traces.

Languages and tools: Python (asyncio, FastAPI, Pydantic), Go, Java, SQL, MongoDB, PostgreSQL, MySQL, Redis Streams, Docker, Kubernetes, Helm, Terraform, AWS (two AWS certifications, including Solutions Architect – Associate) and GCP. Coursework at CMU includes Distributed Systems and Large Language Model Systems.
```

## 7. How do you use AI tools in your work?

### A

```text
I use Claude Code for almost everything I do on my computer. At NewsBreak I mostly directed and reviewed coding agents, and in each planning session I talk through the design with the agent, then review what it writes for clean code that will scale. An agent wrote our catalog cache, the code was clean and my tests passed, but it was keyed per user, so every user got their own 13.2 MB copy and it never hit. I re-keyed it on content so everyone shares one 10.9 MB copy. For my own job search I built a Claude Code system where Sonnet sub-agents check about 1,900 companies' job boards, and a validate.py script sends any bad research file back for a rerun.
```

### B

```text
I use AI coding tools for almost everything I do on a computer, mostly Claude Code alongside other tools, across school, work and personal projects. At NewsBreak I mostly directed and reviewed coding agents rather than typing code myself. Each piece of work starts with a planning session where I talk through the design with the agent, and I review what it writes for clean, scalable code.

That review is the job, and I learned it the hard way. An agent wrote the catalog cache for SportsBreak's main content page. The code was clean and I wrote tests for it, and it went to production. As the app grew, pod memory climbed toward its 512 MiB limit. The cache was keyed per user, so every user got their own 13.2 MB copy of near-identical data and the hit rate was structurally zero. At the configured 10,000-entry cap it implied about 111 GB. I re-keyed it on content so one 10.9 MB copy is shared, 78 times smaller, and switched a deep copy to a shallow one, which took home-load copy time from 9.0 ms to 0.89 ms. Since then I review agent code for its cost at real scale, not just whether it passes tests.

I also treat an AI's diagnosis as a hypothesis. During debugging, tools have more than once claimed with confidence to have found a bug's cause, then contradicted themselves a turn later after reading the log output. So I ask for evidence like logs, traces or a measurement before I act.

Outside work I build with these tools too. My job search runs on a system I built with Claude Code: agent skills and Python scripts that track 2027 new-grad hiring at about 1,900 companies, with Sonnet sub-agents that each research 20 companies and a validator that sends bad research files back for a rerun. It tailors a one-page resume per application under one rule, never invent a metric, tool, title or outcome, and it never submits a form without my explicit yes. I'm also building codingplans, a site that tests paid LLM coding plans (I bought plans from Z.AI, MiniMax and Kimi) on KV caching, long context and needle-in-a-haystack to show which providers nerfed caching or heavily quantized their models.
```

## 8. Tell us about a time you took ownership.

### A

```text
For about three weeks at NewsBreak, from mid-June until Khalil joined on July 1, I was the only full-time engineer on SportsBreak's iOS app and backend. Early on, when I was asked for "a running list" of work, I built the SPR Jira board, and it became the team's backlog (145 issues). In a June tidy-up I closed two security tickets, SPR-13 and SPR-15, myself. On August 5 I spot-checked both against the code. The fixes weren't there. I reopened them with line-level evidence and added a line to the team doc: "a status field is not evidence of a code change." I also onboarded Khalil end to end.
```

### B

```text
At NewsBreak my title was Engineering Intern, but I owned the SportsBreak backend from its first commit. In mid-June the other engineer rolled off, and for about three weeks I was the only full-time engineer on both the iOS app and the backend, until our next engineer joined.

The app had launched on the App Store on June 17, so things could not pause. I kept shipping on both sides, and three things I did went beyond writing code.

First, nobody owned the backlog. When I was asked for "a running list", I built a Jira board instead, and it became the team's canonical backlog, 145 issues by the end. I also wrote 34 contract-first API specs and about 10,000 lines of engineering docs, so the next engineer was not dependent on my memory. When he joined, I onboarded him end to end.

Second, I checked my own work. In June I had closed two security tickets myself during a tidy-up. In August I spot-checked them against the code, found the fixes were not there, and reopened both with line-level evidence. I wrote "a status field is not evidence of a code change" into the team doc.

Third, I closed the gaps no ticket asked for. Two tests had been red on main because Jenkins only built the image, so I added a ruff, pyright and pytest gate in GitHub Actions. And when a Live Activity CronJob had silently not run for 5 days, I traced it to a non-terminal ImagePullBackOff plus Forbid concurrency skipping every later run, and fixed it with paired job and scheduler deadlines.

By the end I had authored 344 pull requests across five repos (340 merged) and the app had reached about 6,000 installs and 1,119 peak daily active users. Ownership to me means the system keeps working, and the next person can pick it up, even when nobody is checking.
```
