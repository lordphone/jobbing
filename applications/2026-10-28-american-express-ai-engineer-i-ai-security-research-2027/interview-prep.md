# First-round prep — American Express AI Engineer I, AI Security Research (Toronto, 26015465)

**HireVue digital interview. Due Mon Nov 23, 2026, 12:00 PM EST (9:00 AM PT). No extensions.**
Link: https://aexp.hirevue.com/interviews/Pd2jpby-7dye59/ · ~40 min · essays, multiple choice and recorded video answers, technical and behavioral.
Contact if something breaks: Zharia Woodards, Associate Talent Acquisition Partner (email in the Nov 20 invite).

Note: this is the **AI Security Research** role, not the Software Engineer I Toronto posting from Nov 16. The resume sent here titles NewsBreak **AI Engineer Intern**, so say that title.

## Format and tactics

- Do it on a laptop, not the phone. Coding or whiteboard parts need a desktop browser.
- Run the system check and the practice question first. Good light, camera at eye level, quiet room.
- Video answers usually give ~30 s to think and 1–3 min to answer, and sometimes allow a retake. Use the thinking time to pick the story and the one number, not to write a script.
- Structure every video answer as: situation in one sentence, what **I** did (most of the time), result with a number, one-line takeaway. Stop when you're done. Don't fill the clock.
- Essays: short paragraphs, plain words, one concrete example. No semicolons.
- Multiple choice: don't overthink it. Budget the time and skip and return if the tool allows.
- Your recording is shared with several hiring teams, so keep answers general enough to make sense to any ETS team, with security as the angle.

## What they're screening for (from the JD)

- Build and evaluate AI applications: LLM apps, agents, tool calling, RAG, workflow orchestration, in Python.
- Research mindset: experiments, benchmarking, analyzing results, writing up findings.
- Security sense: threat modeling, secure coding, vulnerability management, cloud security, responsible AI.
- Fundamentals: data structures, algorithms, OOP, APIs, testing, debugging, Git.
- Collaboration with security engineers and researchers. Ownership, attention to detail.
- Amex culture: a strong risk mindset, trust, security, service. Their Blue Box Values include "Do What's Right" and "Customers".

## Tell me about yourself (~60–90 s)

- I'm finishing an M.S. in Software Engineering at CMU in May 2027, after a double B.S. in CS and Computer Engineering at UW–Madison.
- This summer I was an AI Engineer Intern at NewsBreak, on a small team building a sports app called SportsBreak from zero. I was the sole backend author and shipped it to about 6,000 installs.
- Most of my work was LLM systems in production: a search API with a capped tool-calling agent and citations the model can't make up, and a personalized alert pipeline I ran in production shadow for 11 days before it sent anything.
- Before that I led an 8-intern team at Haddee, and was the sole engineer at ZenAI, an LLM mock-interview startup.
- Bridge: what I like most is making AI trustworthy enough to run where mistakes are costly. Security at a bank like Amex is about as costly as it gets.

## Why American Express / why this team

- AI security research is where my interests meet: building LLM systems, then measuring them and constraining what they can do.
- At NewsBreak the decisions I'm proudest of were about trust: citations resolved on the server so the model can't invent a source, hard caps on agent hops and tool calls, and 11 days of shadow evaluation on real traffic before anything reached a user.
- Amex runs on trust and a strong risk mindset. Testing new AI tools before they're trusted in production is the part of the job I want.
- Don't claim you're a cardholder or use Amex products (inventory doesn't say so).

## Stories to have ready

| They ask | Lead with | Key numbers |
|---|---|---|
| An AI / LLM project you built | `nb-agentic-search` | deterministic RAG on the first turn, then a capped agent (5 tools, ≤3 hops), server-resolved citations, fixed 20/20 logged queries that used to return nothing |
| Evaluating / benchmarking / experiments | `nb-llm-pipeline` + `retired-detector` | detector deleted after 19 h of shadow data (stories 15 h old at p50, 20/26 alerts >6 h stale). Rebuilt as LLM scoring + gate, 11 days in shadow on 4,100+ decisions, filler 34% → 4% |
| Security / secure coding | `nb-third-party-proxy` | moved nine third-party integrations server-side so the iOS binary ships zero third-party credentials. Bonus: rolled back the ESPN proxy after 2.5 h because a keyless API gained nothing from it |
| Attention to detail / doing the right thing | `nb-jira-process` (audit) | spot-checked two closed security tickets against the code, found the fixes absent, reopened them with line-level evidence, and wrote "a status field is not evidence of a code change" into the team doc |
| Hardest bug / debugging | `nb-llm-failure` | another team's pipeline, 65% failure rate. Langfuse traces showed an unbounded reasoning loop hitting the 16,384-token ceiling. Sized a 2,048-token cap against p95 1,197 tokens |
| Infra / cloud debugging | `nb-eks-standup` | service up on production EKS on day 3. DNS → TLS → admission-policy chain blocking iOS clients on public networks |
| Working with AI coding tools | `agent-cache` | agent-written cache keyed per user, hit rate zero, 13.2 MB per user. Re-keyed on content, 78× smaller, 9.0 → 0.89 ms |
| Mistake / failure | `retired-detector` | net −882 lines, deleted 2 days after writing it |
| Leadership / teamwork | `hd-lead-mvp` | 8 interns, Agile sprints, PR reviews, shipped on GCP App Engine |
| Research | CMU Control & Learning Group | multi-turn LLMs mapping natural-language instructions to formal safety specs, plus Bayesian estimators for road-friction adaptation |
| Side project / curiosity | `codingplans` | bought Z.AI, MiniMax and Kimi plans, benchmarked KV caching, long context and needle-in-a-haystack to expose nerfed caching and quantization |

Don't use the same story twice in one interview. Plan: search agent for the project question, the security tickets for detail or integrity, the LLM failure for debugging, the retired detector for a mistake.

## Security angle on your own work (for "how would you secure an AI system")

Ground answers in what you did, then generalize:
- **Least privilege for agents:** your agent had a fixed set of 5 tools, ≤3 hops and capped calls. A security agent should get read-only tools by default and humans should approve anything that writes.
- **Don't trust model output as fact:** citations resolved on the server, not written by the model. Same idea for security findings: link every finding to evidence the model can't fabricate.
- **Secrets:** no third-party credentials in the client binary. Keys stay server-side behind your own API.
- **Evaluate before trusting:** production shadow mode, hand-graded outputs, then launch. For a threat-detection model, measure false positives and false negatives on real data before it pages anyone.
- **Verify, don't assume:** reopening the security tickets. A closed ticket isn't proof the fix shipped.
- **Bounded cost / DoS:** the token cap on the runaway reasoning loop. Unbounded LLM loops are a reliability and cost risk.

## Quick technical refresher (multiple choice / short technical)

General knowledge, not inventory claims. Skim, don't cram.

- **LLM security (OWASP Top 10 for LLM apps):** prompt injection (direct and indirect, e.g. instructions hidden in a retrieved web page or document), insecure output handling (treating model output as trusted code or SQL), training data poisoning, sensitive data disclosure, excessive agency (too many tools or permissions), overreliance, model denial of service, supply chain (untrusted models or plugins).
- **Mitigations:** separate instructions from data, allowlist tools, least privilege, human-in-the-loop for destructive actions, output validation, rate and token limits, logging and tracing, red-teaming.
- **Classic AppSec (OWASP Top 10):** injection (SQL, command), broken access control, broken auth, XSS, SSRF, security misconfiguration, vulnerable dependencies. Parameterized queries, input validation, output encoding.
- **Core concepts:** CIA triad, authentication vs. authorization, hashing vs. encryption (salted bcrypt/argon2 for passwords), symmetric vs. asymmetric, TLS, threat modeling (STRIDE: spoofing, tampering, repudiation, info disclosure, DoS, elevation of privilege), CVE and CVSS, defense in depth, zero trust.
- **RAG and embeddings:** chunking, vector similarity (cosine), top-k retrieval, reranking, hallucination vs. grounding. Your own finding: embeddings were the wrong tool for entity resolution.
- **ML evaluation:** precision, recall, F1, false positive vs. false negative tradeoff (in security, alert fatigue vs. missed threats), ROC/AUC, train/validation/test split, overfitting, class imbalance.
- **Python and DSA:** list/dict/set complexity, hashing, two pointers, sliding window, BFS/DFS, heaps, sorting complexities, Big-O. Mutable default arguments, shallow vs. deep copy (your cache story), generators.

## Gaps to think through once, out loud

- Conflict or disagreement with a teammate — no story in the bank. Closest: the security-ticket audit, but only if you can say how the conversation went.
- "Why security?" — the inventory has no security course or certification beyond the work above. Lean on the NewsBreak security decisions and the research mindset. Don't claim security coursework.
- `retired-detector`: why corroboration seemed right at first.
- `agent-cache`: why the tests didn't catch it.
- "Where do you see yourself in 5 years?" — keep it to growing into an engineer who builds AI systems that teams can trust in high-stakes settings.

## Logistics (if an essay or form asks)

- M.S. graduation May 2027. Earliest start May 15, 2027.
- Canadian citizen: eligible to work in Canada, no sponsorship needed.
- Toronto hybrid is fine. Willing to relocate.
- Salary: posted $82,000 – $124,000 + bonus. Don't name a number unless forced. If forced, say within the posted range.
