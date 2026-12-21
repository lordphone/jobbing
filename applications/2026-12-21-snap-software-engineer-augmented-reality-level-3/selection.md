# Selection — Snap, Software Engineer, Augmented Reality, Level 3 (R0047766)

## NewsBreak title
**Software Engineering Intern** — default for a general SWE JD; the title is "Software Engineer, AR", not iOS / Swift, so iOS Engineer Intern does not apply. Heading is plain "NewsBreak".

Header city: Mountain View, CA (LA / San Francisco / Sunnyvale; Bay allowed).

## Items used
- **nb-ownership + nb-app-store + nb-swiftui-app** → NB 1: SportsBreak shipped ~20 days in, primary iOS engineer (69% of iOS commits), sole backend author, ~6,000 installs, 1,119 peak DAU (JD: user-facing apps).
- **nb-swiftui-app + nb-app-store (ATT)** → NB 2: 43,695-line SwiftUI app, Firebase auth with guest sessions upgraded via link(); ATT rejection fixed (onChange skips initial value) (JD: "integrating with native/OS services, system-level features, and platform APIs"; "modern UI frameworks").
- **nb-live-activities** → NB 3: ActivityKit Live Activities + widget extension sharing ScoreboardKit (~380 lines removed); iOS drops a start push with no aps.alert while APNs returns 200 (system-level features).
- **nb-server-driven-ui** → NB 4: 27 widget types, new surface without App Store release, unknown kinds dropped (JD: influence API design with platform teams; UI systems).
- **nb-ads-max** → NB 5: NSClassFromString-loaded adapters dead-stripped by the linker, -ObjC fix proven by +7.5 MB binary delta and 0 → 2 symbols (native toolchain depth).
- **nb-fastapi-backend + nb-catalog-cache** → NB 6: 89 endpoints on EKS; World feed 25–30 requests → one call (JD: real-time apps that interface with external services).
- **hd-lead-mvp + hd-mentor-process** → Haddee 1; **hd-langchain-apis** → Haddee 2 (cross-discipline collaboration).
- **za-mock-interview + za-demos-contracts** → ZenAI: UI iterated from user testing.
- **pj-my-av** → real-time prediction from video with streaming inference.
- **pj-wisconsin-autonomous** → real-time data to onboard NVIDIA Jetson (resource-constrained hardware).
- **pj-cs537-os** → C, pthreads, xv6 syscalls (systems fundamentals). No speedup or kernel ownership claimed.
- **pj-jobbing** → AI in the engineering workflow (JD preferred).
- Coursework: Mobile Computing Laboratory, Computer Architecture, Operating Systems first. Skills: Swift / TypeScript / JavaScript lead; Apple row second. Both AWS certifications kept.

## Items skipped
- nb-llm-pipeline, nb-agentic-search, nb-morning-digest, nb-llm-failure: LLM backend work, weaker for an AR client role.
- nb-eks-standup, nb-cronjob-outage, nb-observability, nb-third-party-proxy, DramaBreak items, nb-jira-process: weaker fit.
- cm-psc, cm-nl-safety, pj-codingplans, ld-ece-fellow: weaker fit.
- No 3D engine, Unity, Unreal, Lens Studio, Three.js, C++, shaders or 3D-math experience in inventory; nothing claimed.

## Page-fill check
- Pages: 1
- Bottom margin: 0.36 in = 25.92 pt; page height 792 pt
- Last content bottom (pdftotext -bbox yMax): 761.46 pt
- Unused height: 4.62 pt
- Visual check: rendered at 80 dpi; no empty strip, clipping or overlap; not cramped.

## Critique pass
- First compile left 72 pt empty; added the ATT fix to the SwiftUI bullet (dropped the analytics catalog), the second Haddee bullet and the OS coursework project.
- Removed a draft "design hand-offs" phrase from Haddee (not in inventory) and a first-person agent-review claim from jobbing (that fact is for written answers only); changed "home-screen widget" to "widget extension" to match the fact.
- Opening verbs: "Built" opened five bullets; changed to Developed / Designed so none opens more than two.
- Weakest line: FastAPI backend bullet for an AR client role; kept because it shows real-time work with external services and nothing unused is stronger.
- Fit flag: the minimum requirement of real-time 3D interactive application experience is not in inventory.
