# Selection — AMD, Software Engineer – AI Inference and Runtime Optimization (96262)

## NewsBreak title

**Software Engineering Intern** (default). The posting is a general "Software Engineer" / "Software Development Engineer" role; none of the specialised titles (backend, iOS, AI product) matches better. Heading: plain "NewsBreak" (not a new-ventures JD). Header city Mountain View, CA (Austin or Markham). Differs from 96190 by leading with the runtime-failure bullet and using the regression-test version of the backend bullet.

## JD → items

| JD ask | Items |
|---|---|
| Develop and optimize inference software and runtimes | nb-llm-failure (LLM worker runtime failure, token cap) leads |
| Bottlenecks; latency, throughput, memory efficiency | nb-catalog-cache (memory, copy time, fan-out, payload) |
| Benchmarks and automated regression tests | nb-fastapi-backend regression facet (Motor fake reproducing a production failure) |
| AI frameworks / runtimes / profiling | nb-llm-pipeline, nb-agentic-search (TTFT), pj-my-av, pj-codingplans |
| C/C++, Python, GPU, parallel computing | Python; C + pthreads (pj-cs537-os); PyTorch + CUDA (pj-my-av). C++, ONNX Runtime, ROCm, HIP not in inventory |

## Bullets

NewsBreak (6):
- nb-llm-failure (65%, Langfuse, 16,384 ceiling, 2,048 cap vs p95 1,197, Redis Streams stall killed asyncio.gather batch); states the diagnosis and sizing, no claimed post-deploy fix
- nb-catalog-cache, short form (same facts, two lines)
- nb-catalog-cache (25–30 requests → 1 call, 3 s per-source budget, 2.8 MB / ~4.7 s → ~0.27 MB first page, 20 sections)
- nb-llm-pipeline (embed / LLM-score / LLM same-story judge, CronJob, ~1,200 LLM calls/day, ~2 min, 4,100+ decision rows, filler 34% → 4%)
- nb-agentic-search (SSE, TTFT 0.85 s vs 2.53 s, hybrid RRF retrieval, 20/20 logged queries)
- nb-fastapi-backend regression facet (~1,450 offline tests, Motor fake reproducing the pre-4.4 `$meta` failure that killed a search leg behind HTTP 200) + nb-ownership installs + SportsBreak link

Haddee: hd-lead-mvp `agile` + hd-mentor-process; hd-langchain-apis `llm` (fill).
ZenAI: za-mock-interview + za-demos-contracts `contracts` (one fused line).
Projects: my-av, codingplans, OS coursework (pj-cs537-os).
Skills: Languages first (Python, C forward; no C++ — not in skills.md); JD keyword rows (Linux, PyTorch, CUDA, testing) in the first rows; Certifications row kept.
Coursework: CMU: Large Language Model Systems, Machine Learning, Distributed Systems. UW: Operating Systems, Computer Architecture, Algorithms.

## Skipped

- nb-swiftui-app, nb-server-driven-ui, nb-app-store, nb-morning-digest, nb-manual-broadcast, nb-dramabreak-*, nb-coaching-marketplace: mobile / product work, off-target for AMD systems and inference.
- nb-third-party-proxy, nb-observability, nb-eks-standup, nb-cross-dept: lower fit than the performance and debugging lines (Prometheus / Grafana / Docker / Kubernetes stay in Skills where listed).
- nb-retired-detector: product-judgment story, not performance work.
- ld-ece-fellow, pj-badminton-courts: non-technical / not for resumes. China Unicom: off resumes by default.
- ONNX Runtime, ROCm, HIP, C++, GNU toolchain: asked by the JD but not in inventory; not claimed.

## Page-fill check

- Pages: 1 (letter, 792 pt)
- Bottom margin: 0.36 in = 25.92 pt (shared/preamble.tex)
- Last content bottom (pdftotext -bbox yMax): 754.46 pt
- Unused height: 792 − 25.92 − 754.46 = 11.62 pt (passes 0–12)
- Visual check: rendered with pdftoppm; no empty bottom strip, clipping, overlap or cramped text; skills rows on one line each.

## Critique pass

- Weakest line: Haddee schema/API line; kept for the same reason as 96190. Changed: cache bullet shortened to two lines to fit the longer regression bullet. Opening verbs: Built ×2 on NewsBreak, no verb over two.
- Numbers: every figure has a baseline or scale (13.2 MB per user → 10.9 MB shared; 25–30 requests → 1; 34% → 4%; 65% failure rate with token ceiling vs p95); figures match across sections.
- Tone: inventory term "nerfed" printed as "weakened"; "filler alerts" is defined by context (alerts that were not real news events).
- No JD keyword without inventory work behind it; C++, ROCm, HIP, ONNX Runtime absent on purpose.
