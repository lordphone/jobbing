# System Design prep: Brain Co. AI Product Engineer, 2027 New Grad

**Round 3 of 6. Not scheduled yet. Interviewer: Shaheen Alemi, AI Product Engineer.**
Tech 1 (coding, Nov 30, with Leo Gretzinger): passed.

## TL;DR

- 45–60 minutes of live design on a whiteboard you choose (FigJam, Miro, Excalidraw or Google Docs), plus a shared Google Doc. **Share your screen throughout.**
- They grade six things: **requirements gathering, tradeoffs, pragmatism (start simple), data modeling, path to production, communication**. They say outright they are **not** looking for Google-scale or fully secure designs.
- The most likely prompt, inferred from what they build: **"Design a system that takes in documents (claims, permits, prior-auth requests), extracts what matters with an LLM, and gets a decision made, with humans reviewing what the AI isn't sure about."** Prepare that one deeply (section 3A). The other four in section 3 are variations on it.
- Your edge: you've actually shipped this shape. The alert pipeline went through shadow mode, gating, caps and a decision log. Search had graceful degradation and server-side citations. Use those as "here's what I did when X," not as a recital.

---

## 1. Format (from your candidate portal: the only confirmed source)

| Time | What happens | What they want |
|---|---|---|
| 3–5 min | Intro | Short. Same 60-second intro as Tech 1. |
| 5–10 min | Clarify + scope | **3–5 questions before drawing anything:** scale, users, constraints, existing infrastructure, definition of done. Say out loud what's in and out of scope. |
| 25–30 min | Design | Simplest working design first, then add complexity. Label components, data flows, APIs and storage. Explain each decision as you make it. |
| 10–15 min | Deep dive | One area in depth: tradeoffs, failure modes, how you'd evolve it. |
| 10–15 min | Q&A | Your questions (section 7). |

**Their 5-step structure** (use it as your skeleton): **Clarify → Scope → Start simple → Layer in reality (failures, queue, cache, retry) → Path to production (ship first, monitor).**

**Lines from the portal to take literally:**
- "I'd use a relational DB here because the data is structured. If write volume increased I'd revisit." **Commit, give the reason, name the trigger that would change your mind.**
- "I don't know, but here's how I'd approach finding out" is a strong signal. Saying that beats bluffing.
- Talk about failure modes: a service goes down, a queue backs up, a third-party API times out.
- It's a conversation, not a monologue. Check in: "Does this match what you had in mind, or should I go deeper on X?"

**Set up before the call:** pick **Excalidraw** (no login, fast, readable). Test it while sharing your screen. Have a blank Google Doc ready for notes and requirements.

---

## 2. What's known about Brain Co.'s architecture

**Public info is thin. Be careful what you claim.**

- **Confirmed (job postings, your JD):** the role is full cycle and customer-facing. You define the spec with customers, build from zero, deploy, then monitor and tune with customer engineers and subject-matter experts. Platform postings list Python, TypeScript, Go, Kubernetes, Terraform, Temporal, REST/gRPC, event-driven services, AWS/Azure/GCP, and regulated and air-gapped customer deployments.
- **From their own site and blog (read Nov 20, notes in `interview-prep.md`; the research workflow could not re-verify them):**
  - Atlas has a Knowledge Builder, a Decision Engine (findings linked to evidence), an agent runtime and a per-task model router.
  - Mission Control tracks quality against experts, cost per task and human review.
  - Their posts favour deterministic pipelines over free-roaming agents when the rules are fixed, confidence-based "staged autonomy" for permitting, and LLM-written rules checked against expert rules.
- **Unknown:** their databases, queue technology, eval tooling, and how air-gapped deployments work. No public reports of their design prompts exist.

**How to use it:** design *in their style* (deterministic where possible, evidence-linked findings, humans on uncertain or costly decisions, measured against experts) without claiming to know their internals. Asking about them is fine: "Do you already have a queue or workflow engine like Temporal in the stack, or am I choosing?"

---

## 3. Likely prompts and reference designs

Ordered by likelihood (inferred). 3A is the core, and B–E reuse most of it.

### 3A. Document intake → extraction → decision, with human review ★ prepare this one cold

*"A state agency gets 5,000 permit applications a week as PDFs. Design a system that extracts the key fields, checks them against the rules, and routes each application."* It could equally be insurance claims or prior-auth requests.

**Clarifying questions (pick 4–5):**
1. **Volume and latency:** how many documents a day, and does anyone wait on the result (seconds) or is it a batch (hours)? → this decides sync vs async.
2. **Document types:** scanned or digital PDFs? How many form types? Handwriting? → this decides whether you need OCR.
3. **Who uses the output, and what's the cost of a wrong answer?** Auto-approve allowed, or a human signs every decision? Are denials allowed without a human? (In prior auth, regulators restrict AI-only denials.)
4. **Existing systems:** where do documents arrive (email, portal, SFTP)? Where do results go (their case management system, a database, an API)?
5. **Constraints:** data residency, can documents go to a hosted model or must it run in their environment, PII rules, audit requirements.
6. **Definition of done for v1:** which fields, what accuracy, what share handled automatically?

**Scope statement:** *"I'll design ingestion, extraction, validation, routing and the review queue. I'll note where auth, the reviewer UI and the downstream integration fit, but won't design them in detail."*

**v1, the simplest thing that works** (draw this first):

```
 upload/API ──▶ [Ingest API] ──▶ object storage (raw PDF)       Postgres
                     │                                         ┌──────────────┐
                     └─▶ jobs table (status=received) ────────▶│ documents    │
                                                               │ extractions  │
 [Worker] polls jobs ─▶ OCR/parse ─▶ LLM extract (schema) ─▶   │ findings     │
                     ─▶ validate + rules ─▶ route ───────────▶ │ reviews      │
                                                               │ audit_log    │
            auto-accept ──▶ downstream system                  └──────────────┘
            needs review ──▶ [Review UI] ──▶ reviewer decision ──▶ downstream
```

Say: *"For 5,000 a week, one Postgres database with a jobs table and a couple of workers is enough. That's under one document a minute on average. I'm not adding Kafka for that."*

**Then layer in reality:**

| Concern | Decision | Why / tradeoff |
|---|---|---|
| **Sync vs async** | Async: return a `document_id` immediately, process in the background, notify or poll for status | OCR + LLM can take 10–60 s and fail. Never hold an HTTP request open on a third-party model. |
| **Queue** | Start with a Postgres jobs table (`SELECT … FOR UPDATE SKIP LOCKED`). Move to SQS or Temporal if volume or step count grows | Fewer moving parts. Job state lives in the DB anyway. "I'd revisit at roughly 100k/day, or if steps need long waits for humans; that's what Temporal is good at." |
| **Stages** | ingest → classify → OCR → extract → validate → route, each **retryable on its own**, with artifacts saved per stage | A failure in extraction doesn't redo OCR. You can rerun just extraction when the prompt changes. |
| **Idempotency** | Key by content hash plus stage, and skip if the artifact already exists. Duplicate uploads reuse the earlier result | Retries and worker crashes don't double-process or double-notify. |
| **LLM call reliability** | Timeout sized from measured p95, retry only 429/5xx with backoff and jitter (about 2 attempts), keep a fallback model, and actually test the fallback | Never retry 400s. An untested fallback hides bugs. Your story: the 65% failure rate with no token cap, and the 402 swallowed by a bare `except`. |
| **Structured output** | Schema per document type. Validate types, then business rules (dates in range, totals add up). On failure, one retry with the error fed back, then send to human review | A valid schema isn't a correct answer. Keep schemas small, or extract per section. |
| **Deterministic decision** | The LLM **extracts**, deterministic rules **decide** | Explainable, testable and auditable. Brain Co.'s own blog: a deterministic pipeline beat an agent loop. |
| **Confidence routing** | Per-field thresholds by risk: high → auto, medium → review with the value pre-filled and the source highlighted, low or failed validation → manual. Thresholds are set per field (a dollar amount needs a higher bar than a phone number) | It trades automation rate against error rate, and that's a business decision, so ask. Raw model confidence is a weak signal. Combine it with validation results and agreement between checks. |
| **Provenance** | Every extracted field stores page, bounding box or snippet, model and prompt version | A reviewer can check it in one click, and auditors can trace any decision. |
| **Human review queue** | A `reviews` table, assigned by priority (SLA age, risk). Reviewer corrections are saved as ground truth | Humans never block the pipeline. Corrections become your eval set. |
| **Audit** | Append-only `audit_log`: who/what, when, input hash, model and prompt version, output, decision | A regulator asks "why was this denied?" and you answer from one table. |
| **PII** | Encrypt at rest, role-based access to the review UI, redact before logging, keep raw files in the customer's region or environment | Mention it, don't design it, unless asked. |

**Data model** (draw it as 4–5 boxes):

```
documents   (id, source, content_hash UNIQUE, storage_uri, doc_type, status, received_at)
extractions (id, document_id FK, field, value, confidence, page, bbox, model, prompt_version, created_at)
findings    (id, document_id FK, rule_id, passed, reason, evidence_extraction_id FK)
reviews     (id, document_id FK, assignee, status, priority, decision, corrected_values JSONB, decided_at)
audit_log   (id, entity, entity_id, action, actor, payload JSONB, at)   -- append-only
indexes: documents(status, received_at) for the worker queue; reviews(status, priority) for the reviewer queue; documents(content_hash) for dedupe
```

*"Postgres because the data is relational and I want transactions across status changes. Raw files go in object storage, not in the DB. JSONB for fields that vary by document type. I'd only add a vector DB if we need semantic search over policies (prompt 3C)."*

**Failure modes, if the interviewer doesn't raise them, raise them yourself:**
- **LLM provider down or rate-limited:** jobs stay `pending`. Retries with backoff, then the fallback model. The status page shows "delayed", and nothing is lost because state lives in the DB.
- **Queue backs up** (a Monday spike): it's async, so users only see latency. Watch queue age, add workers, and prioritize by SLA.
- **Bad document** (encrypted, corrupt, wrong type): no endless retries. Send it to a dead-letter or `needs_manual` state with the reason.
- **The model quietly gets worse** (provider update, new form version): caught by a weekly eval on the golden set and by tracking reviewer override rate.
- **A worker crashes mid-job:** a lease or heartbeat lets another worker pick it up, and idempotency makes the rerun safe.

**Path to production** (your strongest part, because you've done it):
1. **Golden set:** about 200 documents labelled by the customer's experts. Measure per-field precision and recall, and count hallucinated values separately from missed ones.
2. **Shadow mode:** run on live traffic while humans keep doing the work, and compare. *"At NewsBreak I ran the alert pipeline in production shadow for 11 days, on 4,100+ decision rows, before it sent a single push."*
3. **Staged autonomy:** start with 100% human review with the AI pre-filling fields. Widen auto-accept per field as measured accuracy earns it.
4. **Monitor:** straight-through rate, review rate, reviewer override rate, queue age, p95 latency, cost per document, error rate by stage.
5. **Ship first:** one document type, one customer team, end to end. Not every form type at once.

**Deep-dive answers to have ready:**
- *"How do you set the thresholds?"* → from the golden set: choose per-field thresholds to hit a target precision, then watch override rates and adjust. It's a business decision, so I'd agree it with the customer.
- *"Cost is too high."* → cache by content hash, a cheap model first with escalation to a bigger one on low confidence (their model router does this), only extract fields the rules need, batch where latency allows, cap output tokens.
- *"Now 50× the volume."* → move the queue to SQS/Kafka, scale workers horizontally per stage, read replicas for the review UI, partition jobs by tenant. Most of the design doesn't change, and that's the point of staged queues.
- *"Customer requires air-gapped / on-prem."* → self-hosted model behind the same interface (a model gateway), no external calls, everything deployed with the same Helm/Terraform. That's why the LLM sits behind one adapter. (You've done vLLM serving, which you can mention briefly.)

### 3B. Prior-authorization review system

Same pipeline as 3A, plus:
- **Inputs:** the request form plus clinical notes plus the member's coverage. **Rules:** the payer's medical-necessity criteria.
- **The LLM extracts clinical facts and drafts a rationale with citations into the notes. Deterministic criteria decide.**
- **Auto-approve is allowed when every criterion is met with evidence. A denial always goes to a clinician.** Regulators restrict AI-only denials, so say that unprompted.
- SLA matters (urgent requests have tight turnaround), so the review queue is prioritized by deadline.
- Monitor appeal and overturn rates as a quality signal.

### 3C. RAG / Q&A over policy documents with citations

*"Caseworkers ask questions about a 500-page policy manual."*
- Ingest → chunk by section (keep headings and page numbers) → embed → store in **Postgres + pgvector** (fine at this size, one fewer system) plus keyword search → **hybrid retrieval, fused with RRF** → answer with **citations resolved by the server**.
- **Your story:** the search API. Fixed RAG on the first question, a capped agent only on follow-ups (≤3 hops, ≤4 calls per hop, 45 s). The model emits only `[n]` and the server maps it to the source, so it can't invent a URL. An evidence floor means it says "I don't know" when retrieval is weak. When one retrieval leg fails, the answer degrades to the surviving legs.
- Evals: a question set with expert answers, citation accuracy, and an "answered when it shouldn't have" rate.
- Updates: re-embed only the changed sections, and keep the policy version on every answer for audit.

### 3D. Eval and monitoring for LLM features ("Mission Control"-like)

- Log every LLM call: input hash, prompt version, model, output, latency, tokens, cost, and the eventual human outcome.
- **Offline:** a golden set per task, run on every prompt or model change in CI, so a regression blocks the deploy.
- **Online:** reviewer override rate, sampled human grading, drift alerts, cost per task.
- **Your story:** hand-grading showed that filler and real news both scored 89–90, so a numeric score alone couldn't work and you added a categorical gate. Filler went 34% → 4%. Also: Langfuse traces found the runaway token loop.

### 3E. Case or workflow management, or notifications

- A state machine per case (submitted → in review → needs info → approved or denied) in Postgres, with an append-only transition history, SLA timers from a scheduler, and an assignment queue.
- Notifications: outbox pattern (write the event in the same transaction, a worker sends it), idempotent sends, rate caps per user.
- **Your story:** alert caps (2 per day, 1 per topic) that held over 11,745 user-days with zero violations, quiet hours that drop rather than defer, and a decision log of why each item fired or didn't.

---

## 4. Storage and infrastructure choices (one-liners to commit with)

These are standard practice, not from the research.

| Need | Default | Revisit when |
|---|---|---|
| Structured records, status, reviews | **Postgres** (transactions, joins, JSONB for variable fields) | Write volume beyond a single primary, or analytics on top → add a warehouse |
| Raw files, OCR output, page images | **Object storage** (S3 or equivalent), URI in Postgres | — |
| Job queue | **Postgres jobs table** → SQS → **Temporal** for long multi-step flows with human waits | Throughput, or workflows that pause for days |
| Semantic search | **pgvector** in the same DB | Millions of chunks or strict latency → a dedicated vector DB |
| Cache | Content-hash cache for LLM/OCR results (Postgres table or Redis) | Hot read paths → Redis |
| LLM access | One **model gateway or adapter**: timeouts, retries, fallback, logging, routing | Multiple providers or on-prem models (Brain Co. has a per-task router) |
| Audit | Append-only table, never updated | Compliance needs WORM storage → export to immutable storage |

---

## 5. Mapping your experience to what they grade

| They grade | Say this, briefly |
|---|---|
| Path to production | 11 days of production shadow, 4,100+ decision rows, then flipped `DRY_RUN` and shipped. A 5% rollout hash as blast-radius control. |
| Tradeoffs | Rejected the "multi-event = roundup" rule: it caught 91% of filler but killed the day's two highest-reach real alerts. Rejected embeddings for entity resolution after measuring them. |
| Failure modes | Search degrades to the surviving retrieval legs, and only all legs failing is a 500. A 402 hidden by a bare `except` taught you to surface provider errors. A stalled read killed an `asyncio.gather` batch, so failures need isolating per item. |
| Data modeling | The decision log: one row per item with why it fired or didn't (`sent` / `below_bar` / `not_event` / …). |
| Start simple | Deleted your own first detector after 19 hours of data (net −882 lines) and rebuilt it simpler. |
| Communication | Practice in section 6. |

Keep each one to a sentence or two inside the design discussion, not a story.

---

## 6. Practice plan (about 4 sessions before the round)

1. **(1 h) Prompt 3A end to end, out loud, timed at 45 minutes, drawn in Excalidraw.** Record it. Check: did you ask 4+ questions before drawing? Did you say "I'd revisit if…" at least 3 times?
2. **(45 min) Prompt 3B or 3C** as a variation. Same timing, and focus on what's *different* from 3A.
3. **(30 min) Deep-dive drills:** answer each of the 4 deep-dive questions in 3A in under 2 minutes.
4. **(45 min) Mock with me:** I play Shaheen, give you a prompt you haven't seen, and push on tradeoffs.
5. **(15 min) Day before:** set up Excalidraw and test sharing, re-read sections 1 and 4, pick your questions.

---

## 7. Questions for Shaheen (pick 3)

- "On a recent deployment, how did you decide what the AI decides on its own vs. what goes to a human, and who set those thresholds?"
- "What does your stack look like for a typical deployment? How much comes from Atlas, and how much do you build per customer?"
- "When a customer can't send data to a hosted model, what changes in how you build and deploy?"
- "What's something you designed one way, then had to rework once it met real users?"
- "What would a new grad own in their first couple of months on your team?"

---

## Sources

- **Candidate portal** (pasted Dec 1): the format and grading rubric. Confirmed.
- Job postings: [AI Product Engineer (Built In copy)](https://builtin.com/job/ai-product-engineer/7146479), Brain Co.'s Ashby board (pulled Nov 27; see `tech1-coding-prep.md`).
- Reference designs and practices (secondary, generic, **not Brain Co.-specific**): [Exponent: design a document pipeline](https://www.tryexponent.com/courses/forward-deployed-engineering/system-design-interviews/design-document-pipeline), [Educative: document extraction and decision pipeline](https://www.educative.io/courses/generative-ai-system-design/design-a-document-extraction-and-decision-pipeline), [AI Engineering Insider: intelligent document processing](https://aiengineeringinsider.substack.com/p/designing-intelligent-document-processing), [AWS Builder: human-in-the-loop review](https://builder.aws.com/content/3HR4WZAl4gsTJ02TR1ACFzwJ2Gb/building-a-human-in-the-loop-review-system-for-ai-document-extraction), [AWS/EXL medical claims IDP](https://aws.amazon.com/blogs/machine-learning/reducing-medical-claims-review-time-with-ai-on-aws-the-exl-medical-idp-solution/), [ZenML: oncology prior-auth automation](https://www.zenml.io/llmops-database/end-to-end-automation-of-oncology-prior-authorization-workflows), [FTI: AI in prior-auth decisions](https://www.fticonsulting.com/en/germany/insights/articles/ai-use-prior-authorization-decisions-requires-advanced-oversight), [Maxim: retries, fallbacks, circuit breakers](https://www.getmaxim.ai/articles/retries-fallbacks-and-circuit-breakers-in-llm-apps-a-production-guide.md), [dev.to: the boring layer around your LLM call](https://dev.to/gsatya147/the-boring-layer-around-your-llm-call-47nn).
- Research run Dec 1: 103 agents, claims checked by adversarial votes.

**Where public info is thin:** no public reports of Brain Co.'s design prompts, and no verified details of their internal architecture. Nothing verified on how Palantir, Ramp, Harvey, Sierra, Decagon or Scale AI run their design rounds. The research found nothing verified on PII handling, storage choice, caching, RAG or shadow-mode rollout, so section 4 and those parts of section 3 come from standard practice and your own NewsBreak work. The numbers in sources (0.98 / 0.80 thresholds, 30 s timeouts, 250K docs/day) are illustrative, so don't quote them as standards.
