# Relevant skills

## Jacobs — Forward Deployed Engineer (#45696) — 2026-09-30

Question: "3 relevant skills"

Short (skill field):

1. Python & REST APIs (FastAPI)
2. React / Next.js
3. LLM-enabled features (RAG, agents)

With one line each:

1. **Python & REST APIs:** Built a FastAPI / MongoDB backend from its first commit to 89 REST endpoints on AWS EKS, with ~1,450 offline tests behind a CI gate.
2. **React / Next.js:** Shipped React, Next.js, and Supabase web apps at two startups, including a 0→1 LLM mock-interview app built as the sole engineer and demoed to clients.
3. **LLM-enabled features:** Shipped agentic search with hybrid retrieval and a personalized LLM news-alert pipeline to production, cutting filler alerts 34% → 4%.

## Harvey — Software Engineer, New Grad (2027) — 2026-10-05

Question: "What are some AI specific technologies you are comfortable with?"

Story: `nb-agentic-search`, `nb-llm-pipeline`, `nb-llm-failure` (inventory/newsbreak.md); `hd-langchain-apis` (inventory/haddee.md); `pj-my-av` (inventory/projects.md); skills.md

```text
Coding tools: Claude Code
LLM tools: Langfuse, LangChain
Retrieval: RAG, hybrid retrieval, RRF, bge embeddings
Agents: LLM tool calling, MCP
Models and APIs: DeepSeek, DeepInfra
ML: PyTorch, CUDA
```


## Amazon — SDE, specialized domains ML and Mobile iOS — 2026-10-08

Question: "Please share your work experience/project summary (3-4 lines) you have done in the specialized domain selected above"

Sources: `pj-my-av` (inventory/projects.md); `nb-swiftui-app`, `nb-server-driven-ui`, `nb-live-activities` (inventory/newsbreak.md).

```text
I built a PyTorch CNN-GRU model to predict steering angle and speed from video, using 33 hours of Comma2k19 driving footage.
I trained it on local CUDA and GCP Vertex AI and implemented streaming inference for real-time predictions.
At NewsBreak, I was the primary iOS engineer for SportsBreak, building and shipping the app in Swift/SwiftUI.
I implemented Firebase authentication, server-driven UI, and ActivityKit Live Activities; the app reached 5,999 installs and peak DAU of 1,119.
```


## Amazon — C/C++ experience — 2026-10-08

Question: "Describe your experience/familiarity coding and designing in C or C++ programing language (Any internship or project work experience is counted)."

Source: `pj-cs537-os` (inventory/projects.md).

```text
In my undergraduate Operating Systems course (CS 537) at UW–Madison, I wrote multiple projects in C, including a pthread-based quicksort using recursion, dynamic allocation, mutexes, and condition variables. I also contributed to an xv6 kernel project, implementing user-space system-call entry points and a clone system-call wrapper that validates pointer arguments. These projects gave me hands-on experience designing C routines, working with pointers and memory, coordinating threads, and understanding the user/kernel boundary.
```

## Amazon — SDE Early Career 2027 (10583340), specialized domains ML and Mobile iOS — 2026-10-22

Question: "Please share your work experience/project summary (3-4 lines) you have done in the specialized domain selected above"

Sources: `pj-my-av` (inventory/projects.md); `nb-swiftui-app`, `nb-server-driven-ui`, `nb-live-activities` (inventory/newsbreak.md). Adapted from the 2026-10-08 Amazon answer; installs rounded to ~6,000 per the believability rule.

```text
Mobile iOS: At NewsBreak, I was the primary iOS engineer on SportsBreak and shipped it to the App Store, reaching about 6,000 installs and a peak of 1,119 daily active users. I built Firebase authentication, server-driven UI over 27 widget types so new screens ship without an App Store release, and ActivityKit Live Activities with a shared scoreboard widget.
Machine learning: I built a PyTorch CNN-GRU that predicts steering angle and speed from 1-second video, with a data pipeline over 33 hours of Comma2k19 driving footage. I trained it on local CUDA and GCP Vertex AI and ran streaming inference for real-time predictions.
```

## Amazon — SDE Early Career 2027 (10583340), C/C++ experience — 2026-10-22

Question: "Describe your experience/familiarity coding and designing in C or C++ programing language (Any internship or project work experience is counted)."

Source: `pj-cs537-os` (inventory/projects.md). Same answer as the 2026-10-08 Amazon entry.

## Palo Alto Networks — Staff Software Engineer (Masters) — 2026-11-06

Question: "Please rank your current tech stack usage with preferences for your preferred tools."

Sources: inventory/skills.md, inventory/newsbreak.md stack, inventory/profile.md (Claude Code). The order is inferred from recent use, not stated by him.

```text
1. Python (FastAPI, Pydantic, pytest)
2. Claude Code and AI coding agents
3. LLM tooling (RAG, tool calling, MCP, Langfuse)
4. AWS, Kubernetes (EKS), Docker, Helm
5. MongoDB and PostgreSQL
6. CI/CD (GitHub Actions, Jenkins), Prometheus, Grafana
7. Swift and SwiftUI
8. TypeScript, React, Next.js
9. PyTorch
10. Java, C, Go
```

---

- question: Please briefly describe your experience developing applications or tools using Python. You may include examples from work, internships, coursework or personal projects.
- company: Evio (Associate AI Software Engineer)
- date: 2026-12-20
- author: Claude (not yet reviewed)
- story: inventory `nb-fastapi-backend`, `nb-llm-pipeline`

```text
Python is what I use most. At NewsBreak I wrote the FastAPI backend for a sports news app from the first commit and grew it to 89 endpoints, with about 1,450 tests that run fully offline and a ruff, pyright and pytest check on every change. I also built the Python pipeline that scores news with an LLM and decides who gets a push alert, which cut filler alerts from 34% to 4% before it went live.
```

---

- question: Please briefly describe your experience using SQL, including writing queries, joining tables and validating data.
- company: Evio (Associate AI Software Engineer)
- date: 2026-12-20
- author: Claude (not yet reviewed)
- story: inventory `china-unicom`, `zenai`

```text
At China Unicom I used SQL to dig through large traffic datasets from ride-share apps and roadside cameras and pull out bike-share and car traffic patterns for each district. At ZenAI I built a mock-interview web app on PostgreSQL through Supabase and owned the database side of it, including auth and session data.
```

---

- question: What will you bring to InstaLily?
- company: InstaLILY (Software Engineer I, General - Toronto)
- date: 2026-12-20
- author: Claude (written by a form agent during the 2026-12-20 batch; he has not reviewed it)
- story: inventory `nb-ownership`, `nb-fastapi-backend`, `nb-agentic-search`, `hd-lead-mvp`; profile.md personal (directs and reviews AI coding agents)

```text
I've shipped LLM features to real users and owned the backend behind them. This summer at NewsBreak I was the primary iOS engineer and the only backend author on SportsBreak, a sports news app that reached about 6,000 installs. I wrote its Python FastAPI backend from the first commit to 89 endpoints on AWS Kubernetes, with about 1,450 offline tests that had to pass in CI before any merge. I also built its LLM search. The first question runs a fixed RAG lookup, follow-ups go to a tool-calling agent with a cap on calls, and the model only picks a source number while the server fills in the link, so it can't make up a citation. Before that I led a team of 8 interns at Haddee Education through sprints to ship a React, FastAPI and Supabase MVP, reviewing their pull requests. Most of my coding now is directing and reviewing AI coding agents: I talk through the design with the agent first, then review the code it writes.
```

---

## Core technical strengths and key projects (NeoSigma)

- question: Whats your core technical strengths and key projects or things you've built in the past
- company: NeoSigma (Member of Technical Staff - AI Engineer)
- date: 2026-12-27
- author: Claude (written by a form agent during the 2026-12-27 batch; he has not reviewed it)
- story: `nb-fastapi-backend`, `nb-llm-pipeline`, `nb-agentic-search`; `pj-my-av`

```text
I'm strongest at building backends and getting LLM features to work on real traffic. At NewsBreak I was the only backend author on SportsBreak, a sports news iOS app that reached 1,119 daily users at its peak (https://apps.apple.com/app/id6762649287). I took the FastAPI and MongoDB service from its first commit to 89 endpoints on Kubernetes.

The project I'd point to first is its breaking-news alerts. An LLM scores each article as it arrives, and I ran the whole thing silently on production traffic for 11 days with a logged reason for every decision. When I graded alerts by hand, stories where nothing had happened had a median score of 89 out of 100, and confirmed events had 90. So I added a step that asks the model whether the event happened at all, then checked it on 127 alerts I hadn't tuned on. It blocked 36% of them, compared with 37% on the day I tuned it. Junk alerts went from 34% to 4%.

I also built the app's AI search. My code does the retrieval for the first question, and on follow-ups the model picks from five tools with a cap on steps and time. Searching "how did the dodgers do last night" used to return WNBA and Godzilla articles. I swapped the names in the question for the exact names the app uses, and 20 of 20 real logged queries that used to return nothing came back right.

I haven't done post-training work on an LLM yet. The closest I've come is training a PyTorch model on 33 hours of driving video to predict steering and speed.
```

---

## Tech stack (NeoSigma)

- question: Please tell us tech stack you have worked with in the past/most comfortable with
- company: NeoSigma (Member of Technical Staff - AI Engineer)
- date: 2026-12-27
- author: Claude (written by a form agent during the 2026-12-27 batch; he has not reviewed it)
- story: inventory/skills.md

```text
I'm most comfortable with Python, FastAPI, Pydantic and MongoDB, running on Kubernetes (AWS EKS) with Docker, Helm, Jenkins and GitHub Actions. That was my stack at NewsBreak, along with Prometheus and Grafana for monitoring and Langfuse for reading LLM traces. For LLM work I've used tool calling, RAG with hybrid retrieval, and LangChain. I've also built web apps with TypeScript, React, Next.js, Supabase and PostgreSQL, an iOS app in SwiftUI, and a driving model in PyTorch.
```
