# A story that represents you

Open-ended "share a story that reflects who you are" prompts (challenge, passion, achievement).

---

## Story that reflects who you are (150–300 words)

- question: In 150–300 words, share a story or experience that reflects who you are as a candidate. Possible topics: a challenge you've faced, a passion of yours, an achievement you're proud of. Pick one of these or another that best represents you.
- company: not recorded
- date: 2026-09-30
- story: [retired-detector](../stories.md#retired-detector)
- words: 258

```text
At NewsBreak, I was building breaking-news push alerts for our sports app. My first detector used corroboration: if several publishers covered a story, it was probably big. It sounded reasonable, so I wrote it, along with a 1,003-line calibration harness and tests, and ran it in production shadow mode before it could send anything.

Nineteen hours of data told a different story. Our pipeline picked up an article in 1.8 minutes, but by the time enough publishers had piled on, the median story was 901 minutes old. Twenty of the 26 alerts it would have sent were more than six hours stale. The most-corroborated item, covered by five publishers, was UFC card filler.

No threshold could fix that. Corroboration only exists after the news is old, so the design itself was too slow. Two days after writing it, I deleted the detector, the harness, and the tests, net −882 lines. I kept corroboration as offline ground truth: useless when a story breaks, useful fifteen hours later for grading.

I rebuilt it to judge each article on arrival. An LLM scores it, and it fires only above a percentile of that topic's rolling 7-day score distribution. After 11 days of shadow review, it went live and cut filler alerts from 34% to 4%.

What this says about me: I get attached to problems, not to my own code. I like putting an idea in front of real data early, and when the numbers say I'm wrong, I'd rather find out in nineteen hours than defend it for a month.
```

---

## A passion of yours (codingplans)

- question: In 150–300 words, share a story or experience that reflects who you are as a candidate. Possible topics: a challenge you've faced, a passion of yours, an achievement you're proud of. Pick one of these or another that best represents you.
- company: not recorded
- date: 2026-09-30
- story: `pj-codingplans` (inventory/projects.md)
- written by Lordphone; minor fixes only
- note: "yesterday" (OpenAI $500 plan) is relative to 2026-09-30; update if reused

```text
I'm super passionate about large language models and how they could improve the flow of information for everyone in this space.

As models evolve, so do the payment plans for them. Now every company that makes and provides models has its own plan to serve tokens, but some of them use drastic and unethical cost-saving measures. I've been building a website to inform the public about which token plans are trustworthy and worth the money. I spent my own money to buy some of these coding/token plans from companies like Z.AI, MiniMax, and Kimi, and tested them with task-specific tests like KV cache, long context, and needle-in-a-haystack. I have results showing which companies nerfed caching or heavily quantized their models, basically using cost-saving measures against users' best interests.

As AI plans get more expensive by the day (OpenAI dropped a $500 plan yesterday), I think someone has to keep them in check, so that we understand the token cost without subsidization and people don't get skunked on what they paid for.
```

---

## Two-sentence highlight (experience + highlights + status)

- question: 2 sentences on your strongest points: X experience at X company in X domain, other highlights/requirements, work-authorization status.
- company: Disney (Product Software Engineer I, 10157015)
- date: 2026-10-01
- facts: nb-swiftui-app, nb-fastapi-backend, nb-eks-standup, Langfuse 65% failure diagnosis (inventory/newsbreak.md); education.md
- voice: third person
- status: inventory/profile.md (work authorization)

```text
Lordphone is a CMU master's student in Software Engineering (4.0 GPA, graduating May 2027) with three software internships, most recently at NewsBreak, where he was the main backend engineer and only iOS engineer on a sports app that reached about 6,000 installs. He built its Python/FastAPI backend from the first commit and ran it on Kubernetes, set up the app's 72-event analytics tracking, and as a Canadian citizen on an F-1 visa he can work in the U.S. on either OPT or TN.
```

---

- question: Summary
- company: Senseye (AI Engineer)
- date: 2026-12-20
- author: Claude (not yet reviewed)
- story: inventory `pj-my-av`, `nb-llm-pipeline`

```text
I'm finishing an M.S. in Software Engineering at Carnegie Mellon (May 2027). On my own I built a PyTorch CNN-GRU that predicts steering and speed from one second of driving video, trained on 33 hours of Comma2k19 locally and on Vertex AI. At NewsBreak I built an LLM scoring pipeline, ran it in shadow on production traffic for 11 days, and cut filler alerts from 34% to 4% before launch.
```

---

## Basis: why you

- question: Why you? (Your chance to stand out)
- company: Basis (Member of Technical Staff, All Levels)
- date: 2027-01-01
- author: Claude
- story: `nb-agentic-search`, `nb-llm-pipeline`, [agent-cache](../stories.md#agent-cache); `za-mock-interview`, `za-demos-contracts` (inventory/zenai.md)

```text
Last summer at NewsBreak I built two LLM features for a sports news app. One is a search assistant that picks its own tools to answer follow-up questions. It can only cite an article by number and the server looks up the link, so it can't make one up. The other sends breaking-news alerts. When I graded the model's scores by hand, articles where nothing had happened scored about the same as real news, so I added a separate check for whether something happened. I ran the pipeline on live traffic for 11 days before it sent anyone an alert.

I mostly directed coding agents and reviewed what they built. One of them wrote a cache that looked clean and passed my tests, but it kept a full copy of nearly the same data for every user. I changed it so everyone shares one copy.

In 2023 I was the only engineer on an LLM mock interview app at a startup called ZenAI. I worked with recruiters on how it should score people, and three companies signed contracts for it.
```

---

## Oratomic: good fit

- question: Why would you be a good fit for Oratomic and this role?
- company: Oratomic (Software and AI Engineer)
- date: 2027-01-01
- author: Claude
- story: `nb-agentic-search`, `nb-fastapi-backend`, `nb-eks-standup` (inventory/newsbreak.md); `pj-my-av` (inventory/projects.md)

```text
Most of what I've built lately is LLM tools and the backend under them. At NewsBreak I built a search assistant that chooses which tools to call to answer a follow-up question, and it can only cite articles the server has looked up. I also built the app's FastAPI backend from its first commit and deployed it on Kubernetes.

Outside work I trained a PyTorch model that predicts steering angle and speed from one second of driving video, and built the data pipeline for 33 hours of footage. My undergraduate degrees are in computer science and computer engineering. I haven't worked on quantum hardware or software, so I'd be learning that part from your team.
```

---

## Bland: a habit friends would make fun of

- question: What’s a habit you have that your friends would make fun of? (Be specific. We value authenticity over polish)
- company: Bland (Internal Platform Engineer)
- date: 2027-01-01
- author: Claude
- story: profile.md personal; `pj-badminton-courts` (inventory/projects.md)

```text
I use Claude Code for almost anything I do on my computer, and it has spread to badminton. I host a group of CMU players every weekend, and I built a tool with AI just to make sure we get courts.
```
