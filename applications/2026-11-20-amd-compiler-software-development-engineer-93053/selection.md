# Selection — AMD, Compiler Software Development Engineer (San Jose, 93053)

## NewsBreak title

**Software Engineering Intern.** No compiler or ML-specific printed title fits; default. Heading: plain "NewsBreak". Header city: Mountain View, CA (San Jose is in the Bay).

## Fit

Weak. The JD wants an ML model compiler (ONNX / PyTorch to AIE VLIW code, MLIR, LLVM, C++). Inventory has none of C++, MLIR, LLVM, ONNX, or compiler work; those are not claimed. The resume leans on what is real: PyTorch model work (my-av), C and POSIX threading (OS coursework, JD asks for concurrency/threading APIs), linker-level debugging (nb-ads-max), profiling and performance (nb-llm-failure, nb-catalog-cache), Computer Architecture coursework.

## JD → items

| JD ask | Items |
|---|---|
| Debug and fix issues, research more efficient ways | nb-ads-max (linker dead-stripping, -ObjC fix proved with binary delta and symbol count); nb-llm-failure; nb-live-activities (APNs 200 while iOS drops the push) |
| Performance | nb-catalog-cache (9.0 ms → 0.89 ms copy, 13.2 MB per user → 10.9 MB shared) |
| C/C++ and Python, concurrency and threading | pj-cs537-os (pthreads, mutex, condition variables); nb-llm-failure (asyncio batch) |
| ML concepts, PyTorch, model development | pj-my-av; nb-llm-pipeline; CMU Machine Learning, LLM Systems |
| Runtime to distribute work across cores (x86 / AIE) | nb-eks-standup two-stage amd64 image after arm64 crash (architecture-specific build) |
| Hardware / embedded | pj-wisconsin-autonomous (NVIDIA Jetson); UW Computer Architecture |

## Bullets

NewsBreak (6): nb-ads-max; nb-llm-failure `honest`-style; nb-catalog-cache; nb-llm-pipeline; amd64 image (nb-eks-standup) + nb-live-activities; nb-fastapi-backend `regression` mix.
Haddee (2): hd-lead-mvp + hd-mentor-process; hd-langchain-apis.
ZenAI (1): za-mock-interview + za-demos-contracts.
Projects (3): pj-my-av `pipeline` + `training`; pj-cs537-os; pj-wisconsin-autonomous.
Skills: Python and C first; ML & Hardware row; certifications kept.
Coursework: CMU Machine Learning, Large Language Model Systems, Distributed Systems. UW Computer Architecture, Operating Systems, Algorithms, Data Structure & Programming III.

## Skipped

- cm-psc / cm-nl-safety research: control-theory research, a section header costs more space than its fit for a compiler role.
- nb-agentic-search, iOS product items, nb-jira-process: lower fit.

## Page-fill check

- Compiled with tectonic on 2026-11-20: pages = 1.
- Bottom margin 25.92 pt; last content line yMax = 764.95 pt; unused height = 792 − 25.92 − 764.95 = 1.13 pt (pass, 0–12 pt).
- Visual check (rendered at 110 dpi): no empty strip, clipping, overlap, cramped text, or widows.
- No change: compiled as written and passed on the first try.

## Critique pass

- Opening verbs: Traced, Profiled, Re-keyed, Built (×2: alert pipeline, backend), Moved, Led, Designed, Engineered, Developed, Wrote, Integrated. The amd64 line was changed from "Built" to "Moved" to keep Built at two.
- The -ObjC line explains why the linker dropped the adapters ("loaded by name at runtime") so the fix reads without iOS background.
- Weakest line: ZenAI; kept as the only full-stack startup signal.
