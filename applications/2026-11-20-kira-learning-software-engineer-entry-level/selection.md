# Kira Learning — Software Engineer (Entry Level) — selection

## NewsBreak title
Software Engineering Intern (default; generalist "Software Engineer" JD). Heading plain "NewsBreak". Header Mountain View, CA (NY or SF).

## Used
- nb-ownership (believable): shipped SportsBreak, primary iOS + sole backend, ~6,000 installs, 1,119 peak DAU ("built and shipped end-to-end")
- nb-fastapi-backend (believable): 89 REST endpoints, AWS EKS, ~1,450 offline tests, ruff/pyright/pytest CI ("APIs", "automated testing", "CI/CD", "AWS")
- nb-llm-pipeline (believable): embeddings, LLM scoring, LLM duplicate check; 11-day production shadow; filler 34% → 4% ("LLM-backed features or AI evaluations ... regression tests")
- nb-agentic-search (default): fixed RAG first turn, capped tool agent on follow-ups, 20/20 logged queries ("LLM-backed features")
- nb-catalog-cache: cache code written by an AI agent; per-user key 13.2 MB → shared 10.9 MB as pod memory neared 512 MiB ("question, debug, and explain what the AI produces")
- nb-llm-failure: 65% failure, Langfuse, 16,384 ceiling, 2,048 cap ("debug real issues, reliability")
- hd-lead-mvp (education company's web app; Kira is edtech), hd-langchain-apis, hd-mentor-process ("code review")
- za-mock-interview, za-demos-contracts: recruiters shaped scoring categories, user-testing, contracts
- pj-jobbing, pj-codingplans, pj-cs537-os ("data structures, algorithms, how software systems work")
- Skills: Python, TypeScript first (JD's examples); MySQL listed (JD names MySQL; inventory skill); Claude Code; LLM agents, RAG
- Coursework: CMU LLM Systems, Distributed Systems, Foundations of SE; UW Algorithms, Data Structure & Programming III, LLMs in Practice

## Skipped
- nb-swiftui-app detail, nb-live-activities, nb-ads-max, nb-server-driven-ui: mobile-specific; 6-bullet cap
- nb-cronjob-outage, nb-eks-standup, nb-observability: infra; the LLM debugging line covers "debug real issues"
- nb-jira-process, nb-cross-dept, research, my-av, ECE fellow

## Page-fill check
- Built first by a wrapped-line estimate (tectonic was missing at the time), then compiled in the finish pass with no changes needed.
- pages: 1; page height 792 pt; bottom margin 0.36 in = 25.92 pt; last content yMax 754.96 pt
- unused height: 792 − 25.92 − 754.96 = 11.12 pt
- visual check (110 dpi render): no empty strip, clipping, overlap, cramped text, or widows; Skills rows and coursework each fit on one line

## Critique pass
- Weakest line: OS coursework project; kept because the JD asks for DS/algorithms/systems fundamentals.
- Opening verbs: Built ×2 (backend, alert pipeline). Others distinct.
- Cache line leads with the AI-agent review, which answers the JD's AI-judgment ask with a real case.
- Removed Unit Testing from the AI & Testing row (redundant with pytest, and to keep the row on one line).
