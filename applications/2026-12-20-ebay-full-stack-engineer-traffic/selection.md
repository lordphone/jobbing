# Selection — eBay, Full Stack Engineer - Traffic (R0076602)

## NewsBreak title

**Full-Stack Engineer Intern** — "Full Stack Engineer", "solving complex problems across the stack — from architecting scalable backend systems to building intuitive front-end experiences". Primary iOS engineer and sole backend author backs it. Plain "NewsBreak" heading. Header city Mountain View, CA (Austin-only; rule: otherwise Mountain View).

## Items used

- nb-ownership + nb-fastapi-backend + nb-swiftui-app (installs): primary iOS engineer, sole backend author, 89 REST endpoints, ~1,450 offline tests gating CI. "End-to-end solutions across the stack, including RESTful APIs".
- nb-catalog-cache: 25–30 requests → 1 call; 13.2 MB per user → one 10.9 MB shared copy near the memory limit. "Scalability, performance optimization".
- nb-agentic-search: streaming (SSE) search over keyword, full-text, vector; a failed retrieval leg degrades to the survivors; 20 req/min per uid rate limit; 20/20 logged queries. "Fault tolerance", traffic.
- nb-server-driven-ui: 27 widget types, World feed paging, topics catalog, search sections; unknown kinds drop instead of failing a page. Front-end/back-end contract, "responsive user interfaces".
- nb-third-party-proxy + nb-dramabreak-stripe: zero third-party keys in the iOS binary; signature-verified, idempotent Stripe webhook. "Secure coding practices", "event-driven".
- nb-eks-standup + nb-observability: EKS day 3 with Docker, Helm, Jenkins; ruff / pyright / pytest GitHub Actions gate; Prometheus + Grafana. "Docker, Kubernetes, CI/CD".
- hd-lead-mvp + hd-mentor-process; hd-langchain-apis. za-mock-interview + za-auth-db; za-demos-contracts. React / Next.js work for "React.js or similar".
- pj-jobbing, pj-my-av, pj-codingplans ("nerfed" rewritten as "weakened").
- Coursework: Distributed Systems, Foundations of Software Engineering, Software Refactoring ("maintainable software design"); Software Engineering, Algorithms, Operating Systems.

## Skipped / gaps

- Not in inventory, not claimed: Node.js (Express is listed in inventory, Node.js is not), OpenAPI Specification, Azure, private cloud, traffic-management UIs, open-source contributions.
- Java is listed as a language but no inventory bullet shows Java work; the JD's backend stack is Node.js or Java.
- nb-llm-pipeline and nb-llm-failure: LLM-heavy, weaker here than security and UI items. Research (cm-psc, cm-nl-safety): off-JD. China Unicom left off (default rule).
- Skills dropped: GCP, CI/CD (shown via Jenkins and GitHub Actions), Stripe (in a bullet), Unit Testing / TDD (redundant with pytest).

## Verification

- tectonic → 1 page, Letter 792 pt. Bottom margin 25.92 pt. Last content yMax 763.57 pt → 2.51 pt unused (passes).
- Rendered and viewed: no clipping, overlap, or empty strip.

## Critique pass

- First pass left ~33 pt empty: added codingplans. Then fixed widows: "CI." alone on bullet 1 (shortened), "Stripe" and "Grafana" alone on skills rows (dropped Stripe and GCP), and refilled with a Practices row and the feed-paging / topics / search facts in the server-driven UI bullet.
- Practices row first read "Unit Testing, pytest, TDD" (redundant): now "Git, Agile/Scrum, pytest, Jira, Claude Code".
- Opening verbs: "Built" twice (search API, jobbing); no verb more than twice.
- Weakest line: codingplans (LLM benchmarking, not full-stack). Kept as fill after full-stack inventory was used.
