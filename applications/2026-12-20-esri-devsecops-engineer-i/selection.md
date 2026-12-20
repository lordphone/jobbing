# Selection — Esri, DevSecOps Engineer I (Greenhouse 5316256007)

## NewsBreak title

**Engineering Intern** — official title, used for infra roles. The JD is cloud security and DevOps ("Design and implement AWS/cloud-based DevSecOps processes and tools"), not backend product work. Plain "NewsBreak" heading. Header city Mountain View, CA (Redlands-only posting; default rule).

## Items used

- nb-eks-standup (day3 variant) + nb-ownership/nb-swiftui-app installs: production EKS on day 3 with Docker / Helm / Jenkins; DNS, TLS and admission-policy chain blocking iOS on public networks; public-domain fix. Written as a list, not a stage arrow chain.
- nb-third-party-proxy: nine integrations server-side, zero third-party API credentials in the binary (secrets handling).
- nb-eks-standup (CI gate fact) + nb-fastapi-backend: ruff / pyright / pytest GitHub Actions gate added after two tests were red on main while Jenkins only built the image; 89 endpoints, ~1,450 offline tests. "Maintaining security in CI/CD processes" is the closest JD line.
- nb-cronjob-outage + nb-eks-standup (stale ArgoCD app with prune + selfHeal): incident handling.
- nb-jira-process (audit variant) + nb-dramabreak-stripe: reopened two closed security tickets with evidence; signature-verified webhook as the only trusted fulfillment.
- nb-observability + nb-llm-failure (infra variant): Prometheus / Grafana; Langfuse trace analysis; Helm env shadowing the code default. "Traced", not "fixed" (no post-deploy confirmation).
- hd-lead-mvp, hd-mentor-process (Git workflows, testing protocols), hd-langchain-apis (half line).
- za-mock-interview + za-auth-db (authentication ownership), za-demos-contracts.
- pj-jobbing (agent never types passwords, submits only after explicit approval), pj-my-av (training variant: GCP Vertex AI), cm-psc (fill, with "extreme conditions including ice"), pj-cs537-os (Linux / systems fundamentals).
- Skills: Certifications row moved first because the JD recommends "AWS certification along with other security certifications".
- Coursework: Distributed Systems, Foundations of Software Engineering, Machine Learning; Operating Systems, Computer Architecture, Algorithms.

## Skipped / gaps

- Not in inventory, not claimed: SIEM, IPS/IDS, vulnerability scanning, forensics, CISSP / SSCP, Azure, and the specific AWS services listed (VPC, ELB, IAM, KMS, Config, CloudTrail, CloudFormation, Lambda). The JD's "Requirements" ask for SIEM / IDS experience; weak fit on that line.
- nb-catalog-cache, nb-agentic-search, nb-llm-pipeline: strong items but product / LLM work, lower fit than the reliability and security facts.
- iOS-only items (Live Activities, ads, App Store), coaching marketplace: off-JD.
- China Unicom: off by default.

## Verification

- tectonic → 1 page, Letter 792 pt. Bottom margin 25.92 pt. Last content yMax 763.62 pt → 2.46 pt unused (passes).
- Rendered and viewed: no clipping, overlap, empty strip, or cramped text.

## Critique pass

- First compile ran to 2 pages with four widows (Stripe "path.", Langfuse "default.", jobbing "approval.", Cloud row "GCP"): tightened each, dropped GCP from the Cloud row (it shows in Haddee and my-av). That left 43 pt, filled with the CMU research line (cm-psc), extended with "including icy roads" to avoid a two-word last line. Section renamed Projects & Research.
- Haddee had two bullets opening with "Led": second now opens with "Ran".
- Weakest line: the research line (control theory, not security). Kept as fill: no unused security or cloud fact remains in the inventory.
- Opening verbs all distinct except none repeated more than twice. No skill outside inventory/skills.md.
