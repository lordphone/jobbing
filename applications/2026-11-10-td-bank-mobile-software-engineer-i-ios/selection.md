# Selection — TD Bank, Mobile Software Engineer I (iOS) (R_1520654)

## NewsBreak title

**iOS Engineer Intern.** The JD is a native iOS role ("Junior/Intermediate iOS developer", Swift, SwiftUI, SPM). Heading: plain "NewsBreak". Header city: Toronto, ON (Canada-only posting).

## JD → items

| JD ask | Items |
|---|---|
| Production apps with SwiftUI | nb-ownership (`believable`), nb-swiftui-app (43,695 lines, App Store) |
| REST APIs, auth flows, secure mobile practices | nb-swiftui-app (Firebase auth: Google + Apple + email, guest-first anonymous upgrade), nb-third-party-proxy (zero third-party credentials in the binary) |
| Reusable UI components, error handling | nb-server-driven-ui (31 renderers / 27 widget types, unknown kinds dropped) |
| Apple ecosystem: push, widgets | nb-live-activities (ActivityKit, widget extension, shared scoreboard module, APNs start-push finding) |
| Modern SwiftUI behavior, App Store delivery | nb-app-store (three trademark rejections, ATT `.onChange` initial-value fix) |
| SPM, modular dependencies/frameworks, troubleshooting | nb-ads-max (dead-stripped adapters, `-ObjC`), nb-dramabreak-ads (invalid `Package.resolved` unblocked SPM) |
| Mentor juniors, PR reviews, Git | nb-jira-process (onboarded second engineer), hd-lead-mvp `agile` + hd-mentor-process |
| Testing, CI/CD | Skills (Unit Testing, GitHub Actions, CI/CD); no iOS test target exists, so no iOS testing claim |
| Concurrency / thread-safety | pj-cs537-os (pthreads, mutex, condition variables) |
| Combine, Swift Concurrency, WKWebView/SSO, accessibility, Instruments, Apple Pay | not in inventory; not claimed |

## Bullets

NewsBreak (6): nb-ownership + nb-swiftui-app (43,695 lines, primary iOS engineer, ~6,000 installs, 1,119 peak DAU) + nb-jira-process (onboarded second engineer); nb-ads-max (`NSClassFromString`, `-ObjC`) + nb-dramabreak-ads (`Package.resolved`, DramaBreak linked); nb-swiftui-app auth + nb-third-party-proxy; nb-server-driven-ui; nb-live-activities; nb-app-store.
Haddee (2): hd-lead-mvp `agile` + hd-mentor-process (full); hd-langchain-apis `llm`.
ZenAI (2): za-mock-interview `sole` + za-auth-db; iteration + za-demos-contracts `contracts`.
Projects & leadership (3): pj-cs537-os (thread-safety), pj-jobbing, ld-ece-fellow.
Skills: iOS row first (SwiftUI, ActivityKit, WidgetKit, APNs, SPM, App Store Connect); Practices second (Git, REST APIs, Unit Testing, GitHub Actions, CI/CD). Swift leads Languages. Certifications kept.
Coursework: CMU Foundations of SE, Software Refactoring, Distributed Systems. UW Mobile Computing Laboratory, Operating Systems, Software Engineering, Algorithms.

## Skipped

- nb-fastapi-backend, nb-catalog-cache, nb-eks-standup, nb-cronjob-outage, nb-llm-*: backend/infra/LLM; this is a client role. Firebase / FastAPI / Kubernetes kept in Skills.
- nb-swiftui-app analytics catalog, nb-morning-digest, nb-manual-broadcast: lower fit than the picked iOS lines.
- nb-swiftui-app codebase stats (233 views, 12 view models, 196 previews): tried as a bullet; replaced by the SPM / linker bullet, which answers "SPM and managing modular dependencies" with work rather than counts.
- research (cm-*), pj-my-av, pj-codingplans, pj-wisconsin-autonomous: not iOS.
- Removed in fitting: Xcode, Firebase Auth / Sign in with Apple (Firebase moved to the Backend row), Server-driven UI, Amplitude, Next.js from Skills.

## Constraints

- No iOS test target and no iOS CI existed; nothing claims iOS unit/UI tests or coverage.
- "Swift Concurrency" and "Combine" are not in inventory; not claimed. MVVM not named (12 view models exist, but the bullet using them was cut).
- JD asks 1–3 years of professional iOS experience; he has one internship as primary iOS engineer. Flagged.

## Page-fill check

- 1 page. Bottom margin 0.36in (25.92 pt) → content limit 766.08 pt. Last content yMax 754.74 pt. Unused 11.34 pt.
- Rendered at 80 dpi: no empty strip, clipping, or overlap; no Skills row wraps.

## Critique pass

- Started over the page (−0.08 pt), with wrapped iOS / Practices / Backend Skills rows and a "protocols." widow in Haddee. Trimmed Skills to one line each, then restored the full mentoring clause (JD: mentor juniors) to fill.
- Opening verbs: "Built" opened three bullets (two NB + OS project); swapped the codebase-stats bullet for the SPM bullet ("Migrated") and changed the OS project to "Wrote". Now Shipped ×2, Built ×2, others once.
- Bullet 1 "end." widow fixed by moving onboarding before the semicolon.
- `Package.resolved` wording kept to the fact (invalid for six weeks; the fix unblocked SPM for the team).
- Weakest line: ECE Leadership Fellow (non-technical). Kept: no unused inventory item is closer to an iOS JD, and it backs the JD's communication ask.
- Numbers: one or two per bullet; 43,695 lines, ~6,000 installs and 1,119 peak DAU appear once each.
