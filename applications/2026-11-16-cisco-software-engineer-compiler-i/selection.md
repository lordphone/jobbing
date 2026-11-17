# Cisco — Software Engineer Compiler I (Full Time) – United States (Job ID 2031593) — selection

## NewsBreak title
Software Engineering Intern — default; JD title is "Software Engineer Compiler I" (no backend / AI / iOS focus). Heading plain "NewsBreak". Header city Mountain View, CA (San Jose / Milpitas are Bay Area offices).

## Fit
Weak fit on the core ask. The JD wants compiler construction, LLVM / GCC, GDB / LLDB, DWARF, ELF, assembly, and C/C++ — none of that is in inventory, so none of it is claimed. The resume leans on what inventory does back: C and POSIX threads (CS 537), Operating Systems and Computer Architecture coursework, linker / binary-symbol debugging (nb-ads-max), an arm64 vs amd64 native-extension crash (nb-eks-standup), Python test automation in CI on Linux (nb-fastapi-backend), and AI-assisted developer tooling (pj-jobbing, Claude Code).

## Used
- nb-ads-max: linker dead-stripping static archives, `NSClassFromString`, `-ObjC` fix, +7.5 MB binary delta, adapter symbols 0 → 2 ("symbol tables", "object file structures", "binary analysis")
- nb-eks-standup: EKS on day 3, Helm, Jenkins, two-stage amd64 image because the pymongo bson C extension SIGILLs on arm64 ("ARM64 and x86 architectures")
- nb-fastapi-backend (believable) + nb-eks-standup gate fact: 89 endpoints, ~1,450 offline tests, GitHub Actions gate (ruff, pyright, pytest) added after two tests were red on main ("test automation scripts using Python ... in a CI/CD environment")
- nb-cronjob-outage: 5-day silent CronJob outage, paired job and scheduler deadlines (debugging)
- nb-live-activities: push-to-start never worked; iOS drops a start push without `aps.alert` while APNs returns 200; sender now raises (runtime diagnostics)
- nb-ownership (believable): SportsBreak shipped, primary iOS / sole backend, ~6,000 installs, 1,119 peak DAU
- hd-lead-mvp + hd-mentor-process: 8-intern team, Agile, PR reviews, mentoring on Git workflows and testing
- za-mock-interview (0→1, sole engineer) + za-auth-db (auth, session, DB, user-testing iteration)
- cm-psc (default): "academic research" in minimum quals
- pj-cs537-os: pthread quicksort in C, xv6 syscall entry points and `clone` wrapper (C proficiency, memory / pointers, OS fundamentals). Kept to what inventory allows: no speedup claim, no kernel clone or join claim.
- pj-jobbing: AI coding agents, ~1,900 companies, validator reruns failing output ("integrating AI-assisted developer tools")
- pj-wisconsin-autonomous (encoders): embedded / Jetson ("Embedded Linux" preferred)
- Coursework: CMU Distributed Systems, Foundations of Software Engineering, LLM Systems; UW Operating Systems, Computer Architecture, Algorithms, Software Engineering
- Skills: C first; Linux, GitHub Actions, Jenkins, CI/CD, pytest for the CI / test-automation preferred qual; Claude Code / AI coding tools for the AI-tooling preferred qual; both AWS certifications kept

## Skipped
- nb-llm-pipeline, nb-agentic-search, nb-llm-failure, nb-catalog-cache: LLM / backend product work, less relevant than the low-level debugging bullets
- nb-third-party-proxy, nb-server-driven-ui, nb-app-store, nb-morning-digest, nb-jira-process: lower value for a toolchain team
- pj-my-av, pj-codingplans, cm-nl-safety, ld-ece-fellow: cut for space; less relevant
- China Unicom: off the resume by his rule (2026-11-04)

## Not claimed (no inventory)
C++, LLVM, Clang, GCC, GDB, LLDB, DWARF, ELF, assembly, cross-compiling, VSCode / LSP / DAP plugins.

## Page-fill check
- First build: 1 page, 42.9 pt unused → added Research section (cm-psc) → spilled to 2 pages
- Dropped Wisconsin Autonomous and Jetson, shortened jobbing and ZenAI lines → 21.5 pt; added za-auth-db line → 7.5 pt
- Critique fixes (below) freed four lines → re-added Wisconsin Autonomous → 22.2 pt; no more relevant inventory fit in one line, so loosened itemsep 0.5 → 2.0 pt
- Final: 1 page; bottom margin 0.36in (25.92 pt) → content limit 766.08 pt; last content yMax 755.87 pt → unused 10.2 pt
- Visual (rendered at 80 dpi): no empty strip, no clipping, overlap, or cramped text

## Critique pass
- Weakest line: Shipped SportsBreak (product reach, not toolchain); kept as the scale anchor, nothing unused is closer to compilers
- Widows fixed: UW coursework "Algorithms" alone (swapped DS&P III for Software Engineering), linker bullet "adapter symbols (0 → 2)." (rewritten with the +7.5 MB delta), backend bullet "on main." (rewritten)
- Opening verbs: "Built" was on 4 bullets → EKS bullet now opens "Stood up", jobbing opens "Wrote"; Built now 2 (backend, ZenAI)
- Tone: "made the sender raise on it" kept; plain wording
- Numbers: each has a before → after or absolute scale; no number repeated
- Left as is: Projects stays last (template order) even though the C coursework line is the closest match; one page has room for it there
