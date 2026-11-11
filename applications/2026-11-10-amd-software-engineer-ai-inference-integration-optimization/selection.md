# Selection — AMD, Software Engineer – AI Inference Integration and Optimization (96263)

## NewsBreak title

**Software Engineering Intern** (default). The posting is a general "Software Engineer" / "Software Development Engineer" role; none of the specialised titles (backend, iOS, AI product) matches better. Heading: plain "NewsBreak" (not a new-ventures JD). Header city Mountain View, CA (Austin or Markham). Differs from 96190/96262 by adding the SDK-integration / linker debugging bullet (nb-ads-max) in place of the client fan-out bullet.

## JD → items

| JD ask | Items |
|---|---|
| Develop and integrate AI inference software | nb-llm-pipeline (embeddings + LLM scoring + LLM judge integrated in one CronJob), nb-agentic-search |
| Debug functional and performance issues | nb-llm-failure, nb-ads-max (linker dead-stripping static archives), nb-fastapi-backend regression facet (silent HTTP 200 failure) |
| Optimize latency, throughput, memory | nb-catalog-cache (short form), TTFT in nb-agentic-search |
| Automated tests and performance benchmarks | nb-fastapi-backend (~1,450 offline tests in CI) |
| C/C++ and Python; PyTorch / ROCm / HIP / GPU | Python; C (pj-cs537-os); PyTorch + CUDA (pj-my-av). C++, ONNX Runtime, ROCm, HIP not in inventory |

## Bullets

NewsBreak (6):
- nb-llm-failure (65%, Langfuse, 16,384 ceiling, 2,048 cap vs p95 1,197, Redis Streams stall killed asyncio.gather batch); states the diagnosis and sizing, no claimed post-deploy fix
- nb-catalog-cache, short form (same facts, two lines)
- nb-ads-max (MAX + Liftoff/Mintegral, dead-stripped static-archive adapters, -ObjC fix, +7.5 MB, 0 → 2 symbols)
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

- Weakest line: the ad-SDK bullet is not AI, but it is the best functional-debugging + integration evidence (binary symbols, linker). Kept. Changed: backend bullet expanded with the regression facet to fill the page (was 24 pt short).
- Numbers: every figure has a baseline or scale (13.2 MB per user → 10.9 MB shared; 25–30 requests → 1; 34% → 4%; 65% failure rate with token ceiling vs p95); figures match across sections.
- Tone: inventory term "nerfed" printed as "weakened"; "filler alerts" is defined by context (alerts that were not real news events).
- No JD keyword without inventory work behind it; C++, ROCm, HIP, ONNX Runtime absent on purpose.
