# Selection — Synopsys, R&D Engineering, Engineer (19637)

## NewsBreak title

**Software Engineering Intern** (default). The JD is general C++ application / infrastructure work on the Electronics Desktop product ("Write and maintain C++ code ... core infrastructure", "debug code you did not write"); none of backend / full-stack / iOS / AI fits better. Heading: plain "NewsBreak". Header city: Toronto, ON (Canada-only posting, Vancouver).

## JD → items

| JD ask | Items |
|---|---|
| Read, understand, and debug code you did not write; large complex codebase | nb-llm-failure (another team's 1,661-commit repo), nb-dramabreak-ads (minority contributor on a mature codebase: AVPlayer contention, Package.resolved invalid 6 weeks, −3 lines unblocked SPM) |
| C++, object-oriented design, memory management | pj-cs537-os (C, pthreads, dynamic allocation, pointer-argument validation); nb-catalog-cache (memory: 13.2 MB per user → 10.9 MB shared, 512 MiB pod). C++ itself is not in inventory; not claimed |
| Data structures and algorithms | UW Algorithms, Data Structure & Programming III, Operating Systems |
| Test and validate work before integration | nb-fastapi-backend (~1,450 offline tests gating every merge; ruff / pyright / pytest) |
| UI/UX components, communication layers | nb-server-driven-ui (27 widget types, unknown kinds dropped) |
| Review code, team | hd-lead-mvp `agile` + hd-mentor-process (PR reviews, Git workflows) |
| Python a plus (automation / scripting) | pj-jobbing (Python validators), Python first-row skill |
| Ramp up on tooling / build systems | nb-dramabreak-ads (SPM lockfile fix) |

## Bullets

NewsBreak (6): nb-ownership `believable`; nb-fastapi-backend `believable`; nb-llm-failure (65%, 1,661-commit repo, Redis Streams stall killed an asyncio batch, Langfuse unbounded loop at 16,384); nb-catalog-cache (per-user key 13.2 MB → shared 10.9 MB, 512 MiB pod); nb-dramabreak-ads (minority contributor, AVPlayer resource contention, Package.resolved invalid 6 weeks → unblocked SPM for the team); nb-server-driven-ui.
Haddee (2): hd-lead-mvp `agile` + hd-mentor-process; hd-langchain-apis.
ZenAI (2): za-mock-interview `sole` + za-auth-db; za-mock-interview iteration + za-demos-contracts `contracts`.
Projects (3): pj-cs537-os (expanded with dynamic allocation and pointer-argument validation), pj-jobbing (Python validators), pj-my-av (fill).
Skills: C first in Languages; Tools & Systems row with Linux, Git, pytest; Certifications kept.
Coursework: CMU Software Refactoring (maintaining a long-lived codebase), Foundations of SE, Distributed Systems. UW Operating Systems, Data Structure & Programming III, Algorithms.

## Skipped

- nb-llm-pipeline, nb-agentic-search, nb-morning-digest: LLM product work; less relevant to a C++ desktop-infrastructure team than the debugging lines.
- nb-eks-standup, nb-cronjob-outage, nb-observability: cloud ops; lower fit.
- nb-live-activities, nb-ads-max, nb-app-store, nb-third-party-proxy, nb-dramabreak-stripe, nb-jira-process, nb-cross-dept, nb-coaching-marketplace: lower fit or space.
- Research (cm-*): not asked for; projects closer to C / systems took the space.
- Removed in fitting: UW Computer Architecture (wrapped to a second line), "Unit Testing" (redundant with pytest), Langfuse from Skills.

## Constraints

- C++ is the core ask and is not in inventory (C only, from coursework). Not claimed. Flagged.
- Asks 0–2 years incl. internships; Bachelor's. Fine.

## Page-fill check

- 1 page. Bottom margin 0.36in (25.92 pt) → content limit 766.08 pt. Last content yMax 754.8 pt. Unused 11.3 pt (itemsep 0.85pt).
- Rendered at 70 dpi: no empty strip, clipping, or overlap.

## Critique pass

- Weakest line: my-av (ML, not desktop C++). Kept as fill; no stronger unused C / desktop item.
- Opening verbs: Built ×2 (backend, OS project), Designed ×2 (server-driven UI, Haddee APIs); none more than twice.
- Memory bullet rewritten to lead with the cache that could never hit, not the MB pair, and to drop first person.
- Lockfile clause reworded to match the fact (invalid for 6 weeks; the fix unblocked the team).
- Widows: "16,384-token ceiling." and "pointer-argument validation." end short but read as complete phrases; left.
