# Selection — Abnormal AI, Software Engineer 1 - Cloud Infrastructure (8015179003)

## NewsBreak title

**Engineering Intern.** The JD is cloud infrastructure on the Platform & Infrastructure team ("design, build, test, scale, monitor, and maintain secure, cost-efficient infrastructure", IaC, on-call). The title list says Engineering Intern for infra. Heading: plain "NewsBreak". Header city: Mountain View, CA (Remote - USA).

## JD → items

| JD ask | Items |
|---|---|
| Build / operate infrastructure on AWS, Kubernetes | nb-eks-standup (`day3`), nb-fastapi-backend (`believable`, 7 CronJobs on EKS) |
| Cost-efficient, performance | nb-catalog-cache (13.2 MB per user → 10.9 MB shared, 512 MiB pod) |
| On-call, incident response, root causes | nb-cronjob-outage, nb-llm-failure (`infra`: Langfuse + Helm env shadowing code default) |
| Monitor | nb-observability |
| Secure infrastructure | nb-third-party-proxy |
| Source control, testing, deployment | nb-fastapi-backend (CI gate), hd-lead-mvp + hd-mentor-process |
| AI coding tools with judgment to validate output | pj-jobbing (validators rerun failed agent research; every resume bullet maps to a recorded fact) |
| Python 1+ yrs, Bash, Go, Terraform, AWS certs | Skills rows; Certifications row kept |

## Bullets

NewsBreak (6): nb-eks-standup `day3` (+ Helm, Jenkins); nb-fastapi-backend `believable` (GitHub Actions gate); nb-catalog-cache `default` with the 512 MiB pod fact; nb-cronjob-outage; nb-llm-failure `infra`; nb-observability + nb-third-party-proxy.
Haddee (2): hd-lead-mvp `agile` + hd-mentor-process; hd-langchain-apis `llm` + "built and reviewed the API structure".
ZenAI (2): za-mock-interview `sole` + za-auth-db; za-auth-db iteration + za-demos-contracts `contracts`.
Projects (3): pj-jobbing; pj-my-av (GCP Vertex AI, fill); pj-cs537-os.
Coursework: CMU Distributed Systems, Foundations of SE, LLM Systems. UW Operating Systems, Computer Architecture, Algorithms.

## Skipped

- nb-llm-pipeline, nb-agentic-search, nb-morning-digest: LLM product work; less relevant to infra than the picked ops lines.
- nb-ownership, nb-swiftui-app, nb-server-driven-ui, nb-live-activities, nb-app-store, nb-ads-max, nb-dramabreak-*: mobile / product.
- nb-jira-process: docs fit "improve docs, runbooks", but no room; left out.
- research (cm-*), pj-codingplans, ld-ece-fellow, pj-wisconsin-autonomous: lower fit.
- Skills dropped: Swift/mobile, ML libraries.

## Constraints

- Terraform is in Skills only (inventory skills.md); no Terraform work is claimed in bullets.
- nb-llm-failure: states the diagnosis, not a confirmed fix.
- JD asks 1–2 years of production cloud infra experience; he has one internship. Flagged.

## Page-fill check

- 1 page. Bottom margin 0.36in (25.92 pt) → content limit 766.08 pt. Last content yMax 756.06 pt. Unused 10.02 pt.
- itemsep loosened 0.7 → 0.9 pt after adding a Practices skills row (content otherwise exhausted for this JD).
- Rendered at 80 dpi: no empty strip, clipping, or overlap.

## Critique pass

- Weakest line: my-av (ML project). Kept as fill; it shows GCP Vertex AI use. No stronger unused infra item.
- Opening verbs: Built ×2 (backend, jobbing). Changed ZenAI "Built" → "Engineered", OS "Built" → "Implemented".
- Skills: removed CI/CD and kubectl/NGINX wraps first; then split into Ops & Tools and Practices rows. No redundant entries.
- Widows: fixed OS "wrapper." orphan; ZenAI line ends "200–500-person companies signed contracts." (four words), left.
