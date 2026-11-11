# Selection — Nuance Labs, Member of Technical Staff, Model Optimization and Inference (New Grad) (4283935009)

## NewsBreak title

**AI Engineer Intern.** The role is LLM / ML inference optimization (KV cache, quantization, serving frameworks, latency profiling). Heading: plain "NewsBreak". Header city: Mountain View, CA (Seattle-only posting; default city).

## Fit

Weak fit. The JD centers on vLLM / SGLang / TensorRT-LLM, KV-cache policies, quantization (GPTQ / AWQ), CUDA / Triton kernels and diffusion acceleration. Inventory has none of the serving frameworks, kernels or quantization work. Closest real evidence: measure-then-optimize LLM work at NewsBreak (Langfuse token profiling, TTFT vs full-answer latency, cache memory and copy-time cuts), codingplans (KV-cache, long-context and quantization detection tests), my-av (PyTorch, CUDA, streaming inference), LLM Systems coursework.

## JD → items

| JD ask | Items |
|---|---|
| Profile / benchmark latency, measure first then optimize | nb-llm-failure (`honest`: Langfuse traces, p95 1,197 vs 16,384 runaways, 2,048 cap), nb-agentic-search (TTFT 0.85 s vs 2.53 s; SSE), nb-catalog-cache (13.2 MB → 10.9 MB shared; 9.0 → 0.89 ms copy) |
| KV cache, long context, quantization curiosity | pj-codingplans |
| PyTorch, CUDA, streaming inference | pj-my-av, Skills |
| LLM / ML systems fundamentals | CMU Large Language Model Systems, Machine Learning; UW Computer Architecture, Large Language Models in Practice; nb-llm-pipeline (~1,200 LLM calls/day) |
| Research experience (bonus) | cm-nl-safety, cm-psc |
| Internal tooling | pj-jobbing |
| Hard latency SLAs | nb-agentic-search (TTFT); nothing stronger in inventory |

## Bullets

NewsBreak (6): nb-ownership `believable`; nb-llm-failure `honest` (without the binomial model); nb-agentic-search (TTFT + hybrid retrieval + bounded tool loop + entity resolution 20/20); nb-llm-pipeline (~1,200 calls/day, components, 11-day shadow, 34% → 4%); nb-catalog-cache (`default` + copy time 9.0 → 0.89 ms); nb-fastapi-backend `believable`.
Haddee (1): hd-lead-mvp + hd-langchain-apis fused.
ZenAI (1): za-mock-interview `sole` + za-demos-contracts `contracts`.
Research (2): cm-nl-safety `default`; cm-psc `default` (+ ice).
Projects (3): pj-codingplans, pj-my-av, pj-jobbing.
Skills: Languages; ML & LLM row (PyTorch, CUDA first); Infra; Certifications.

## Skipped

- nb-eks-standup, nb-cronjob-outage, nb-observability: infra ops, less relevant than latency / memory work.
- nb-server-driven-ui, nb-live-activities, nb-app-store, nb-ads-max, nb-dramabreak-*: mobile / ads.
- nb-jira-process, nb-cross-dept, nb-third-party-proxy, nb-coaching-marketplace, nb-retired-detector: lower fit.
- pj-cs537-os, pj-wisconsin-autonomous, ld-ece-fellow: lower fit than codingplans / my-av / jobbing.
- Not claimed: vLLM, SGLang, TensorRT-LLM, Triton, quantization methods, speculative decoding, diffusion (not in inventory).

## Page-fill check

- 1 page. Bottom margin 0.36in (25.92 pt) → content limit 766.08 pt. Last content yMax 760.7 pt. Unused 5.4 pt.
- First build spilled to page 2 with widows; tightened bullets (48.7 pt free), then filled with cm-psc and pj-jobbing.
- Rendered at 80 dpi: no empty strip, clipping or overlap.

## Critique pass

- "filler alerts" rewritten as "alerts on non-events" (jargon).
- Opening verbs: Shipped ×2 (SportsBreak, search API); Built ×1; changed backend to "Grew" and jobbing to "Orchestrated".
- codingplans: "nerfed" (slang) not used; says "cut caching or quantize heavily".
- Weakest line: Haddee (web app). Kept as one line; nothing unused fits inference better.
