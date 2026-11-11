# Selection — AMD, Software Development Engineer (93927)

## NewsBreak title

**Software Engineering Intern** (default). The posting is a general "Software Engineer" / "Software Development Engineer" role; none of the specialised titles (backend, iOS, AI product) matches better. Heading: plain "NewsBreak" (not a new-ventures JD). Header city Mountain View, CA (Austin-only posting). Posting reads like a PERM labor-certification ad (Master's required, 'Multiple openings', experience may be gained through coursework).

## JD → items

| JD ask | Items |
|---|---|
| Unit and integration tests to resolve performance bottlenecks | nb-catalog-cache, nb-fastapi-backend (~1,450 offline tests) |
| C, C++, or Python | Python; C (pj-cs537-os). C++ not claimed |
| Data structures, algorithms, OS concepts, multithreaded programming | pj-cs537-os (pthreads, mutex, condition variables, xv6 syscalls), UW Operating Systems / Data Structure & Programming III / Algorithms, nb-llm-failure (asyncio batch) |
| Unix/Linux; debugging on macOS/Linux | nb-cronjob-outage, nb-llm-failure; Linux in Skills |
| Object-oriented design | CMU Software Refactoring; Java in Skills |
| Machine learning | nb-llm-pipeline, pj-my-av, CMU Machine Learning |

## Bullets

NewsBreak (6):
- nb-catalog-cache (per-user key, 13.2 MB → 10.9 MB shared, 512 MiB pod, 9.0 → 0.89 ms copy)
- nb-catalog-cache (25–30 requests → 1 call, 3 s per-source budget, 2.8 MB / ~4.7 s → ~0.27 MB first page, 20 sections)
- nb-llm-failure, concurrency framing (Redis Streams stall killed asyncio batch, Langfuse, 16,384 ceiling); no claimed post-deploy fix
- nb-fastapi-backend `believable` + nb-ownership (~6,000 installs) + SportsBreak App Store link
- nb-cronjob-outage (5-day silent outage, empty image tag → stuck pull → Forbid skipped later runs, paired deadlines)
- nb-llm-pipeline (embed / LLM-score / LLM same-story judge, CronJob, ~1,200 LLM calls/day, ~2 min, 4,100+ decision rows, filler 34% → 4%)

Haddee: hd-lead-mvp `agile` + hd-mentor-process; hd-langchain-apis `llm` (fill).
ZenAI: za-mock-interview + za-demos-contracts `contracts` (one fused line).
Projects: OS coursework (pj-cs537-os, long form), my-av, codingplans.
Skills: Languages first (Python, C forward; no C++ — not in skills.md); JD keyword rows (Linux, PyTorch, CUDA, testing) in the first rows; Certifications row kept.
Coursework: CMU: Machine Learning, Distributed Systems, Software Refactoring. UW: Operating Systems, Data Structure & Programming III, Algorithms (Computer Architecture dropped: the fourth course wrapped to a new line).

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

- Weakest line: codingplans (LLM product testing). Kept as fill; next candidates (jobbing, research) are no closer to systems work. Opening verbs: Built ×2. Debugging bullet reworded to two lines to fix a 'ceiling.' widow.
- Numbers: every figure has a baseline or scale (13.2 MB per user → 10.9 MB shared; 25–30 requests → 1; 34% → 4%; 65% failure rate with token ceiling vs p95); figures match across sections.
- Tone: inventory term "nerfed" printed as "weakened"; "filler alerts" is defined by context (alerts that were not real news events).
- No JD keyword without inventory work behind it; C++, ROCm, HIP, ONNX Runtime absent on purpose.
