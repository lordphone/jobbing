# Rubrik Software Engineer - Entra ID selection

NewsBreak title: Backend Engineer Intern. The JD asks for "microservice design and implementation", Go / Python, large-scale systems and data storage concepts; he was the sole backend author.

Header: Mountain View, CA (posting is Palo Alto HQ, Bay Area).

## Used
- nb-fastapi-backend (believable): first commit to 89 REST endpoints, 7 CronJobs on AWS EKS, ~1,450 offline tests gating CI. JD: microservice implementation, quality, public cloud.
- nb-ownership + nb-swiftui-app + nb-third-party-proxy: primary iOS engineer and sole backend author; Firebase auth (Google, Apple, email/password) with guest-first anonymous sessions upgraded via `link()`; nine integrations server-side so the binary ships zero API keys. JD: identity concepts (users, account linking), credentials / non-human identity hygiene.
- nb-catalog-cache (default): per-user cache key (13.2 MB each) → one shared 10.9 MB copy near the 512 MiB pod limit; 25–30 client requests → one backend call. JD: data storage concepts, scalable solutions.
- nb-eks-standup (day3): production EKS on day 3; DNS → TLS → admission-policy chain blocking iOS on public networks, fixed with a public domain. JD: troubleshooting issues from customer environments.
- nb-observability + nb-cronjob-outage: Prometheus / Grafana; 5-day silent CronJob outage fixed with paired deadlines. JD: troubleshooting, robust products.
- nb-llm-pipeline (shadow): 4,100+ decision rows over 11 days in production shadow, filler 34% → 4%. JD: data-driven design insights, analyzing field data. Fused with nb-llm-failure (65% failure rate in another team's LLM workers via Langfuse traces) for "collaborating with other teams".
- hd-lead-mvp + hd-langchain-apis; hd-mentor-process.
- za-mock-interview + za-auth-db (authentication, session state); za-demos-contracts.
- pj-cs537-os: C, pthreads, xv6 syscall boundary (closest inventory fit to the JD's C++).
- pj-my-av, ld-ece-fellow (fill).
- Skills: Python and Go first (JD's language list); GCP added next to AWS (public cloud); Firebase Auth in the Backend & Data row (identity). Both AWS certifications kept.
- Coursework: Distributed Systems, Foundations of Software Engineering, Machine Learning; Operating Systems, Algorithms, Data Structure & Programming III.

## Skipped
- nb-agentic-search, nb-app-store, nb-live-activities, nb-ads-max, nb-jira-process, nb-dramabreak-stripe: NewsBreak capped at 6.
- pj-wisconsin-autonomous: cut so the page fits on one page.
- MySQL dropped from the Backend & Data row so the row does not wrap.
- cm-psc / cm-nl-safety, pj-codingplans: lower fit; page full.
- No C++, Azure, Entra ID, Windows AD, or IAM roles/groups in inventory; not added.

## Page-fill check
- Pages: 1
- Bottom margin: 0.36 in = 25.92 pt (content limit 766.08 pt)
- Last content yMax: 764.451 pt
- Unused height: 1.63 pt
- Visual check (80 dpi PNG): no clipping, overlap, or empty strip; text not cramped.
