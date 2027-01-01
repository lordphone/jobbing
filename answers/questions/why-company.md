# Why this company

"Why do you want to work at X?" Ground it in one real piece of his work plus what the JD says the company builds. Do not claim he uses the product unless inventory says so.

---

## Notion

- question: Why do you want to work at Notion?
- company: Notion (Software Engineer, Early Career)
- date: 2026-09-30
- story: `nb-morning-digest` (inventory/newsbreak.md)

```text
At my internship I built an LLM morning digest that about 81% of our users ended up viewing, and it taught me I like AI features most when they quietly save people time instead of showing off. Notion is putting AI right next to the work people already do there, and I want to be on the team figuring out what actually helps.
```

---

## Sierra

- question: Why are you excited to join us at Sierra?
- company: Sierra (Software Engineer, Agent (New Grad 2027))
- date: 2026-09-30
- story: `nb-agentic-search`, `nb-llm-pipeline` (inventory/newsbreak.md); `za-demos-contracts` (inventory/zenai.md)

```text
This summer I shipped an LLM search agent and a personalized news-alert pipeline to real users, and the part I enjoyed most wasn't getting the model to answer. It was everything after: building evals on real logged queries, making citations the model can't make up, and running the alert pipeline in production shadow for 11 days before it sent a single push. That loop of build, measure, tune, and ship again is what Sierra calls the Agent Development Life Cycle, and I want to do it full-time.

Sierra's agents also talk to the customers of companies like SoFi and Sutter Health, where a confident wrong answer costs real trust. That raises the bar on reliability in a way I find exciting. And I like that Agent Engineers work directly with customers. At ZenAI I demoed our product to clients and iterated on their feedback until we won contracts, and I'd love to pair that with production agent work.
```

---

## Perplexity

- question: What are the most interesting aspects of Perplexity that you're excited to work on?
- company: Perplexity (Member of Technical Staff (New Grad) - CMU 2026-2027)
- date: 2026-10-01
- story: profile.md personal (uses Perplexity instead of Googling)

```text
Perplexity changed a habit that is very hard to break for me: Googling. I think that is a very hard feat, and I'd love to improve the experience that made my life better. I think the pipeline's latency is the number one thing to optimize in this age of short attention spans, and that's what I would love to work on the most.
```

---

## LinkedIn

- question: Include a message with your application (short pitch: why this job is a top choice and why I'm a good fit)
- company: LinkedIn (AI Engineer)
- date: 2026-10-02
- story: `nb-llm-pipeline`, `nb-agentic-search`, `nb-llm-failure`, `nb-dramabreak-ads` (A/B test) (inventory/newsbreak.md)

```text
This summer I built a couple of LLM-backed systems that I'm really proud of, from the first design and hand-grading outputs to putting them in production. That's the part of the job I enjoyed the most, and I'd love to do it at LinkedIn's scale.
```

---

## Harvey

- question: Why are you interested in working at Harvey?
- company: Harvey (Software Engineer, New Grad (2027))
- date: 2026-10-05
- story: `nb-agentic-search` (server-resolved citations) (inventory/newsbreak.md)

```text
This summer I built an LLM search feature, and the part I cared about most was making sure every answer pointed to a real source. I think that matters even more in legal work, where a wrong citation can actually hurt someone. That's the kind of problem I'd love to work on, and Harvey is working on it every day.
```

---

## Fireworks AI

- question: Why are you interested in Fireworks AI?
- company: Fireworks AI (Member of Technical Staff, New Grad (BS/MS))
- date: 2026-10-05
- story: `pj-codingplans` (inventory/projects.md); `nb-llm-pipeline`, `nb-agentic-search` (DeepSeek over DeepInfra) (inventory/newsbreak.md)

```text
On the side, I've been buying LLM coding plans out of pocket from Z.AI, MiniMax, and Kimi and testing them on KV caching, long context, and needle-in-a-haystack to see which providers quietly nerfed caching or heavily quantized their models to save money. That taught me how much of a model's real quality comes down to how it's served, not just the weights. Fireworks' whole job is serving open models fast and well at scale, and that's the problem I want to work on. This summer I also shipped production LLM features on DeepSeek through an inference API, so I've felt the latency and reliability side as a customer too.
```

---

## Palo Alto Networks

- question: Why are you interested in this role with Palo Alto Networks?
- company: Palo Alto Networks (Staff Software Engineer (Masters))
- date: 2026-11-06
- story: `nb-third-party-proxy`, `nb-jira-process` (audit) (inventory/newsbreak.md); profile.md personal (directs and reviews AI coding agents)

```text
This summer at NewsBreak I built production LLM features, mostly by directing and reviewing AI coding agents, and the moments that stuck with me were about security. I moved nine third-party integrations server-side so our iOS app shipped with zero API credentials. Later I went back and checked two security tickets I had closed against the actual code, found the fixes weren't there, and reopened them with evidence. AI lets teams ship much faster, and that experience convinced me verification has to keep up. Palo Alto Networks puts AI at the center of how it defends systems, and I want to work where building with AI and getting security right are the same job.
```

---

## Pika

- question: What excites you about Pika?
- company: Pika (Applied AI Engineer, Creative Experiences)
- date: 2026-11-10
- story: `nb-ownership`, `nb-morning-digest`, `nb-retired-detector` (inventory/newsbreak.md)

```text
What excites me about Pika is that the job is turning brand-new models into something people actually want to try and share. This summer at NewsBreak I was on a small venture team building SportsBreak from 0 to 1, and the part I loved most was the loop of shipping something quickly, seeing how real users reacted, and deciding what to keep. Our LLM morning digest ended up being viewed by about 81% of our users, while a news detector I wrote got deleted two days later once production data showed it was 15 hours too slow. I'd love to run that same loop with image, video and audio models at Pika, where people can see the result right away and pass it along.
```

---

## Base Power

- question: Tell us why you're a good fit for this position.
- company: Base Power (Software Engineer, Backend - Factory Software)
- date: 2026-11-11
- author: Claude (written by a form agent during the 2026-11-10 batch; he has not reviewed it)
- story: `nb-fastapi-backend`, `nb-eks-standup`, `nb-cronjob-outage`, `nb-manual-broadcast` (inventory/newsbreak.md); `za-demos-contracts` (inventory/zenai.md); profile.md personal (directs and reviews AI coding agents)

```text
I like building software for people whose job isn't software, and I'm used to owning a system from the API down to the infrastructure it runs on. This summer at NewsBreak I was the only backend author on SportsBreak, so I built the FastAPI service from its first commit to 89 endpoints, had it running on production Kubernetes by day 3, and kept it running. When a scheduled job silently stopped for 5 days, I traced it to a stuck image pull and fixed the mechanism with paired deadlines so it couldn't fail that way again.

I also built a manual broadcast tool we used live during the World Cup, and our goal notifications reached phones a minute before FOX showed the goal. Before that, at ZenAI, I worked with recruiters so our AI scoring categories matched how they actually hire, and kept iterating from user testing until three companies signed contracts. That's the part of the job I enjoy most: turning how someone really works into a tool they trust.

I also build fast with AI. At NewsBreak I mostly directed and reviewed coding agents, talking through the design with them and reviewing for clean, scalable code, which is how I kept up as the only backend author. Replacing legacy ERP workflows with tools that warehouse, supply and manufacturing teams actually want to use is exactly the kind of messy, real-world problem I'd love to own at Base.
```

---

## Mirantis

- question: Message to the Hiring Team (Let the company know about your interest working there)
- company: Mirantis (Software Development Engineer)
- date: 2026-11-11
- author: Claude (written by a form agent during the 2026-11-10 batch; he has not reviewed it)
- story: `nb-agentic-search`, `nb-llm-pipeline`, `nb-observability`, `nb-eks-standup` (inventory/newsbreak.md)

```text
Hi Mirantis team,

This role lines up closely with what I did as an AI Engineer Intern at NewsBreak this summer. I built a bounded tool-calling agent behind an LLM search API, calibrated an LLM alert pipeline in an 11-day production shadow on 4,100+ logged decisions (alerts on non-events went from 34% to 4%), and set up Prometheus metrics and Grafana dashboards for our backend on EKS. I also stood up that service on production Kubernetes with Helm and Jenkins, so shipping tools that other teams depend on is familiar ground for me.

What draws me to this team is building AI tooling that tests and monitors a real platform, where every change to a model or prompt has to be backed by measured results. I'm finishing my M.S. in Software Engineering at Carnegie Mellon in May 2027 and would love to talk.

Thanks,
Lordphone
```

---

## Ande

- question: Why Ande?
- company: Ande (Software Engineer, AI, Early Career)
- date: 2026-11-11
- author: Claude (written by a form agent during the 2026-11-10 batch; he has not reviewed it)
- story: `nb-llm-pipeline`, `nb-agentic-search` (inventory/newsbreak.md)

```text
Ande's agent books real things with real money, so a confident wrong move costs a lot more than a bad chat reply, and that's the kind of agent work I want to do. This summer at NewsBreak I ran an LLM alert pipeline in production shadow for 11 days before it sent a single push, and I built a search agent with capped tool calls and citations the model can't make up. Ande's shadow-to-live rollouts and the proposals a booker confirms before anything happens come from the same instinct, and I'd love to build on that for an agent people trust with their client dinners.
```

---

## Deepgram

- question: What excites you about Deepgram?
- company: Deepgram (Software Engineer - Applied AI)
- date: 2026-11-11
- author: Claude (written by a form agent during the 2026-11-10 batch; he has not reviewed it)
- story: `pj-jobbing`, `nb-llm-pipeline`

```text
What excites me most is how Deepgram talks about working with AI: build your own workflows and agents, and own everything they produce. That's already how I work. My job search runs on a system I built with Claude Code, where sub-agents track new-grad hiring at about 1,900 companies and a validator script checks every agent's output and sends failures back for a rerun. I trust the agents more because I built the checks around them.

The Applied AI team's work also looks a lot like the part of my internship I enjoyed most. At NewsBreak I built an LLM breaking-news alert pipeline and ran it silently on production traffic for 11 days before it sent a single push. Hand-grading those alerts, I found the model scored fluff about the same as real news, so I added a step that just asks whether something actually happened, and filler dropped from 34% to 4%. Scoring agents, running experiments that show whether a change actually helps customers, and getting fixes into production on voice agents real people talk to is exactly what I want to do next.
```

---

## FlexAI

- question: What interests you about working at FlexAI?
- company: FlexAI (Software Engineer, New Grad)
- date: 2026-11-11
- author: him
- story: `pj-codingplans` (inventory/projects.md)

```text
Ever since becoming a heavy LLM user alongside multiple AI-powered tools, I've been battling with the tradeoff between cost, speed, and reliability. I've also been fascinated by how providers are able to provide these services at a low cost, which is something I always imagined I would work on, and it's exactly what FlexAI is building. Back when I was on the lookout for a token plan for my coding tasks, I even bought coding plans from Z.AI, MiniMax, and Kimi out of pocket and tested their caching and long context to see which providers were cutting corners.
```

---

- question: Why Hedge, and why is this the right role for you right now?
- company: Hedge (Software Engineer, New Grad)
- date: 2026-12-20
- author: Claude (he asked for "chill slightly quirky"; not yet reviewed)
- story: inventory `nb-llm-pipeline`

```text
Your example about a broker fixing a detail in a follow-up email is pretty much the problem I spent last summer on, just with sports news instead of insurance. At NewsBreak I built the pipeline that decides whether a story is worth a push notification, and every decision left a row saying why it fired or why it didn't. When someone asked why they got an alert, or why they didn't, I could point at the exact reason. I don't know insurance yet, but your posting says I can learn it there, so I'm taking you at your word. I graduate in May 2027, which lines up nicely with a new grad role.
```

---

- question: Cover letter
- company: Senseye (AI Engineer)
- date: 2026-12-20
- author: Claude (not yet reviewed)
- story: inventory `pj-my-av`, `nb-retired-detector`, `nb-llm-pipeline`

```text
Hi Senseye team,

Your models learn from video, and the ML project I've put the most time into is a video model. I built a PyTorch CNN-GRU that predicts steering angle and speed from 20 frames of driving footage. Most of the work was the data pipeline: 33 hours of Comma2k19, temporal windowing and frame processing, then training on a local GPU and on Vertex AI, with streaming inference at the end.

Your posting asks for negative results to get written up, which I've done in production. At NewsBreak my first breaking-news detector counted how many publishers covered a story. After 19 hours of shadow data it turned out to be about 15 hours too slow to ever be useful, so I deleted it two days after writing it and kept the idea only as an offline check.

What replaced it was an LLM scoring pipeline. When I hand-graded its alerts, stories where nothing happened scored 89 and real events scored 90, so I added a step that asks the model whether the event actually happened. After 11 days in shadow on production traffic, filler dropped from 34% of alerts to 4%, and then it went live.

I'm finishing my M.S. in Software Engineering at Carnegie Mellon in May 2027.

Lordphone Wen
```

---

- question: What specifically about Monogram caught your attention?
- company: Monogram (Software Engineer, Agent Capabilities)
- date: 2026-12-20
- author: Claude (written by a form agent during the 2026-12-20 batch; he has not reviewed it)
- story: inventory `pj-jobbing`, `nb-morning-digest`

```text
I already let an agent run a part of my daily life. My job search runs on a system I built with Claude Code: sub-agents track new-grad hiring at about 1,900 companies, a script checks every result and sends bad ones back for a rerun, and it fills in application forms in the browser, this one included. It isn't allowed to type passwords or solve CAPTCHAs, so it stops and hands those to me. Monogram is building that kind of agent for everyone's daily life, and figuring out what an agent should do on its own and when it should ask is the part I want to work on. The "thinks ahead for you" line also caught my eye, since at NewsBreak I shipped a personalized LLM morning digest that about 81% of our users ended up viewing.
```

---

- question: Why are you interested in joining InstaLily?
- company: InstaLILY (Software Engineer I, General - Toronto)
- date: 2026-12-20
- author: Claude (written by a form agent during the 2026-12-20 batch; he has not reviewed it)
- story: inventory `za-demos-contracts`, `nb-llm-pipeline`

```text
InstaLILY's engineers work directly with the customers whose work the software changes, inside companies like distributors and equipment rental firms, and that's the setup where I've done my best work. At ZenAI I was the only engineer on an LLM mock-interview app. I demoed it to clients and recruiters and kept changing the AI scoring until it matched how they actually hire, and three companies with 200 to 500 employees signed contracts. I also like that Lily stays after the software ships and keeps it working. At NewsBreak I ran my LLM alert pipeline on real production traffic for 11 days before it sent a single notification, and once it was live it cut low-value alerts from 34% to 4%.
```

---

- question: Why Goaly
- company: Goaly (AI Infra Engineer -- Early Career)
- date: 2026-12-20
- author: Claude (written by a form agent during the 2026-12-20 batch; he has not reviewed it)
- story: inventory `nb-llm-failure` (inventory/newsbreak.md); CMU coursework (inventory/education.md)

```text
Your posting says a slow training job could come from anywhere in the stack, and the part of my internship I liked most was exactly that kind of hunt. At NewsBreak I helped debug another team's LLM pipeline where about 65% of runs failed. The Langfuse traces showed the model stuck in a reasoning loop with no token limit, so a run would go all the way to 16,384 tokens and come back with empty JSON. I sized a 2,048-token cap from the lengths of the successful reads, and a simple binomial model predicted 49 to 66% failures against the 65% we actually saw. I haven't written GPU kernels or worked on distributed training. I've taken Distributed Systems and Large Language Model Systems at CMU, and I want to learn the rest on real training and rollout workloads.
```

---

- question: Why do you want to work at Gauntlet?
- company: Gauntlet (Software Engineer (Early Career))
- date: 2026-12-20
- author: Claude (written by a form agent during the 2026-12-20 batch; he has not reviewed it)
- story: inventory `nb-llm-pipeline`, `nb-cronjob-outage` (inventory/newsbreak.md); `pj-jobbing` (inventory/projects.md). No crypto / DeFi in inventory, so the answer says so.

```text
Gauntlet runs systems that manage real client money in markets that never close, and the part of my internship I liked most was keeping a production system honest. At NewsBreak I ran my LLM alert pipeline on live traffic for 11 days before it sent a single notification. When one of my scheduled jobs silently stopped for 5 days, I traced it to an image pull that never failed outright and added deadlines so it couldn't hang that way again. I'll be upfront that I haven't built anything onchain, so crypto and DeFi would be new to me and I'd be learning that side on the job. I do already build the way your posting describes. My job search runs on a system I built with Claude Code, where sub-agents research about 1,900 companies and a script checks every result and sends bad ones back for a rerun, because I don't trust agent output I haven't checked.
```

---

- question: Why Anthropic? (Why do you want to work at Anthropic?)
- company: Anthropic (Associate Applied AI, Rotational Program)
- date: 2026-12-21
- author: him, edited by Claude (first paragraph is his, unchanged; Claude wrote the last paragraph and he kept it)
- story: none

```text
As a heavy AI user, LLMs have transformed my life in almost every aspect, whether I'm on my computer (Heavily every day) or even in social situations. While I genuinely use it as much as I can for my personal gain, optimizing aspects of my life here and there. However, with the recent release of skydive, I am as equally impressed by how magical it feels, and scared shitless with all the possibilities this tool enables people to do harm, especially if replicated with open source models with broken guardrails.

That's why I want to work at Anthropic. AI is already this useful and this easy to trust too much, and I want to help people build with it and still catch what it gets wrong.
```

---

- question: What is your dream brand to work with?
- company: Nectar Social (Member of Technical Staff, Early Career (Summer 2027))
- date: 2026-12-27
- author: Claude (written by a form agent during the 2026-12-27 batch; he has not reviewed it)
- story: profile.md personal (uses Perplexity instead of Googling); `nb-agentic-search` (inventory/newsbreak.md)

```text
Perplexity. It replaced Googling for me, and that was a hard habit to break. At NewsBreak I built an LLM search feature for a sports app that answers questions and cites its sources, so I'd like to see what people say about Perplexity's answers on social and help the team reply to them.
```

---

- question: In a few sentences, please tell us why you are interested in this Software Engineer position at IXL.
- company: IXL Learning (Software Engineer, New Grad)
- date: 2026-12-27
- author: Claude (written by a form agent during the 2026-12-27 batch; he has not reviewed it)
- story: inventory `nb-ownership` (inventory/newsbreak.md); `hd-lead-mvp`, `hd-mentor-process` (inventory/haddee.md)

```text
IXL's engineers own their projects from start to end across the back end and the UI, and that's how I worked at NewsBreak this summer. I wrote the whole backend for SportsBreak, a sports app that reached about 6,000 installs, and I was also its main iOS engineer. I've worked at an education company before too. In summer 2025 I led 8 interns at Haddee Education, where we built a web app from scratch and shipped it, and I reviewed their pull requests and mentored them on Git and testing along the way. I'd like to do that kind of start-to-end work on something students and teachers use, like IXL or Rosetta Stone.
```

---

- question: Why Nowadays?
- company: Nowadays (Forward Deployed Engineer (Enterprise))
- date: 2026-12-27
- author: Claude (written by a form agent during the 2026-12-27 batch; he has not reviewed it)
- story: inventory `ld-ece-fellow` (inventory/projects.md); `za-demos-contracts` (inventory/zenai.md)

```text
I already do a small version of event planning. As an ECE Leadership & Engagement Fellow at CMU, I handle the budget, marketing and outreach for student programs, including company-sponsored hackathons and alumni events. Nowadays has AI contact the venues and go back and forth on price, and I'd like to work on that with people who run much bigger events than mine. I've also worked directly with clients before. At ZenAI I was the only engineer on an LLM mock-interview app, so I demoed it, took the feedback and made the changes myself. Three companies with 200 to 500 employees signed contracts. I haven't filled out an enterprise RFP, so that part would be new to me.
```

---

- question: Why Nowadays?
- company: Nowadays (Software Engineer)
- date: 2026-12-27
- author: Claude (written by a form agent during the 2026-12-27 batch; he has not reviewed it)
- story: inventory `nb-third-party-proxy`, `nb-dramabreak-stripe`, `nb-cronjob-outage` (inventory/newsbreak.md); `ld-ece-fellow` (inventory/projects.md)

```text
Nowadays has to keep hotels, attendees and payments matching between its own system and its clients' tools, and I worked on similar problems last summer. At NewsBreak I moved nine outside integrations, like sports data and YouTube, onto a backend I wrote. I also built a Stripe checkout where a repeated payment event doesn't get fulfilled twice. One of my scheduled jobs silently stopped for 5 days because an image pull kept hanging and blocked every later run. I added deadlines so a stuck run gets cut off and the next one can start, but I didn't add an alert for missed runs. I also handle the budget, marketing and outreach for ECE student programs at CMU, including hackathons and alumni events, so I already do a small version of event planning.
```

---

## Machina

- question: What interests you in Machina?
- company: Machina (Software / Infrastructure Engineer)
- date: 2026-12-27
- author: Claude (written by a form agent during the 2026-12-27 batch; he has not reviewed it)
- story: `cm-psc` (inventory/cmu-research.md); `nb-llm-pipeline`; Machina manifesto page

```text
Your manifesto says AI can't design a jet engine yet because nobody has a good way to check the design. I've worked on two small pieces of that problem. At CMU I worked with PhD researchers on a safety method for vehicles that have to handle uncertain conditions, and we tested it in simulations with tire models and icy roads. At NewsBreak I had an LLM scoring news stories for alerts, and when I graded its picks by hand, stories where nothing had happened scored about the same as real events. I had to build a separate check before I could trust it. I'd like to work on the software and infrastructure behind your simulations. I finish my master's in May 2027 and can start May 15, 2027.
```

---

## NeoSigma

- question: Why do you want to join NeoSigma?
- company: NeoSigma (Member of Technical Staff - AI Engineer)
- date: 2026-12-27
- author: Claude (written by a form agent during the 2026-12-27 batch; he has not reviewed it)
- story: `nb-llm-failure`, `nb-llm-pipeline`; `za-demos-contracts` (inventory/zenai.md)

```text
You're building the thing I was doing by hand this summer. Another team at NewsBreak had an LLM pipeline where about 65% of runs failed, and I helped debug it by reading through Langfuse traces. Some calls were stuck reasoning until they hit a 16,384-token ceiling, and the longest successful one I saw used 1,197. I sized a token cap from that, but my internship ended before I could confirm what it did to the failure rate. On my own alert system I graded outputs by hand to find out why it was sending junk, and changed the pipeline based on what I found.

I want to work on turning production traces into fixes without someone having to read them one at a time. I also like that engineers there work directly with customers. At ZenAI I was the only engineer, and I demoed the product and kept changing it with clients until three companies signed contracts.
```

---

## Piris Labs

- question: Attach your cover letter
- company: Piris Labs (Founding AI Infrastructure Engineer)
- date: 2026-12-27
- story: `pj-codingplans`, `pj-cs537-os` (inventory/projects.md); `nb-eks-standup`, `nb-cronjob-outage` (inventory/newsbreak.md)
- author: Claude
- sent as: Lordphone_Wen_Cover_Letter.pdf in the application folder

```text
Dear Piris Labs team,

I got interested in inference from the customer's side. I'm building a site that rates LLM coding plans, so I bought plans from Z.AI, MiniMax and Kimi with my own money and ran tests on them, including whether KV caching actually works and how well they handle long context. Some providers had cut back caching or heavily quantized their models. Your posting puts distributed KV-cache management on the list of things to build, and I'd like to work on that problem from the inside.

My infrastructure work so far is on Kubernetes. At NewsBreak this summer I wrote the backend for an iOS app and had it running in production on AWS EKS by the third day. The bug I remember best was a scheduled job that had been down for 5 days without anyone being told. An image pull kept failing but never counted as finished, so Kubernetes thought the job was still running and skipped every run after it. I fixed it by giving both the job and the scheduler a deadline.

I haven't built an LLM serving system or managed a GPU cluster. In C, I've written a multithreaded quicksort and worked on system calls for a team xv6 kernel in my operating systems course. You wrote that you care more about how fast someone learns than their years of experience, and that is the case I'd be making.

I finish my master's in software engineering at Carnegie Mellon in May 2027 and can start on May 15.

Lordphone Wen
```

---

## Nowadays (Product Engineer)

- question: Why Nowadays?
- company: Nowadays (Product Engineer)
- date: 2026-12-27
- story: `nb-agentic-search`, `nb-llm-pipeline`, `nb-swiftui-app` (inventory/newsbreak.md)
- author: Claude

```text
I'd like to work on event planning software where the person building it also talks to the planners and checks the data afterward. I did part of that last summer on SportsBreak, a sports news app. Some searches people had typed were coming back with nothing, so I matched the names in each question to the names the app uses, and all 20 logged searches I tested then got the right result. I also graded our breaking-news alerts by hand and found that stories where nothing had happened scored as high as real events. I added a check for that, and low-value alerts dropped from 34% to 4% in a trial before launch. I tracked usage in Amplitude, so PostHog would be new to me.
```

---

## Oratomic

- question: Why are you excited about Oratomic's mission?
- company: Oratomic (Software and AI Engineer)
- date: 2027-01-01
- author: Claude
- story: `cm-nl-safety`, `cm-psc` (inventory/cmu-research.md)

```text
I don't have a quantum background. What draws me is the job your posting describes, building software and AI tools that help researchers get to a fault-tolerant machine. I did a smaller version of that last year at CMU, working with PhD researchers on keeping vehicles safe when road conditions change. I used LLMs to turn plain-language instructions into formal safety rules, and our method beat an established controller in simulations that included ice. I'd like to do that kind of work on a computer nobody has managed to build yet.
```
