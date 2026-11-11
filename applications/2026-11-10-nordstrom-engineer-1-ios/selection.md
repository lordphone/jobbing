# Selection — Nordstrom, Engineer 1: iOS (R-895887)

## NewsBreak title

**iOS Engineer Intern.** The JD is the customer iOS app team ("iOS app engineer to implement new functionality ... diagnose and fix defects", Swift). Heading: plain "NewsBreak" (not a 0→1 / venture JD). Header city: Mountain View, CA (Seattle-only posting, no Bay or New York option, so the default).

## JD → items

| JD ask | Items |
|---|---|
| iOS app engineer, implement features from product / UX requirements | nb-ownership (`believable`), nb-swiftui-app, nb-server-driven-ui, nb-live-activities |
| Diagnose and fix defects | nb-live-activities (push-to-start, APNs 200), nb-app-store (ATT `.onChange` rejection), nb-ads-max (dead-stripped adapters, `-ObjC`) |
| May contribute to other areas of the stack (Python, AWS, Kubernetes, Postgres) | nb-fastapi-backend (`believable`), nb-third-party-proxy |
| Write unit tests, production-ready code | nb-fastapi-backend (~1,450 offline tests, CI gate) |
| A teacher, share knowledge | hd-lead-mvp, hd-mentor-process |
| Work with product and design on end-user requirements | za-mock-interview, za-demos-contracts (user testing, client iteration) |
| Kotlin, Node, Kafka | not in inventory; not claimed |

## Bullets

NewsBreak (6): nb-ownership `believable` + 69% of iOS commits; nb-swiftui-app (43,695 lines, 233 views, 196 previews, Firebase auth Google/Apple/email, guest sessions upgraded via `link()`, 72-event Amplitude catalog); nb-server-driven-ui (27 widget types, feed paging / topics catalog / search, no App Store release, unknown kinds drop); nb-live-activities (ActivityKit + widget extension, shared scoreboard, ~380 lines removed, push-to-start / `aps.alert` / APNs 200); nb-app-store (ATT `.onChange` cold-launch fix) + nb-ads-max (NSClassFromString adapters dead-stripped, `-ObjC` proven by 0 → 2 adapter symbols); nb-fastapi-backend `believable` (89 endpoints, EKS, ~1,450 offline tests) + nb-third-party-proxy (nine integrations, zero third-party keys in the binary).
Haddee (3): hd-lead-mvp `default`/`agile`; hd-mentor-process; hd-langchain-apis `default`.
ZenAI (2): za-mock-interview `sole` + za-auth-db; za-auth-db iteration + za-demos-contracts `contracts`.
Projects (2): pj-jobbing; pj-cs537-os.
Skills: iOS row first (Swift, SwiftUI, ActivityKit, WidgetKit, APNs, Xcode, SPM, Firebase), then Mobile Tools (App Store Connect, Amplitude, AppLovin MAX, ATT / SKAdNetwork, mitmproxy); Languages; Backend & Cloud (JD names Python, React, AWS, Kubernetes, Postgres); Practices with Unit Testing; Certifications kept.
Coursework: CMU Foundations of SE, Software Refactoring, Distributed Systems. UW Mobile Computing Laboratory, Software Engineering, Algorithms.

## Skipped

- nb-llm-pipeline, nb-agentic-search, nb-morning-digest, nb-llm-failure: LLM backend work; this is an iOS client role.
- nb-catalog-cache, nb-eks-standup, nb-cronjob-outage, nb-observability: backend / infra; one backend bullet is enough for "may contribute to other areas".
- nb-manual-broadcast, nb-dramabreak-*, nb-coaching-marketplace, nb-jira-process, nb-cross-dept: lower fit than the picked lines.
- research (cm-*), pj-my-av, pj-codingplans, pj-wisconsin-autonomous, ld-ece-fellow: not iOS.

## Constraints

- No iOS test target existed (nb-swiftui-app); the unit-test claim is only on the backend bullet.
- JD "would love" 1+ years of professional experience; he has internships only. Flagged.

## Page-fill check

- 1 page. Bottom margin 0.36in (25.92 pt) → content limit 766.08 pt. Last content yMax 754.93 pt. Unused 11.15 pt.
- Rendered at 80 dpi: no empty strip, clipping, or overlap.

## Critique pass

- Weakest line: OS coursework (C, not Swift). Kept as fill; no stronger unused iOS item fits without repeating claims.
- Opening verbs: Shipped ×2, Designed ×2, Built ×2; renamed the SwiftUI bullet to "Developed" and jobbing to "Created" to keep Built at two.
- Skills: dropped Amplitude from the iOS row to stop a one-word wrap, then added a Mobile Tools row (App Store Connect, Amplitude, AppLovin MAX, ATT / SKAdNetwork, mitmproxy) to fill the page.
- Widows: Haddee lead bullet rewritten so its second line is not "App Engine."; "Firebase Auth" → "Firebase" to stop "Auth" wrapping.
