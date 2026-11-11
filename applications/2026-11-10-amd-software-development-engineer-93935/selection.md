# Selection — AMD, Software Development Engineer (93935)

## NewsBreak title

**Software Engineering Intern** (default). The posting is a general "Software Engineer" / "Software Development Engineer" role; none of the specialised titles (backend, iOS, AI product) matches better. Heading: plain "NewsBreak" (not a new-ventures JD). Header city Mountain View, CA. PERM-style posting asking 1 year of experience plus firmware, kernel and driver work: weak fit.

## JD → items

| JD ask | Items |
|---|---|
| Hardware and software verification | nb-fastapi-backend regression facet; cm-psc (vehicle simulations) |
| SOC / GPU / CPU architecture | UW Computer Architecture (coursework only) |
| OS kernel and systems development; OS development | pj-cs537-os (xv6 syscall entry points, sys_clone wrapper; kernel clone was a teammate's, not claimed) |
| Low-level device drivers / firmware | pj-wisconsin-autonomous (encoders, voltage-to-frequency converters, Jetson) is the closest; no driver or firmware work in inventory |
| Memory management, multithreading | nb-catalog-cache, pj-cs537-os, nb-llm-failure |
| Debugging | nb-ads-max (linker, static archives, symbols), nb-cronjob-outage, nb-live-activities |

## Bullets

NewsBreak (6):
- nb-fastapi-backend regression facet (~1,450 offline tests, Motor fake reproducing the pre-4.4 `$meta` failure that killed a search leg behind HTTP 200) + nb-ownership installs + SportsBreak link
- nb-catalog-cache, short form (same facts, two lines)
- nb-ads-max (MAX + Liftoff/Mintegral, dead-stripped static-archive adapters, -ObjC fix, +7.5 MB, 0 → 2 symbols)
- nb-llm-failure, concurrency framing (Redis Streams stall killed asyncio batch, Langfuse, 16,384 ceiling); no claimed post-deploy fix
- nb-cronjob-outage (5-day silent outage, empty image tag → stuck pull → Forbid skipped later runs, paired deadlines)
- nb-live-activities (start push with no aps.alert dropped while APNs returns 200; fixed by raising on the sender)

Haddee: hd-lead-mvp `agile` + hd-mentor-process; hd-langchain-apis `llm` (fill).
ZenAI: za-mock-interview + za-demos-contracts `contracts` (one fused line).
Projects: OS coursework (long form), Wisconsin Autonomous, my-av, CMU research (cm-psc).
Skills: Languages first (Python, C forward; no C++ — not in skills.md); JD keyword rows (Linux, PyTorch, CUDA, testing) in the first rows; Certifications row kept.
Coursework: CMU: Distributed Systems, Foundations of Software Engineering, Machine Learning. UW: Computer Architecture, Operating Systems, Data Structure & Programming III (Mobile Computing Laboratory dropped: wrapped).

## Skipped

- nb-swiftui-app, nb-server-driven-ui, nb-app-store, nb-morning-digest, nb-manual-broadcast, nb-dramabreak-*, nb-coaching-marketplace: mobile / product work, off-target for AMD systems and inference.
- nb-third-party-proxy, nb-observability, nb-eks-standup, nb-cross-dept: lower fit than the performance and debugging lines (Prometheus / Grafana / Docker / Kubernetes stay in Skills where listed).
- nb-retired-detector: product-judgment story, not performance work.
- ld-ece-fellow, pj-badminton-courts: non-technical / not for resumes. China Unicom: off resumes by default.
- ONNX Runtime, ROCm, HIP, C++, GNU toolchain: asked by the JD but not in inventory; not claimed.

## Page-fill check

- Pages: 1 (letter, 792 pt)
- Bottom margin: 0.36 in = 25.92 pt (shared/preamble.tex)
- Last content bottom (pdftotext -bbox yMax): 755.16 pt
- Unused height: 792 − 25.92 − 755.16 = 10.92 pt (passes 0–12)
- Visual check: rendered with pdftoppm; no empty bottom strip, clipping, overlap or cramped text; skills rows on one line each.

## Critique pass

- Weakest line: Haddee schema/API line. Kept as fill after the systems items were used. LLM pipeline and search skipped as off-target. Languages row puts C first.
- Numbers: every figure has a baseline or scale (13.2 MB per user → 10.9 MB shared; 25–30 requests → 1; 34% → 4%; 65% failure rate with token ceiling vs p95); figures match across sections.
- Tone: inventory term "nerfed" printed as "weakened"; "filler alerts" is defined by context (alerts that were not real news events).
- No JD keyword without inventory work behind it; C++, ROCm, HIP, ONNX Runtime absent on purpose.
