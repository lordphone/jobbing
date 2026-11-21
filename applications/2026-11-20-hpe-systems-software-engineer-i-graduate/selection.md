# HPE — Systems / Software Engineer I Graduate (1214972) — selection

## NewsBreak title
Software Engineering Intern — JD title is "Systems / Software Engineer"; no security or systems title on the list. Heading plain "NewsBreak". Header Mountain View, CA (Sunnyvale onsite, Bay).

## Used
- nb-fastapi-backend + nb-ownership: Python backend from first commit, sole backend author, ~1,450 offline tests, ruff / pyright / pytest ("Python")
- nb-third-party-proxy: shipped binary contains zero third-party API credentials ("product security features", keys)
- nb-dramabreak-stripe: signature-verified webhook as the only trusted fulfillment, idempotent ("software signing" adjacent: signature verification)
- nb-jira-process (audit): reopened two closed security tickets with line-level evidence ("security engineering", "code provenance")
- nb-eks-standup: production EKS on day 3, two-stage amd64 image after the pymongo C extension SIGILLs on arm64 ("different CPU architectures", Linux)
- nb-ads-max: linker dead-stripping, -ObjC fix proved by binary delta and symbol count (binary-level debugging)
- hd-lead-mvp + hd-mentor-process, hd-langchain-apis
- za-mock-interview + za-auth-db (authentication), za-demos-contracts (fill)
- cm-psc: long-term safety guarantees for stochastic systems
- pj-cs537-os: xv6 syscall entry points and clone wrapper across the user/kernel boundary, C pthreads ("Linux and FreeBSD kernel", "C/C++")
- pj-wisconsin-autonomous: encoders, voltage-to-frequency converters, Jetson (hardware)
- Skills: C first, Python; Systems row with Linux, Docker, Kubernetes, Helm, Jetson, mitmproxy
- Coursework: Operating Systems, Computer Architecture first

## Skipped
- LLM pipeline, agentic search, iOS feature items: not security / systems; NewsBreak capped at 6
- pj-cs537-os does not claim the kernel clone implementation (teammate's) or join (stub)

## Fit gaps (not claimed)
TPM 2.0, devID, secure boot, Hardware Root of Trust, key signing infrastructure, post-quantum signatures (ML-DSA), FreeBSD, kernel development beyond xv6 coursework, C++, Rust. Weak fit overall.

## Page-fill check
- Compiled with tectonic: 1 page. Bottom margin 25.92 pt (0.36 in), last-content yMax 760.89 pt, unused height 5.19 pt (pass, 0–12).
- Visual check (pdftoppm, 110 dpi): no empty strip, clipping, overlap, cramped text, or bullet widows.
- No changes needed.

## Critique pass
- Spot-check bullet was ~1.03 lines (widow); added the team-doc rule from inventory
- Removed "POSIX threads" from Skills (not in skills.md)
- Added the one-line ZenAI contracts bullet as fill
- Opening verbs: Built ×2 (backend, ZenAI)
