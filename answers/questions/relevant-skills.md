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
