# Selection — Charles Schwab, Software Development Engineer (React/.NET) (2026-124933)

## NewsBreak title
**Full-Stack Engineer Intern** — the JD calls the role "a Full Stack Engineer within Client Service & Support" and asks for "front-end and back-end applications". Heading is plain "NewsBreak" (internal tools team, not 0→1 ventures).

Header city: Mountain View, CA (Austin-only posting; rule falls back to Mountain View).

## Items used
- **nb-ownership / nb-app-store / nb-swiftui-app** → bullet 1: shipped SportsBreak ~20 days in, primary iOS (SwiftUI) engineer, sole backend author, ~6,000 installs, 1,119 peak DAU.
- **nb-fastapi-backend** → bullet 2: FastAPI + MongoDB from first commit, 89 REST endpoints, 7 CronJobs, ~1,450 offline tests gating merges in GitHub Actions CI (JD: CI/CD, RESTful APIs, well-tested code).
- **nb-catalog-cache + nb-server-driven-ui** → bullet 3: 25–30 client requests → 1 backend call; server-driven UI over 27 widget types, no App Store release for a new surface (JD: front end + back end, efficiency).
- **nb-swiftui-app (Firebase auth) + nb-dramabreak-stripe + nb-third-party-proxy** → bullet 4: Firebase sign-in (Google, Apple, email/password) with guest sessions linked in place; Stripe web checkout with signature-verified idempotent webhook as the only fulfillment; nine integrations server-side, zero third-party API credentials in the binary (JD preferred: authentication / authorization; "secure" solutions; finance employer).
- **nb-manual-broadcast** → bullet 5: manual segment-broadcast tool, used live in the World Cup, a minute before FOX (JD: "internal tools").
- **nb-eks-standup + nb-jira-process** → bullet 6: EKS on day 3 with Docker, Helm, Jenkins; started the Jira backlog; 34 contract-first API specs (JD: DevOps/CI-CD, Agile).
- **hd-lead-mvp + hd-mentor-process** → Haddee 1 (React, Next.js, Agile sprints, PR reviews, mentoring — JD: React, Agile, code reviews).
- **hd-langchain-apis** → Haddee 2 (schemas + REST APIs).
- **za-mock-interview + za-auth-db** → ZenAI 1 (React, Next.js, Supabase, PostgreSQL; auth, session, DB).
- **za-mock-interview (recruiter / user-testing iteration) + za-demos-contracts** → ZenAI 2.
- **pj-jobbing** → internal automation tool (JD: automation, reduce manual work).
- **cm-nl-safety** → fill line.
- **pj-my-av** → fill line.
- Skills: TypeScript/JavaScript/React first (JD's front-end ask), SQL databases, CI/CD tools. Both AWS certifications kept.

## Items skipped
- nb-llm-pipeline, nb-agentic-search, nb-llm-failure, nb-retired-detector: AI/LLM depth the JD does not ask for.
- nb-cronjob-outage, nb-observability: monitoring is mentioned, but the line budget went to front-end/auth/CI evidence.
- nb-live-activities, nb-ads-max, nb-dramabreak-ads, nb-morning-digest: mobile/ads detail, not relevant.
- nb-coaching-marketplace, nb-cross-dept: weaker than the chosen lines.
- cm-psc, pj-wisconsin-autonomous, pj-cs537-os, ld-ece-fellow: not relevant.
- C#, .NET Core, Angular-like JD tech: not in inventory/skills.md, not added.

## Page-fill check
- Pages: 1
- Bottom margin: 0.36 in = 25.92 pt; page height 792 pt
- Last content bottom (pdftotext -bbox yMax): 760.91 pt
- Unused height: 5.17 pt
- Visual check: rendered at 80 dpi; no empty strip, clipping or overlap; text not cramped.

## Critique pass
- First compile had 20 pt unused and widows ("pytest)." and "Stripe" alone on skills lines). Shortened the backend bullet to end at "GitHub Actions CI", removed Express (no work behind it on this page) and Pydantic from the skills row, fused the DramaBreak Stripe checkout into the auth bullet (security + payments fit a brokerage), and added the research line plus a third jobbing line to fill.
- Opening verbs: "Built" appeared three times; changed the broadcast tool bullet to "Created" and jobbing to "Developed".
- Weakest line: the Control & Learning Group research line (not related to this JD). Kept as fill; no stronger unused inventory item for a full-stack internal-tools role fits the space without repeating claims.
- Left as is: "(EKS), Helm, AWS" wraps onto a second skills line but is three items, not a widow.
- Flag: JD asks for 2+ years with C#/.NET Core; neither is in inventory, so nothing claims it.
