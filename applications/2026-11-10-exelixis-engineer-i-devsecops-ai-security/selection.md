# Selection — Exelixis, Engineer I - DevSecOps (Ai Security) (JR7119)

## NewsBreak title

**AI Engineer Intern.** The JD centers on AI work: prompts, basic agent workflows, retrieval-assisted use cases, API integrations, AI-assisted coding tools, security AI agents. That is the "AI / LLM / agents" case in the title list. Heading: plain "NewsBreak". Header city: Mountain View, CA (Alameda is SF Bay).

## JD → items

| JD ask | Items |
|---|---|
| Agent workflows, retrieval-assisted use cases, prompts | nb-agentic-search (`grounded`/`default`: fixed RAG turn 1, bounded tool loop, 5 whitelisted tools, ≤3 hops), hd-langchain-apis, pj-jobbing |
| Security controls on AI / API integrations | nb-agentic-search (server-resolved citations, model cannot author a URL), nb-third-party-proxy (LLM + embedding keys moved server-side, zero credentials in the binary), nb-dramabreak-stripe (signature-verified webhook) |
| Scoping authorization for autonomous systems | pj-jobbing (form agent never types passwords, submits only on explicit approval) — closest inventory fact; no IAM / AgentCore work claimed |
| Observability | nb-llm-failure (Langfuse traces) |
| Information-security principles, code review | nb-jira-process `audit` (closed security tickets checked against code, reopened with evidence) |
| Unit / integration / pipeline tests, troubleshoot failures | nb-fastapi-backend (~1,450 offline tests gating CI), nb-llm-failure |
| Documentation, runbooks | nb-jira-process (34 API specs, ~10,000 lines of docs) |
| Cloud, CI/CD, IaC | nb-eks-standup (Docker, Helm, Jenkins on EKS); Skills row with AWS, Terraform, GitHub Actions |
| Agile, ticketing (Jira) | hd-lead-mvp `agile`, Skills row |
| AI-assisted dev tools | Skills "Claude Code / AI coding tools", pj-jobbing, pj-codingplans |
| Responsible AI / LLM concepts | cm-nl-safety (LLMs → formal safety specs), CMU Large Language Model Systems + Machine Learning, UW Large Language Models in Practice |
| Amazon Bedrock AgentCore, agentic identity, 3 years experience | not in inventory; not claimed; flagged |

## Bullets

NewsBreak (6): nb-ownership `believable`; nb-agentic-search (`default` + server-resolved citations from `grounded`); nb-third-party-proxy + nb-dramabreak-stripe; nb-jira-process `audit` + `default` (specs, docs); nb-llm-failure; nb-fastapi-backend `believable` + nb-eks-standup stack (Docker, Helm, Jenkins).
Haddee (2): hd-langchain-apis `llm` (first: the AI work); hd-lead-mvp `agile` + hd-mentor-process.
ZenAI (2): za-mock-interview `sole` + za-auth-db; za-mock-interview iteration + za-demos-contracts `contracts` (one line).
Research (1): cm-nl-safety `default` (dropped "LuGre tire models" to fit two lines).
Projects (2): pj-jobbing (agent workflows + guardrails), pj-codingplans (rewritten without "nerfed").
Skills: AI & LLM row first, Cloud & DevOps second (Terraform for IaC); Certifications kept (AWS ties to the Bedrock ask).
Coursework: CMU Large Language Model Systems, Machine Learning, Distributed Systems; UW Large Language Models in Practice, Operating Systems, Software Engineering.

## Skipped

- nb-llm-pipeline: strong LLM work but a product alert pipeline; security and agent bullets fit the JD better, and NewsBreak is at 6.
- nb-catalog-cache, nb-server-driven-ui, nb-live-activities, nb-ads-max, nb-swiftui-app: performance / iOS work.
- nb-cronjob-outage, nb-observability: NewsBreak cap; Langfuse covers observability.
- cm-psc: control-theory safety; cm-nl-safety is the LLM one.
- pj-my-av, pj-cs537-os, pj-wisconsin-autonomous, ld-ece-fellow, china-unicom: less relevant.
- "DeepSeek / DeepInfra" dropped from Skills: it wrapped the AI row onto a second line.

## Page-fill check

- Pages: 1
- Bottom margin: 25.92 pt (0.36 in); page height 792 pt
- Last content yMax: 754.15 pt
- Unused height: 11.93 pt
- History: 13.62 pt with the AI skills row wrapping → dropped DeepSeek / DeepInfra and added a one-line second ZenAI bullet (−1.49 pt while it wrapped) → shortened it to one line (11.93 pt).
- Visual check (rendered PNG): one page, no clipping, overlap, or empty strip.

## Critique pass

- Opening verbs: "Built" opened three bullets; the backend bullet now opens with "Grew". "Built" opens two (search API, jobbing).
- Tone: codingplans "nerfed" rewritten; "demoed it" refers to the app in the prior bullet.
- Weakest line: codingplans — kept; it shows hands-on testing of LLM providers, which the JD's AI-tools asks touch. No unused inventory item is stronger for AI security.
- Gaps: no Bedrock / AgentCore, no IAM or agent-identity work, 3 years asked; flagged.
