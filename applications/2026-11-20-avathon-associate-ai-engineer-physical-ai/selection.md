# Avathon — Associate AI Engineer, Physical AI — selection

## Eligibility
- Asks for a bachelor's in CS "graduating in 2027" and an undergrad GPA of 3.6+. He has a B.S. (UW, May 2024, 3.72) and an M.S. (CMU, May 2027). GPA bar is met; the "bachelor's graduating 2027" wording does not match exactly, but he graduates in 2027 with no full-time experience, which the posting says is not required. Built; flagged.
- No citizenship language.

## NewsBreak title
AI Engineer Intern — "Associate AI Engineer", agentic AI, LLMs. Heading plain "NewsBreak". Header Mountain View, CA (Pleasanton).

## Used
- nb-llm-pipeline (believable + gate): LLM scoring, shadow evaluation, 34% → 4% ("prediction, classification", "research to production")
- nb-agentic-search (default + grounded): RAG + capped tool-calling agent, server-resolved citations ("AI agents ... using tools, multi-step workflows")
- nb-agentic-search (entities): 20/20, 206-entity catalog, eval harness ("relationships across assets"; did NOT call it a knowledge graph)
- nb-llm-failure: production LLM debugging ("reliability, model performance")
- nb-fastapi-backend + nb-ownership: production backend
- hd-langchain-apis + hd-lead-mvp (fused into one bullet)
- za-mock-interview + za-demos-contracts
- cm-psc, cm-nl-safety: stochastic systems, vehicle simulation, Bayesian estimators ("reason about the physical world", "probability, statistics", "robotics or autonomous systems")
- pj-my-av (pipeline + training, two lines): PyTorch, CUDA, Vertex AI, autonomous driving ("computer vision", "autonomous systems")
- pj-wisconsin-autonomous: robotics hardware ("physical world")
- Skills: Python first; PyTorch, CUDA, NumPy, OpenCV, Bayesian estimation; GCP Vertex AI
- Coursework: CMU Machine Learning, LLM Systems, Data Science for SE; UW Algorithms, LLMs in Practice, Data Structure & Programming III

## Skipped
- nb-observability / outage / iOS / catalog cache: NewsBreak kept at 5 to make room for physical-AI projects and research
- Haddee second bullet, ZenAI second bullet: fused
- pj-jobbing, pj-codingplans

## Fit gaps (not claimed)
Knowledge graphs, time-series models, reinforcement learning, digital twins, industrial data.

## Page-fill check
- Compiled with tectonic: pages=1. Page height 792 pt, bottom margin 25.92 pt, last-content yMax 759.16 pt, unused height 6.92 pt (pass, 0–12).
- Visual check (pdftoppm render at 110 dpi): no empty strip, clipping, overlap, cramped text, or widows.
- Critique fix: replaced the jargon "filler" with "non-events" in the alert bullet ("showed non-events scored like real news ... cut non-event alerts from 34% to 4%"). Line count and fill unchanged. The nb-observability fallback was not needed.

## Critique pass
- Opening verbs: "Built" was on three bullets; search bullet now "Shipped". Built ×2, Designed ×2, Developed ×2.
- Checked visually on the rendered page (see Page-fill check).
