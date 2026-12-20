# Selection — Fortinet, Early Careers: Software Engineer – Cloud Platform (FortiSIEM) (Req 23619)

## NewsBreak title

**Engineering Intern** — the JD is cloud platform and infrastructure work ("building reliable cloud platforms rather than individual features"); the title list says to use the official title for infra roles. Plain "NewsBreak" heading. Header city Mountain View, CA (Santa Clara role).

## Items used

- nb-eks-standup: production EKS on day 3 (Helm, Jenkins, Docker); DNS → TLS → admission-policy chain and public-domain fix (maps to "troubleshoot ... Linux systems, and networking"); stale ArgoCD app with `prune` / `selfHeal` that would have wiped Jenkins deploys.
- nb-cronjob-outage: 5-day silent CronJob outage, ImagePullBackOff kept the Job active, Forbid concurrency skipped later runs, paired deadlines. Maps to "deployment reliability".
- nb-eks-standup (CI gate) + nb-observability: ruff / pyright / pytest GitHub Actions gate after two tests were red on main and Jenkins only built the image; Prometheus metrics from the EKS EC2 nodes and Grafana dashboards. Maps to "CI/CD pipelines" and "monitoring".
- nb-fastapi-backend + nb-swiftui-app (installs) + nb-third-party-proxy: Python backend, 89 endpoints, ~1,450 offline tests gating merges, nine integrations moved server-side so the binary ships no third-party keys (security angle for a cybersecurity product).
- nb-catalog-cache: per-user 13.2 MB cache → one 10.9 MB shared copy as the 512 MiB pod neared its limit; 25–30 requests → 1. Maps to "scalability".
- nb-llm-failure (infra variant): 65% failure rate, Langfuse traces, Helm env shadowing the code default. Worded "traced" and "found", not "fixed" (no post-deploy confirmation).
- hd-lead-mvp + hd-mentor-process (GCP App Engine); hd-langchain-apis (short).
- za-mock-interview + za-auth-db; za-demos-contracts.
- pj-cs537-os: C, pthreads, xv6 syscalls (maps to "familiarity with Linux" and core CS). No speedup or kernel-threading claim; the clone kernel implementation is the teammate's, so only the wrapper and entry points are claimed.
- pj-jobbing (Python automation and validation). pj-my-av (GCP Vertex AI).
- Coursework: Distributed Systems, Foundations of Software Engineering, Machine Learning; Operating Systems, Computer Architecture, Algorithms.

## Skipped / gaps

- Not in inventory, not claimed: OpenTofu, OpenStack, Azure, ClickHouse, VictoriaMetrics, CloudWatch, disaster recovery or backup/restore work, on-call. Terraform is listed in Skills only (inventory skill), with no bullet behind it.
- HPA min 2 / max 4: tried in the outage bullet; it left a one-word last line, so cut. Kubernetes HPA stays in Skills.
- LLM pipeline, agentic search, digest, iOS, ads, Stripe: product work, lower fit for a platform role.
- Research (cm-psc, cm-nl-safety): off-JD.
- cu-traffic-data: left off by the default rule.

## Verification

- tectonic → 1 page, Letter 792 pt. Bottom margin 25.92 pt (0.36 in). Last content yMax 760.47 pt → 5.61 pt unused (passes).
- Rendered and viewed: no clipping, overlap, or empty strip.

## Critique pass

- First draft wrongly tied the 2–4 pod autoscaling to the 7 CronJobs; HPA applies to the service, so that clause was rewritten and then cut.
- Widows fixed: "public-domain fix.", "CPU.", "III" (coursework), "testing." (Haddee), "validation." (OS project).
- Adding my-av plus ArgoCD at once pushed Skills onto page 2; rebalanced by tightening the deploy and outage bullets.
- "Main feed" printed as "World news feed".
- Weakest line: the Haddee schemas/API line. Kept as a one-line fill.
- Opening verbs: Fixed appears twice; none more.
