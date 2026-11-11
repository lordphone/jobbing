# Selection — AMD, MTS Software Development Engineer (94460)

## NewsBreak title

**Software Engineering Intern** (default). The posting is a general "Software Engineer" / "Software Development Engineer" role; none of the specialised titles (backend, iOS, AI product) matches better. Heading: plain "NewsBreak" (not a new-ventures JD). Header city Mountain View, CA. PERM-style posting: Master's + 2 years of experience (or a PhD). He has internships only.

## JD → items

| JD ask | Items |
|---|---|
| Linux/Unix; C, C++, or Python | Python; C (pj-cs537-os); Linux in Skills. C++ not claimed |
| Git and GNU toolchain | Git in Skills; nb-ads-max (linker / static archives / symbols) is the closest toolchain work. GNU toolchain not in skills.md, not listed |
| Multithreading, memory management | pj-cs537-os, nb-llm-failure (asyncio), nb-catalog-cache (pod memory) |
| Deep learning and machine learning | pj-my-av (PyTorch CNN-GRU), nb-llm-pipeline, CMU Machine Learning / LLM Systems |
| Code reviews, unit tests, documentation | hd-mentor-process (PR reviews), nb-fastapi-backend (tests), nb-jira-process (34 specs, ~10,000 lines docs) |

## Bullets

NewsBreak (6):
- nb-fastapi-backend `believable` + nb-ownership (~6,000 installs) + SportsBreak App Store link
- nb-catalog-cache (per-user key, 13.2 MB → 10.9 MB shared, 512 MiB pod, 9.0 → 0.89 ms copy)
- nb-llm-failure, concurrency framing (Redis Streams stall killed asyncio batch, Langfuse, 16,384 ceiling); no claimed post-deploy fix
- nb-ads-max (MAX + Liftoff/Mintegral, dead-stripped static-archive adapters, -ObjC fix, +7.5 MB, 0 → 2 symbols)
- nb-llm-pipeline (embed / LLM-score / LLM same-story judge, CronJob, ~1,200 LLM calls/day, ~2 min, 4,100+ decision rows, filler 34% → 4%)
- nb-jira-process (34 specs, ~10,180 → ~10,000 lines docs, Jira backlog unprompted, onboarded second engineer)

Haddee: hd-lead-mvp `agile` + hd-mentor-process; hd-langchain-apis `llm` (fill).
ZenAI: za-mock-interview + za-demos-contracts `contracts` (split: za-auth-db line, then contracts line).
Projects: OS coursework (long form), my-av, jobbing.
Skills: Languages first (Python, C forward; no C++ — not in skills.md); JD keyword rows (Linux, PyTorch, CUDA, testing) in the first rows; Certifications row kept.
Coursework: CMU: Machine Learning, Large Language Model Systems, Distributed Systems. UW: Operating Systems, Computer Architecture, Algorithms.

## Skipped

- nb-swiftui-app, nb-server-driven-ui, nb-app-store, nb-morning-digest, nb-manual-broadcast, nb-dramabreak-*, nb-coaching-marketplace: mobile / product work, off-target for AMD systems and inference.
- nb-third-party-proxy, nb-observability, nb-eks-standup, nb-cross-dept: lower fit than the performance and debugging lines (Prometheus / Grafana / Docker / Kubernetes stay in Skills where listed).
- nb-retired-detector: product-judgment story, not performance work.
- ld-ece-fellow, pj-badminton-courts: non-technical / not for resumes. China Unicom: off resumes by default.
- ONNX Runtime, ROCm, HIP, C++, GNU toolchain: asked by the JD but not in inventory; not claimed.

## Page-fill check

- Pages: 1 (letter, 792 pt)
- Bottom margin: 0.36 in = 25.92 pt (shared/preamble.tex)
- Last content bottom (pdftotext -bbox yMax): 756.20 pt
- Unused height: 792 − 25.92 − 756.20 = 9.88 pt (passes 0–12)
- Visual check: rendered with pdftoppm; no empty bottom strip, clipping, overlap or cramped text; skills rows on one line each.

## Critique pass

- Weakest line: jobbing project (agent tooling). Kept as fill; codingplans was the alternative and needs three lines. ZenAI split into two bullets (auth / DB ownership, then a one-line contracts bullet) to fill the page.
- Numbers: every figure has a baseline or scale (13.2 MB per user → 10.9 MB shared; 25–30 requests → 1; 34% → 4%; 65% failure rate with token ceiling vs p95); figures match across sections.
- Tone: inventory term "nerfed" printed as "weakened"; "filler alerts" is defined by context (alerts that were not real news events).
- No JD keyword without inventory work behind it; C++, ROCm, HIP, ONNX Runtime absent on purpose.
