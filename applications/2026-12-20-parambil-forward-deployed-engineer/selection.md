# Selection — Parambil, Forward Deployed Engineer

## NewsBreak title
**AI Engineer Intern** — the JD asks for "a record of building AI-first tools people use", "write agent workflows", voice agents / conversational AI, and "daily use of AI coding tools". Heading is plain "NewsBreak" (the role is customer deployment, not 0→1 venture work).

Header city: New York, NY (NYC-only, in person five days a week).

## Items used
- **nb-app-store + nb-ownership + nb-fastapi-backend** → bullet 1: shipped SportsBreak ~20 days in as primary iOS engineer and sole backend author (FastAPI, MongoDB, 89 REST endpoints); ~6,000 installs.
- **nb-agentic-search** → bullet 2: RAG on turn 1, capped tool-calling agent on follow-ups; 20/20 logged queries that used to return nothing (JD: agent workflows, conversational AI).
- **nb-llm-pipeline** → bullet 3: embeddings + LLM scoring + LLM duplicate check, 11 days of production shadow, filler 34% → 4%.
- **nb-third-party-proxy** → bullet 4: nine integrations (SportsDataIO, YouTube Data, SerpApi → "sports data / YouTube"; DeepInfra LLM + embeddings; APNs) moved server-side, zero third-party credentials in the binary (JD: extend Filevine / SmartAdvocate / Litify integrations).
- **nb-cross-dept + nb-app-store** → bullet 5: worked with legal while a release was stuck on three trademark rejections; got it approved by cutting the hero World Cup feature (JD: legal customer base; explaining fixes to non-engineers). Did not claim what legal advised (not recorded).
- **nb-llm-failure** → bullet 6: 65% failure rate traced via Langfuse to an unbounded reasoning loop; 2048-token cap sized from observed successful lengths ("treat a stuck customer as your problem").
- **hd-lead-mvp + hd-mentor-process** → Haddee 1; **hd-langchain-apis** → Haddee 2.
- **za-mock-interview + za-auth-db** → ZenAI 1; **za-mock-interview (recruiters, client iteration) + za-demos-contracts** → ZenAI 2 (JD: "in the room with users", customer-facing).
- **pj-jobbing** → AI-first tool he builds and uses daily with Claude Code.
- **pj-codingplans** → hands-on LLM provider testing (KV cache, long context, needle-in-a-haystack). Rewrote "nerfed" as "cut caching" for tone.
- **cm-nl-safety** → multi-turn LLMs mapping natural-language instructions to formal specs.
- Skills: Python and TypeScript first, SQL third (JD: "TypeScript or Python, APIs and SQL"); AI row second. Both AWS certifications kept.

## Items skipped
- pj-my-av: dropped for space; least relevant to an AI deployment role. With it the tabular Skills block moved to page 2.
- nb-catalog-cache, nb-eks-standup, nb-cronjob-outage, nb-observability: infra depth the JD does not ask for.
- nb-swiftui-app details, nb-live-activities, nb-ads-max, DramaBreak items, nb-morning-digest: mobile/ads detail.
- nb-jira-process, nb-coaching-marketplace, cm-psc, pj-cs537-os, pj-wisconsin-autonomous, ld-ece-fellow: weaker fit.

## Page-fill check
- Pages: 1
- Bottom margin: 0.36 in = 25.92 pt; page height 792 pt
- Last content bottom (pdftotext -bbox yMax): 760.91 pt
- Unused height: 5.17 pt
- Visual check: rendered at 80 dpi; no empty strip, clipping or overlap; not cramped.

## Critique pass
- First compile spilled the Skills block to page 2. Shortened bullet 1 (it ended in a one-word "installs." line), removed my-av, and later re-filled with the full jobbing line, the original Haddee API line, and codingplans.
- Bullet 5 first said the App Store "launch" was stuck; the trademark rejections came after the app was live (~May 31), so it now says "an App Store release".
- Skills AI row: a version without Hybrid Retrieval left "Code" alone on a line; restored Hybrid Retrieval so the wrap carries three items.
- Opening verbs: Built, Designed and Worked each open two bullets; none more.
- Weakest line: Control & Learning Group research; kept as fill (multi-turn LLM work is at least adjacent to agent workflows).
- Flag: no voice-agent, legal-tech, CRM or customer-facing support role in inventory; ZenAI demos/recruiter work and the legal-team bullet are the closest real evidence.
