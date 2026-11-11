# Selection — AMD, Software Development Engineer (93936)

## NewsBreak title

**Software Engineering Intern** (default). The posting is a general "Software Engineer" / "Software Development Engineer" role; none of the specialised titles (backend, iOS, AI product) matches better. Heading: plain "NewsBreak" (not a new-ventures JD). Header city Mountain View, CA. PERM-style posting; the 'specific skills required' list asks for CUDA and GPU architecture.

## JD → items

| JD ask | Items |
|---|---|
| LLMs, machine learning, NLP | nb-llm-pipeline, nb-agentic-search, cm-nl-safety (natural language → formal specs with multi-turn LLMs), CMU LLM Systems, UW LLMs in Practice |
| GPU architecture and programming; CUDA; code optimization on GPU | pj-my-av (PyTorch on local CUDA), UW Computer Architecture; CUDA in Skills. No CUDA kernel work in inventory, not claimed |
| Software performance analysis | nb-llm-failure (Langfuse traces, p95 token sizing), nb-catalog-cache |
| OOD, multithreading, data structures, memory management | nb-catalog-cache (memory), pj-cs537-os (pthreads) |
| Unix/Linux, debugging | nb-llm-failure; Linux in Skills |
| C, C++, or Python | Python; C. C++ not claimed |

## Bullets

NewsBreak (6):
- nb-llm-pipeline (embed / LLM-score / LLM same-story judge, CronJob, ~1,200 LLM calls/day, ~2 min, 4,100+ decision rows, filler 34% → 4%)
- nb-agentic-search (SSE, TTFT 0.85 s vs 2.53 s, hybrid RRF retrieval, 20/20 logged queries)
- nb-llm-failure (65%, Langfuse, 16,384 ceiling, 2,048 cap vs p95 1,197, Redis Streams stall killed asyncio.gather batch); states the diagnosis and sizing, no claimed post-deploy fix
- nb-catalog-cache, short form (same facts, two lines)
- nb-catalog-cache (25–30 requests → 1 call, 3 s per-source budget, 2.8 MB / ~4.7 s → ~0.27 MB first page, 20 sections)
- nb-fastapi-backend `believable` + nb-ownership (~6,000 installs) + SportsBreak App Store link

Haddee: hd-lead-mvp `agile` + hd-mentor-process; hd-langchain-apis `llm` (fill).
ZenAI: za-mock-interview + za-demos-contracts `contracts` (one fused line).
Projects: my-av, codingplans (short), OS coursework, CMU research (cm-nl-safety).
Skills: Languages first (Python, C forward; no C++ — not in skills.md); JD keyword rows (Linux, PyTorch, CUDA, testing) in the first rows; Certifications row kept.
Coursework: CMU: Large Language Model Systems, Machine Learning, Distributed Systems. UW: Computer Architecture, Operating Systems, Large Language Models in Practice.

## Skipped

- nb-swiftui-app, nb-server-driven-ui, nb-app-store, nb-morning-digest, nb-manual-broadcast, nb-dramabreak-*, nb-coaching-marketplace: mobile / product work, off-target for AMD systems and inference.
- nb-third-party-proxy, nb-observability, nb-eks-standup, nb-cross-dept: lower fit than the performance and debugging lines (Prometheus / Grafana / Docker / Kubernetes stay in Skills where listed).
- nb-retired-detector: product-judgment story, not performance work.
- ld-ece-fellow, pj-badminton-courts: non-technical / not for resumes. China Unicom: off resumes by default.
- ONNX Runtime, ROCm, HIP, C++, GNU toolchain: asked by the JD but not in inventory; not claimed.

## Page-fill check

- Pages: 1 (letter, 792 pt)
- Bottom margin: 0.36 in = 25.92 pt (shared/preamble.tex)
- Last content bottom (pdftotext -bbox yMax): 755.77 pt
- Unused height: 792 − 25.92 − 755.77 = 10.31 pt (passes 0–12)
- Visual check: rendered with pdftoppm; no empty bottom strip, clipping, overlap or cramped text; skills rows on one line each.

## Critique pass

- Weakest line: OS coursework (CPU threading, not GPU). Kept for the multithreading / memory-management ask. Changed: codingplans shortened (provider names dropped) and cache bullet shortened to fit research on one page.
- Numbers: every figure has a baseline or scale (13.2 MB per user → 10.9 MB shared; 25–30 requests → 1; 34% → 4%; 65% failure rate with token ceiling vs p95); figures match across sections.
- Tone: inventory term "nerfed" printed as "weakened"; "filler alerts" is defined by context (alerts that were not real news events).
- No JD keyword without inventory work behind it; C++, ROCm, HIP, ONNX Runtime absent on purpose.
