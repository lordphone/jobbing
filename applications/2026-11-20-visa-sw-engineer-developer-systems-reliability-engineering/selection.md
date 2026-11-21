# Selection — Visa, SW Engineer- Developer Systems Reliability Engineering (REF084823W)

## NewsBreak title

**Engineering Intern** — the official title; the printed-title list says to use it for infra roles, and this is a Site Reliability Engineering role on the Visa Cloud Platform. Header prints Mountain View, CA (Austin-only posting; the rule keeps Mountain View unless New York or Canada only).

## JD ask → items

| JD ask | Items |
|---|---|
| Production reliability, triage complex issues | nb-eks-standup `day3` (DNS → TLS → admission policy; public domain fix); nb-cronjob-outage |
| Observability, monitoring, dashboards | nb-observability (Prometheus, Grafana); nb-llm-failure `infra` (Langfuse traces) |
| CI/CD tooling (Jenkins, GitHub, ArgoCD) | nb-eks-standup facts: GitHub Actions ruff / pyright / pytest gate after two red tests on main (Jenkins only built the image); stale ArgoCD app that would have wiped Jenkins deploys |
| Container platform, capacity, workload management | nb-fastapi-backend `believable` + HPA min 2 / max 4 at 70% CPU; nb-catalog-cache (pod memory toward 512 MiB) |
| AI tools in automation and operations | pj-jobbing (Claude Code agents, validator reruns failures); Skills: Claude Code |
| Linux, distributed computing | pj-cs537-os; coursework Operating Systems, Distributed Systems |
| Relational and non-relational databases | Skills: MongoDB, PostgreSQL, MySQL, Redis Streams; za-auth-db |

## Bullets

- NewsBreak (6): nb-eks-standup `day3`; nb-cronjob-outage + nb-observability; nb-eks-standup CI gate + ArgoCD facts; nb-llm-failure `infra`; nb-fastapi-backend `believable` + HPA fact; nb-catalog-cache `redesign` facts (pod memory, 512 MiB).
- Haddee (2): hd-lead-mvp `agile`+`default`; hd-mentor-process (PR reviews, testing protocols).
- ZenAI (1): za-mock-interview `sole` + za-auth-db.
- Research (1): cm-psc `default` (fill).
- Projects (3): pj-jobbing; pj-cs537-os; pj-wisconsin-autonomous `encoders`.
- Skills: Python, Go, Java, JavaScript, Bash first (the JD's scripting list); Platform & CI/CD row; Observability row; Data & AI Tools row; Certifications kept.
- Coursework: CMU Distributed Systems, Foundations of Software Engineering, Software Refactoring. UW Operating Systems, Computer Architecture, Software Engineering, Algorithms.

## Skipped

- nb-llm-pipeline, nb-agentic-search: LLM product work; lower value than reliability lines here.
- Mobile items: not relevant.
- Splunk, Datadog, PowerShell, Ansible, Chef, CloudFormation, OpenShift, VMware: not in inventory; not claimed. Terraform is listed from skills.md, but no bullet shows Terraform work.

## Page-fill check

- 1 page. Bottom margin 0.36in (25.92 pt) → content limit 766.08 pt. Last content yMax 759.11 pt. **Unused 6.97 pt.**
- First compile ran to 2 pages (the last line of Wisconsin Autonomous spilled). Changed the jobbing project to "a validator sends failed research back for a rerun" so "rerun." no longer sat alone on a third line.
- Visual check (finish pass): recompiled with tectonic, rendered with pdftoppm at 110 dpi, and inspected the PNG. Passed: no empty strip, clipping, overlap, cramped text, or widows. No changes needed.

## Critique pass

- Weakest line: Wisconsin Autonomous. Kept as fill; it is real-time hardware data work, closer than a second LLM project.
- Opening verbs: Led ×2 (Haddee); all others unique.
- Cache line keeps "as the app grew" so 13.2 MB → 10.9 MB reads as a per-user fix, not a small gain.
- Live outage line names the mechanism in plain words ("a stuck image pull blocked every later run") in place of ImagePullBackOff / Forbid.
