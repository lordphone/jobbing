# Apple Embedded Software Infrastructure Engineer: selection

NewsBreak title: Software Engineering Intern. JD is a general software infrastructure role (Python, CI/CD), so the default title fits better than Backend.
Header: Mountain View, CA (standing default).

## Used
- nb-eks-standup + nb-fastapi-backend: EKS by day 3, Helm, Jenkins, two-stage amd64 image, 89 endpoints, 7 CronJobs
- nb-eks-standup (CI gate): two tests red on main, Jenkins only built the image; suite 25 to ~1,450 offline tests
- nb-cronjob-outage: 5-day silent outage, paired deadlines
- nb-eks-standup (ArgoCD) + nb-observability: stale app with prune and selfHeal; Prometheus and Grafana
- nb-llm-failure: 65% run failures, reasoning loop, token cap, Helm env shadowing; no claim that the rate fell afterwards
- nb-catalog-cache: 25–30 requests to one, 13.2 MB per user to one shared 10.9 MB copy, 512 MiB pod
- hd-lead-mvp, hd-langchain-apis, hd-mentor-process; za-mock-interview, za-auth-db
- pj-wisconsin-autonomous (hardware), pj-cs537-os (C), pj-jobbing (developer workflow automation), pj-my-av
- Coursework: Distributed Systems, Foundations of Software Engineering, Large Language Model Systems; Operating Systems, Computer Architecture, Data Structure & Programming III
- Both AWS certifications kept.

## Skipped
- nb-swiftui-app and other iOS items: not asked for
- nb-agentic-search, nb-llm-pipeline: product LLM work
- cm-psc, cm-nl-safety: less relevant than hardware and C projects

## Gaps not papered over
No hardware-in-the-loop, Ansible, artifact-management or silicon bring-up experience.

## Page-fill check
- Pages: 1. Bottom margin 25.92 pt. Last content yMax 760.91 pt. Unused height 5.17 pt.
- Visual check (100 dpi PNG): no clipping, overlap or empty strip.

## Critique pass
Expanded the EKS and LLM-worker bullets with unused facts to fill the page. No metrics are named for Prometheus because inventory does not record them. Weakest line: my-av; kept to fill the page.
No opening verb is used more than twice.
