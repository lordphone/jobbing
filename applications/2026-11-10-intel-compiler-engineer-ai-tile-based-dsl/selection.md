# Selection — Intel, Compiler Engineer for AI Tile-based DSL (JR0288443)

## NewsBreak title

**Software Engineering Intern** (default). No compiler title in the list. Heading: plain "NewsBreak". Header city: Toronto, ON (Toronto-only, hybrid).

## Fit

Weak. The JD wants compiler middle-end / backend work, LLVM / MLIR / Clang, C/C++, SYCL, vectorization. The inventory has none of LLVM, MLIR, Clang, C++, SYCL, OpenMP, AVX or compiler work. The resume leans on what is real and closest: linker-level debugging, performance measurement, C / pthreads / xv6 syscalls, CUDA training, an architecture-specific build (amd64 vs arm64), and test discipline.

## JD → items

| JD ask | Items |
|---|---|
| Compiler backend / toolchain | nb-ads-max (linker dead-stripping, `-ObjC`, binary delta, symbol count) |
| C/C++, complex data structures, parallel programming | pj-cs537-os (C quicksort, pthreads, mutex, condition variables; xv6 syscall entry points and `sys_clone` wrapper) |
| CPU architectures / ISA | nb-eks-standup (two-stage amd64 image, bson C extension SIGILL on arm64); UW Computer Architecture |
| Performance analysis and optimization | nb-catalog-cache (9.0 ms → 0.89 ms copy, 127 µs → 15 µs, shared cache) |
| Comprehensive tests, coverage | nb-fastapi-backend (~1,450 offline tests, ruff / pyright / pytest gate, fake reproduces production failure) |
| Debugging, analytical techniques | nb-llm-failure (`honest`: token distribution, binomial model), nb-cronjob-outage |
| CUDA / GPU programming | pj-my-av (CUDA training; not kernel programming, so CUDA is listed only as used) |
| LLVM, MLIR, Clang, SYCL, DPC++, TileLang, cuTile, OpenMP, AVX, C++ | not in inventory; not claimed |

## Bullets

NewsBreak (6): nb-ads-max `default` (SportsBreak link); nb-catalog-cache (copy timings + re-key); nb-fastapi-backend (`believable` + regression fake); nb-eks-standup (day 3 + amd64 image); nb-llm-failure `honest` minus the follow-up clause; nb-cronjob-outage.
Haddee (1): hd-lead-mvp `agile` + hd-mentor-process.
ZenAI (1): za-mock-interview `sole` + za-auth-db.
Research (1): cm-psc.
Projects (4): pj-cs537-os split into the quicksort and the xv6 team contribution (credited as team; teammate wrote kernel `clone`); pj-my-av; pj-wisconsin-autonomous `encoders`.
Skills: C first; Systems & AI row (Linux, CUDA, PyTorch, Jetson); Testing & Tools row. Certifications kept.
Coursework: CMU Distributed Systems, Machine Learning, Software Refactoring. UW Computer Architecture, Operating Systems, Data Structure & Programming III.

## Skipped

- nb-llm-pipeline, nb-agentic-search, nb-morning-digest, nb-server-driven-ui, nb-swiftui-app: product / LLM features, far from compilers.
- nb-live-activities, nb-third-party-proxy, nb-dramabreak-*: lower fit.
- cm-nl-safety: dropped for space.
- pj-jobbing, pj-codingplans, ld-ece-fellow: low fit. cu-traffic-data: resume rule.
- UW Algorithms: dropped to remove a one-word coursework wrap.

## Constraints

- pj-cs537-os notes: no parallel speedup claimed ("parallel" removed); `join` stub and teammate's kernel `clone` not claimed.
- nb-llm-failure: no claim that the failure rate dropped.
- "This position is not eligible for Intel immigration sponsorship": he is a Canadian citizen applying in Toronto, so no sponsorship needed.
- Asks 1+ year combined experience in C/C++ / compilers; flagged as weak fit.

## Page-fill check

- 1 page. Bottom margin 0.36in (25.92 pt) → content limit 766.08 pt. Last content yMax 759.6 pt. Unused 6.5 pt.
- Rendered at 80 dpi: no empty strip, clipping, or overlap.

## Critique pass

- Weakest line: Haddee (web MVP leadership). Kept: no unused compiler-relevant inventory remains.
- Opening verbs: Diagnosed ×2; others once.
- Skills: removed "Unit Testing" (redundant with pytest).
- Widows fixed: "adapter symbols.", research "adaptation.", UW coursework "Algorithms".
- `NSClassFromString` kept: a compiler / toolchain reader will parse it.
