# Working with AI tools

Questions about coding with agents, reviewing AI output, and where AI tools fall short.

---

## Agent code that looked right but wasn't

- question: Tell us about a time an agent handed you code that looked right but wasn't. How did you catch it?
- company: not recorded
- date: 2026-09-23
- story: [agent-cache](../stories.md#agent-cache)

```text
At NewsBreak, I used an agent to build a catalog cache for the main content page in our sports app. The code was clean and I wrote tests for it. However, as the app grew and things shifted around, the pod's memory started climbing toward its 512 MiB limit. When I dug in, I found the agent had keyed the cache per user. Every user got their own 13.2 MB copy of a catalog that was almost identical for everyone, so the hit rate was structurally zero. Memory just grew with the number of users. The tests passed because they checked that the cache returned the right data, not whether it ever hit or how much memory it used.

I worked out how bad it could get. At the 10,000-entry cap, that's about 111 GB of cache on a 512 MiB pod. I re-keyed the cache on content (curator_id) so every user shares one 10.9 MB copy, 78× smaller. I also switched a deep copy to a shallow one, which cut home-load copy time from 9.0 ms to 0.89 ms.

What I took from it: passing tests only prove what they check. Now when I review agent code, I work out what it costs at real scale, not just whether it returns the right answer.
```

---

## What AI coding tools are still bad at

- question: What's one thing AI coding tools are still bad at, in your experience?
- company: not recorded
- date: 2026-09-23
- story: [push-to-start](../stories.md#push-to-start)

```text
My one grudge with AI coding tools is that they get overconfident with limited information, especially when debugging.

I've had it happen many times: I'm chasing a bug, the AI confidently says it found the cause, and one turn later it reads a log output and contradicts itself.

At NewsBreak, our iOS Live Activity push-to-start had never worked. The code looked correct and APNs returned HTTP 200 on every send, so nothing in our logs or tests showed a problem. With the AI confidently proposing one cause after another, I went down a rabbit hole of irrelevant leads.

The real cause was that iOS silently drops a start push with no aps.alert field, even though APNs has already accepted it. The status code said success, so every theory built on the logs was starting from the wrong place. I fixed it by making the sender raise an error when a start push is missing aps.alert, so it can't fail silently again.

Now when an AI tells me it has found the bug, I treat that as a hypothesis, not an answer. I ask what evidence would prove it wrong, and I check that before I change any code.
```

---

## How you use AI day to day

- question: How do you use AI in your day-to-day work? What are some of the underappreciated benefits and/or pain points of your favorite AI tools?
- company: Perplexity (Member of Technical Staff (New Grad) - CMU 2026-2027)
- date: 2026-10-01
- story: `pj-badminton-courts` (inventory/projects.md); profile.md personal

```text
I use Claude Code heavily alongside other AI coding tools for school and personal projects. I enjoy building with these tools a lot, although they can be painful sometimes.

As a technical person, I think one of the most underappreciated benefits is how easily you can spin up something personal that solves your specific pain point. You can build tools that make your day-to-day life easier.

I host a group of CMU badminton players every weekend, and one of my favorite tools I've built with AI lets me manage everyone's usernames and passwords so we can guarantee we have courts to play on.

However, the downside is that you really have to dig into the quirks of large language models. For example, they can get tunnel vision if they latch onto one piece of evidence instead of stepping back to look at the big picture. They also tend to overengineer with unnecessary guards, which adds tech debt and more things you need to keep track of.
```

---

## What AI tools you use today and how

- question: What AI tools are you currently using today and how are you using them?
- company: Glean (Software Engineer, University Grad)
- date: 2026-10-28
- story: `pj-badminton-courts`; profile.md (Claude Code use)

```text
I use Claude Code heavily, for almost anything I do on my computer, across school, work and personal projects.

At NewsBreak, much of my code was written with AI agents, so most of the time my job shifted toward directing and reviewing those agents. In every planning session with the coding tool, I discuss the design and review for clean code that scales.

I also often use AI to build small tools for my personal life. For example, I host a group of CMU badminton players every weekend, and I built a tool that manages everyone's court-booking accounts so we always have courts to play on.
```

---

## Something you built with AI coding agents beyond your job

- question: Tell us about something you built using AI coding agents that went beyond what your job required (a side project, an internal tool, an open source contribution). What did it do, how did you use agents to build it, and how did you check their work? Include a link if you can.
- company: Lumos (Software Engineer, AI Agent Governance)
- date: 2026-10-29
- story: `pj-jobbing` (inventory/projects.md)

```text
I'm applying to new grad roles right now, so I built my own job search system with Claude Code: github.com/lordphone/jobbing

It checks about 1,900 companies' career pages for 2027 new grad roles, split across Sonnet agents with 20 companies each. It also writes a tailored one-page resume for every job I apply to. I've used it for 130+ applications so far.

Most of my time went into writing the rules the agents follow and the scripts that check their work. Agents can be wrong in ways that look right, so I don't take their output at face value. A job only counts as open if the agent found it on the company's own site, not on a third-party tracker. After each run, a script goes through every agent's results, and if a file is missing or a posting disappeared without a reason, that company gets rerun.

For resumes, the rule is the agent can't make anything up. Every bullet has to trace back to a fact I wrote down, and it saves a file showing which facts it used so I can check it.

I've started having it fill out application forms too. It can't type passwords, and it can't submit anything until I say yes.
```

---

## What AI tools you use today and how (with Perplexity)

- question: What AI tools are you currently using today and how are you using them?
- company: Benchling (Software Engineer, Data Platform)
- date: 2026-12-21
- author: Claude
- story: profile.md personal (Claude Code, Perplexity, NewsBreak agent use); `pj-badminton-courts`
- used with: Benchling

```text
I use Claude Code heavily, for almost anything I do on my computer, across school, work and personal projects. I also use Perplexity, which has replaced my habit of Googling.

At NewsBreak, much of my code was written with AI agents, so my job shifted toward directing and reviewing them. In every planning session with the agent, I discuss the design and review for clean code that scales.

I also use AI to build small tools for my own life. I host a group of CMU badminton players every weekend, and I built a tool that manages everyone's court-booking accounts so we always have courts to play on.
```

---

## How you use AI agents in your workflows (Machina)

- question: How do you currently use AI agents in your workflows?
- company: Machina (Software / Infrastructure Engineer)
- date: 2026-12-27
- author: Claude (written by a form agent during the 2026-12-27 batch; he has not reviewed it)
- story: [agent-cache](../stories.md#agent-cache); `pj-jobbing`; profile.md personal

```text
I use Claude Code for almost anything I do on my computer. At NewsBreak I mostly directed and reviewed coding agents. Before they wrote code I'd go through the design with them, and afterward I reviewed what they built. One agent wrote a cache that looked clean and passed my tests, but it stored a separate 13 MB copy for every user, so now I also check what agent code will cost under real traffic.

Outside work I built a job search system with Claude Code (https://github.com/lordphone/jobbing). Agents check the career pages of about 1,900 companies, 20 companies per agent, and a Python script checks every result file. If one is missing or a posting disappeared without a reason, that company gets rerun.
```
