# Selection — Microsoft, Software Engineer II, Microsoft Fabric Platform (200070959)

## NewsBreak title
**Software Engineering Intern** — posting title is "Software Engineer II"; the team is Fabric Platform SRE (live-site, monitoring, automation), which is not backend product work, so the default fits better than Backend Engineer Intern. Heading is plain "NewsBreak".

Header city: Mountain View, CA (Redmond-only posting; no Bay/NY/Canada rule applies, so the default).

## Items used
- **nb-cronjob-outage** → NB 1: 5-day silent CronJob outage, mechanism and paired deadlines (JD: incident response, root cause, durable repair).
- **nb-llm-failure** → NB 2: 65% failure rate root-caused via Langfuse traces, Helm env shadowing code default, 2,048-token cap sized against successes (JD: troubleshooting across layers, telemetry).
- **nb-eks-standup** → NB 3: production EKS day 3, DNS → TLS → admission-policy chain (networking layer), stale ArgoCD app with prune/selfHeal (deployment safety).
- **nb-observability + nb-catalog-cache** → NB 4: Prometheus / Grafana; per-user cache fixed as pod neared 512 MiB (capacity).
- **nb-fastapi-backend + nb-ownership** → NB 5: SportsBreak backend (linked), sole backend author, 89 endpoints, 7 CronJobs, ~1,450 offline tests gating merges.
- **nb-llm-pipeline** → NB 6: dry-run flag + hashed rollout cohort (blast-radius control), 11 days shadow, 4,100+ decision rows, filler 34% → 4% (JD: staged rollout, feature flags, SLIs/noisy-alert removal).
- **hd-lead-mvp + hd-mentor-process** → Haddee 1; **hd-langchain-apis** → Haddee 2.
- **za-mock-interview** → ZenAI 1.
- **pj-jobbing** (AI agents + validators: JD's AI-assisted operations / SRE agents), **pj-cs537-os**, **pj-my-av**, **cm-nl-safety**.
- Coursework: Distributed Systems, LLM Systems, Foundations of SE; Operating Systems, Algorithms, Computer Architecture.
- Skills: Python / SQL / Bash lead; Cloud & Ops row (Kubernetes, Helm, Terraform, Prometheus, Grafana, Langfuse) second. Both AWS certifications kept.

## Items skipped
- nb-swiftui-app, nb-live-activities, nb-ads-max, nb-app-store, nb-server-driven-ui, DramaBreak items: client work, weak for SRE.
- nb-agentic-search, nb-morning-digest, nb-third-party-proxy, nb-jira-process: lower value than ops/debugging items.
- za-demos-contracts, cm-psc, pj-wisconsin-autonomous, pj-codingplans, ld-ece-fellow: weaker fit or no space.
- No Azure, Service Fabric, AKS, KQL / Kusto, C#, PowerShell, Bicep/ARM or on-call rotation in inventory; nothing claimed. Terraform is in skills.md only, not in a bullet.

## Page-fill check
- Pages: 1
- Bottom margin: 0.36 in = 25.92 pt; page height 792 pt
- Last content bottom (pdftotext -bbox yMax): 762.57 pt
- Unused height: 3.51 pt
- Visual check: rendered at 70 dpi; no empty strip, clipping or overlap; not cramped.

## Critique pass
- First compile spilled Skills to page 2; shortened the EKS, backend and Haddee bullets and dropped my-av, then refilled 113 pt with the DNS chain, the second Haddee bullet, my-av, research and the token-cap clause.
- Skills: moved "Claude Code / AI coding tools" to the CI row and dropped pyright there so no row ends in a two-word widow; dropped Kubernetes HPA and LLM tool calling for space.
- Opening verbs: Built opens two bullets (backend, jobbing); no other repeats.
- Weakest line: research (control / LLM safety specs) for an SRE role; kept as fill since no stronger unused ops item fits in two lines.
- Fit flag: the team is SRE-flavored live-site work (on-call DRI, Azure, KQL); none of the Azure stack is in inventory.
