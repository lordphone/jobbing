# Selection — Atoms, AI Researcher - New Grad (BS/MS)

## NewsBreak title

**AI Engineer Intern** — the JD is AI research applied to autonomous vehicles (train, evaluate and fine-tune models; failure-mode analysis; benchmarks). The NewsBreak lines picked are the LLM evaluation and ML work. Header prints Mountain View, CA (the JD names Mountain View or San Francisco).

Section order: Research Experience moved above Work Experience for a research role, since it is the vehicle-control work closest to the JD. Styling is unchanged.

## JD ask → items

| JD ask | Items |
|---|---|
| Physical autonomous systems, decision-making under uncertainty | cm-psc (PSC beat Adaptive MPC in 3-DOF vehicle sims, incl. ice); cm-nl-safety (LLMs → safety specs and estimator priors; Bayesian friction estimation) |
| Multimodal models mapping sensor input to vehicle actuation | pj-my-av (CNN-GRU from 1 s video to steering and speed; Comma2k19 pipeline; CUDA, Vertex AI; streaming inference) |
| Analyze edge cases and failure modes; rigorous benchmarks | nb-llm-pipeline `gate` + prompt ablation (52%); nb-llm-pipeline shadow (11 days, 34% → 4%); nb-agentic-search `entities` |
| Optimize for constraints (latency, token budget) | nb-llm-failure (Langfuse; 2,048-token cap against p95 1,197) |
| Robotic hardware platforms | pj-wisconsin-autonomous `encoders` (NVIDIA Jetson) |
| Quantization familiarity (preferred) | pj-codingplans (tests exposing heavy quantization) |
| PyTorch, Python | Skills row 2; my-av |

## Bullets

- Research (2): cm-psc `default`+`safety` (long-term safety of stochastic systems, incl. ice); cm-nl-safety `priors`+`default`.
- NewsBreak (5): nb-llm-pipeline `believable`; nb-llm-pipeline gate + ablation; nb-agentic-search `entities`; nb-llm-failure `backend` + cap sizing; nb-ownership + nb-fastapi-backend fused.
- Haddee (1): hd-lead-mvp `agile` + hd-langchain-apis facts.
- ZenAI (1): za-mock-interview `sole` + recruiter-matched scoring.
- Projects (3): pj-my-av `pipeline`+`training` fused; pj-wisconsin-autonomous `encoders`; pj-codingplans.
- Skills: Python and C first (JD asks Python and C++; only C is in inventory); ML & Autonomy row; LLM & Retrieval; Infra; Certifications kept.
- Coursework: CMU Machine Learning, Large Language Model Systems, Distributed Systems. UW Computer Architecture, Algorithms, Large Language Models in Practice.

## Skipped

- nb-catalog-cache, nb-eks-standup, nb-cronjob-outage, mobile items: product / infra engineering, not research.
- C++, JAX, RL, world models, VLA, Isaac Sim / CARLA, TensorRT / ONNX: not in inventory; not claimed. This is the main fit gap.
- pj-cs537-os: C coursework, lower value than ML projects here.

## Page-fill check

- 1 page. Bottom margin 0.36in (25.92 pt) → content limit 766.08 pt. Last content yMax 757.50 pt. **Unused 8.58 pt.**
- First compile ran to 2 pages (the whole Skills table moved to page 2). Dropped Operating Systems from the UW coursework so it fits on one line, and cut "before launch" from the pipeline bullet so "4%." no longer sat alone on a third line.
- Visual check (finish pass): recompiled with tectonic, rendered with pdftoppm at 110 dpi, and inspected the PNG. Passed: no empty strip, clipping, overlap, cramped text, or widows. No changes needed.

## Critique pass

- Weakest line: ZenAI mock-interview app. Kept as the only remaining slot for it; cutting ZenAI would leave a gap in work history.
- Opening verbs: Developed ×2 (PSC, my-av); all others unique.
- Numbers: 34% → 4% appears once; 89 vs 90 labeled as medians; 52% is the prompt ablation's share of filler.
