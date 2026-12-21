# Tech 1 prep: Brain Co. coding interview

**Mon Nov 30, 2:00–3:00 PM PT. Zoom + CoderPad. Interviewer: Leo Gretzinger, AI Product Engineer.**
Stage 2 of 6 in the candidate portal: Intro → **Coding Challenge** → System Design → Onsite → References → Offer.

## TL;DR

- This is a **practical coding problem**, not LeetCode-hard and not "build an LLM app". The portal says "no tricky puzzles or brain teasers". You get about 20–25 minutes to write code, so the problem will be one medium-sized task with a few follow-ups.
- **Use Python.** It's what you know best (the FastAPI backend, about 1,450 tests). They say TypeScript or Python, whichever you know best, and they warn against switching languages to look impressive.
- **AI tools are for syntax lookup only** ("how to open a file" is fine, "how to solve X" is not). You **share your whole screen**, so they will see every tab and app.
- They grade process more than cleverness: clarify first, narrate, write clean code, find edge cases yourself, test before you say done, and never go quiet for more than 30 seconds. "A clean O(n²) solution beats a buggy O(n) one" is their line.
- Most likely problem shape, given what they build: **messy records in → validate / normalize / apply rules → a structured, explainable result out.** Think claims, permits, applications, policies.
- LLM pipeline design (evals, retries, guardrails, cost) matters more for the **next round, System Design**. Still prepare it, because the coding problem may be LLM-flavored (for example "here's a fake `call_model()`, make the pipeline robust"), and it's good material for the Q&A.

---

## 1. Interview process: what's known vs. not

### Confirmed (from your candidate portal, pasted Nov 27)

| | |
|---|---|
| Platform | CoderPad, **no autocomplete by default**. Zoom for video. |
| Language | "TypeScript or Python. Use whichever you know best." |
| Screen | Must share **entire screen**. |
| AI tools | Allowed for syntax/API lookup only. Not for approach or solution. |
| Format | Intro 3–5 min → clarify + plan 3–5 min → implement 20–25 min → test/refine 5–10 min → your Q&A 10–15 min |
| Style | "Practical coding problem… no tricky puzzles or brain teasers." The interviewer helps if you get stuck. |
| Next round | System Design, then Onsite. |

Everything in that table comes from Brain Co. itself, so trust it over anything below.

### Candidate reports: there are almost none

- **No firsthand reports on Glassdoor, Blind, Reddit or LinkedIn** came up for Brain Co. (brain.co) interviews. The company launched publicly in Sept 2025, so this is expected.
- **Watch for Glassdoor confusion.** "Brain Corp" (San Diego, robotics) has about 79 Glassdoor interview reviews with LeetCode-style C++/Python and take-homes ([Glassdoor](https://www.glassdoor.com/Interview/BRAIN-CORP-Interview-Questions-E433980.htm)). **That's a different company.** Ignore it.
- Third-party prep sites ([InterviewSense](https://www.interviewsense.org/companies/brain-co/), [Scoutify](https://scoutify.com/companies/brain-co/interview/), [PracHub](https://prachub.com/interview-guide/brain-software-engineer-interview-questions-guide-2026)) say things like "recruiter screen then 1–2 technical rounds, expect ML and Python". **Unverified.** They read like generated templates, not candidate reports, and your portal already shows the real structure.
- The one firsthand clue: a Brain Co. intern's blog post says they first interviewed for an "AI Product pod" and recruiting "rerouted the process" to Platform when they asked ([brain.co](https://brain.co/blog/summer-platform-engineering-intern-brain-co)). So placement is flexible, but the post says nothing about question content.

**Bottom line:** the portal guide is the only reliable source for this round. Everything in section 3 is inference from it and from what Brain Co. builds.

---

## 2. What "AI Product Engineer" means at Brain Co.

### The role

- From your JD: full stack across "front-end, back-end, and data workflows". You turn customer problems into requirements, "evaluate AI outputs, and iterate based on real customer feedback". It ships to production, not demos.
- The experienced-level AI Product Engineer posting goes further: "work directly with the customer to develop the product spec and building from zero", "wear many hats: software development, product management, sales", plus "scalable data pipelines" and "industrial sensor networks" ([Ashby posting](https://jobs.ashbyhq.com/brainco/4866bc74-52fa-4819-a9d0-3a5e73c31951)).
- "Deployed at Brain Co." blog: deployed engineers spend roughly 70% engineering, 20% client management, 10% other. A sample week has them building a PoC, flying onsite to unblock a data request, then tuning a model ([brain.co](https://brain.co/blog/deployed-at-brain-co)). Leo has the same title, so ask him what his week looks like (section 6).

### Likely stack (partly verified)

| Layer | Evidence | Confidence |
|---|---|---|
| Python, TypeScript, React, SQL, REST, cloud | Your JD lists these | **Confirmed** |
| Monorepo in Python + TypeScript + Go, **Nx**, Rust in places | AI Platform Engineer (Backend / Developer Productivity) postings on their Ashby board, pulled via the public API Nov 27 | Confirmed for platform; likely shared with product |
| Kubernetes, Terraform, Temporal, gRPC/REST, event-driven services | Platform/Infra/Security postings | Confirmed for platform |
| AWS + Azure + GCP; regulated and air-gapped deployments | Security postings; Atlas "never locked into one model" | Confirmed |
| OpenAI models (strategic partnership); a per-task model router; an LLM gateway | Portal "Our Story"; Atlas pages; intern blog mentions an "LLM gateway" | Partnership confirmed. Exact model mix **unverified** |
| Claude Code + Codex in remote sandboxes, auto-PR agents | Nov 18 engineering blog (read Nov 20, notes in `interview-prep.md`) | Confirmed by their blog |

**Thin spot:** no posting or blog names their web framework (FastAPI? Next.js?), database, or eval tooling. Don't claim to know them. Asking is fine.

### How they build LLM features for regulated work (from their engineering blog, read Nov 20)

These are worth knowing because they show how the interviewer thinks:

1. **Deterministic beats agentic when the rules are fixed.** Care-gap post: an agent loop got 36–62% F1. A deterministic pipeline (extract → normalize → one LLM call) got 94.5% F1 and went from 28 to 3 minutes.
2. **Build the context, then call the model.** MCP post: table-of-contents tools plus a planner/writer split took accuracy from 64% to 91%.
3. **Explainability.** Findings link to evidence. LLM-generated IF-THEN rules are checked against expert rules.
4. **Staged autonomy.** Confidence scores decide what goes straight through and what goes to a human (permitting).
5. **Mission Control** tracks quality against experts, cost per task, and human review.
6. The ML Applied AI posting: "you know when a fine-tuned segmentation model beats a VLM, when a rule engine beats both", and "evaluation is where systems quietly go wrong" ([Ashby](https://jobs.ashbyhq.com/brainco/58cff031-5b0b-4b92-a1ea-2ebf2495d89d)).

### What they're screening for in this round

Problem-solving instincts in code: turning a vague spec into clarifying questions, choosing simple data structures, writing readable code fast, handling messy input without crashing, and testing it yourself. The portal says outright that they're not testing prompting.

---

## 3. The 13 most likely problem types

All of these are inferred. They fit "practical, no puzzles, 20–25 minutes, Python, Brain Co. domains". They're ordered by how likely I think each one is. Each has the pattern to spot and a short worked example.

### 1. Parse and validate messy records ★ most likely

**Pattern:** a list of dicts or CSV lines with missing or malformed fields. Return clean records **plus** a list of errors. Never crash on one bad row.

```python
from datetime import date

REQUIRED = ("claim_id", "amount", "service_date")

def parse_claims(rows):
    valid, errors = [], []
    for i, row in enumerate(rows):
        missing = [f for f in REQUIRED if not row.get(f)]
        if missing:
            errors.append({"row": i, "error": f"missing {missing}"})
            continue
        try:
            amount = float(str(row["amount"]).replace("$", "").replace(",", ""))
            svc = date.fromisoformat(row["service_date"])
        except ValueError as e:
            errors.append({"row": i, "error": str(e)})
            continue
        if amount < 0:
            errors.append({"row": i, "error": "negative amount"})
            continue
        valid.append({**row, "amount": amount, "service_date": svc})
    return valid, errors
```

Ask: duplicate IDs? What should happen to a bad row (skip, flag, or fail the batch)? Which date formats? Currency?

### 2. Rules engine with explainable findings ★

**Pattern:** rules as **data** (a list of `(name, predicate, message)`), not a pile of nested `if`s. Return *which* rules fired and *why*. This is Brain Co.'s "findings linked to evidence" idea.

```python
RULES = [
    ("high_amount", lambda c: c["amount"] > 10_000, "Amount over $10k needs review"),
    ("late_filing", lambda c: c["days_since_service"] > 90, "Filed more than 90 days after service"),
    ("no_auth", lambda c: c["requires_auth"] and not c.get("auth_id"), "Prior auth missing"),
]

def evaluate(claim):
    findings = [{"rule": n, "reason": msg} for n, pred, msg in RULES if pred(claim)]
    decision = "auto_approve" if not findings else "human_review"
    return {"claim_id": claim["claim_id"], "decision": decision, "findings": findings}
```

Likely follow-ups: rule priority or severity, rules that depend on other records (a dupe within 30 days), loading rules from JSON config, and "how would an LLM fit in?" (it extracts the fields, and the rules stay deterministic).

### 3. Group-by, aggregate, top-k

**Pattern:** `defaultdict` to accumulate, then `sorted(..., key=...)` or `heapq.nlargest`. Settle tie-breaking up front.

```python
from collections import defaultdict
import heapq

def top_providers(claims, k):
    totals = defaultdict(float)
    counts = defaultdict(int)
    for c in claims:
        totals[c["provider"]] += c["amount"]
        counts[c["provider"]] += 1
    return heapq.nlargest(k, totals, key=lambda p: (totals[p], -counts[p]))
```

### 4. Workflow state machine (permit, application or claim status)

**Pattern:** an allowed-transitions dict plus a history log. Reject invalid transitions with a clear error.

```python
TRANSITIONS = {
    "submitted": {"in_review", "rejected"},
    "in_review": {"needs_info", "approved", "rejected"},
    "needs_info": {"in_review"},
    "approved": set(), "rejected": set(),
}

class Application:
    def __init__(self, app_id):
        self.id, self.status, self.history = app_id, "submitted", [("submitted", None)]

    def move(self, new_status, actor):
        if new_status not in TRANSITIONS[self.status]:
            raise ValueError(f"{self.status} -> {new_status} not allowed")
        self.status = new_status
        self.history.append((new_status, actor))
```

Follow-ups: an audit trail (who, when), SLA timers ("flag anything in `needs_info` for more than 14 days"), role-based permissions.

### 5. Dependency ordering (documents, steps, tasks)

**Pattern:** "step B needs A first" → topological sort (Kahn's algorithm). A cycle means the input is invalid, so detect it.

```python
from collections import deque, defaultdict

def order_steps(steps, deps):  # deps: list of (before, after)
    indeg = {s: 0 for s in steps}
    nxt = defaultdict(list)
    for a, b in deps:
        nxt[a].append(b)
        indeg[b] += 1
    q = deque(s for s in steps if indeg[s] == 0)
    out = []
    while q:
        s = q.popleft()
        out.append(s)
        for t in nxt[s]:
            indeg[t] -= 1
            if indeg[t] == 0:
                q.append(t)
    if len(out) != len(steps):
        raise ValueError("cycle in dependencies")
    return out
```

### 6. Intervals: coverage periods, gaps, overlaps

**Pattern:** sort by start, then sweep. "Was the member covered on the service date?" "Find coverage gaps."

```python
def merge(periods):  # [(start, end)], inclusive
    out = []
    for s, e in sorted(periods):
        if out and s <= out[-1][1] + 1:      # touching or overlapping days
            out[-1][1] = max(out[-1][1], e)
        else:
            out.append([s, e])
    return out

def gaps(periods, lo, hi):
    res, cur = [], lo
    for s, e in merge(periods):
        if s > cur:
            res.append((cur, s - 1))
        cur = max(cur, e + 1)
    if cur <= hi:
        res.append((cur, hi))
    return res
```

Ask whether endpoints are inclusive. That's the classic off-by-one.

### 7. Dedupe and entity matching

**Pattern:** normalize into a key (lowercase, strip punctuation and suffixes, sort tokens), then group by that key. For transitive matches ("A≈B, B≈C"), use union-find.

```python
import re

def norm(name):
    name = re.sub(r"[^a-z0-9 ]", "", name.lower())
    name = re.sub(r"\b(inc|llc|corp|co)\b", "", name)
    return " ".join(sorted(name.split()))

def dedupe(records):
    groups = {}
    for r in records:
        groups.setdefault(norm(r["name"]), []).append(r)
    return list(groups.values())
```

Your story: deterministic entity resolution beat embeddings on search (20/20 queries).

### 8. Cache for expensive calls (LRU / TTL)

**Pattern:** `OrderedDict` with `move_to_end` and `popitem(last=False)`. TTL means storing `(value, expires_at)`. The framing will be "cache LLM responses".

```python
from collections import OrderedDict
import time

class TTLCache:
    def __init__(self, capacity, ttl):
        self.cap, self.ttl, self.d = capacity, ttl, OrderedDict()

    def get(self, key):
        item = self.d.get(key)
        if not item or item[1] < time.time():
            self.d.pop(key, None)
            return None
        self.d.move_to_end(key)
        return item[0]

    def put(self, key, value):
        self.d[key] = (value, time.time() + self.ttl)
        self.d.move_to_end(key)
        if len(self.d) > self.cap:
            self.d.popitem(last=False)
```

Your story: the agent cache keyed per user that never hit. Re-keyed on content, it got 78× smaller. Mention that **the cache key** is the real design decision.

### 9. Retry with backoff, plus rate limiting

**Pattern:** retry only on retryable errors, with exponential backoff, jitter and a max attempts cap. Rate limiting uses a sliding window (`deque` of timestamps) or a token bucket.

```python
import random, time

class RetryableError(Exception): pass

def with_retry(fn, attempts=4, base=0.5):
    for i in range(attempts):
        try:
            return fn()
        except RetryableError:
            if i == attempts - 1:
                raise
            time.sleep(base * 2 ** i + random.uniform(0, base))

from collections import deque
class SlidingWindowLimiter:
    def __init__(self, limit, window):
        self.limit, self.window, self.calls = limit, window, deque()
    def allow(self, now):
        while self.calls and self.calls[0] <= now - self.window:
            self.calls.popleft()
        if len(self.calls) < self.limit:
            self.calls.append(now)
            return True
        return False
```

Pass `now` in as a parameter so the code is testable without sleeping. Say that out loud.

### 10. In-memory key-value store with transactions

**Pattern:** a stack of dicts for nested `BEGIN` / `ROLLBACK` / `COMMIT`. This is a classic "practical" interview problem.

```python
_DELETED = object()

class KV:
    def __init__(self):
        self.base, self.tx = {}, []
    def get(self, k):
        for layer in reversed(self.tx):
            if k in layer:
                v = layer[k]
                return None if v is _DELETED else v
        return self.base.get(k)
    def set(self, k, v):
        (self.tx[-1] if self.tx else self.base)[k] = v
    def delete(self, k):
        if self.tx: self.tx[-1][k] = _DELETED
        else: self.base.pop(k, None)
    def begin(self): self.tx.append({})
    def rollback(self):
        if not self.tx: raise RuntimeError("no transaction")
        self.tx.pop()
    def commit(self):
        while self.tx:
            for k, v in self.tx.pop(0).items():
                if v is _DELETED: self.base.pop(k, None)
                else: self.base[k] = v
```

Follow-up: "count how many keys have value X" (keep a reverse count, and update it on set, delete and rollback).

### 11. Text processing: chunking, field extraction, simple search

**Pattern:** sliding window with overlap for chunking, regex for fields, `Counter` or an inverted index for keyword search.

```python
def chunk(words, size, overlap):
    assert 0 <= overlap < size
    step = size - overlap
    return [words[i:i + size] for i in range(0, max(len(words) - overlap, 1), step)]

from collections import defaultdict, Counter
def build_index(docs):  # {doc_id: text}
    idx = defaultdict(set)
    for d, text in docs.items():
        for w in text.lower().split():
            idx[w].add(d)
    return idx

def search(idx, query, k=3):
    scores = Counter(d for w in query.lower().split() for d in idx.get(w, ()))
    return [d for d, _ in scores.most_common(k)]
```

### 12. Priority / triage queue

**Pattern:** `heapq` with tuple keys `(-severity, submitted_at, id)`. The `id` breaks ties so the heap never has to compare dicts.

```python
import heapq, itertools

class TriageQueue:
    def __init__(self):
        self.h, self.seq = [], itertools.count()
    def push(self, case):
        heapq.heappush(self.h, (-case["severity"], case["submitted_at"], next(self.seq), case))
    def pop(self):
        return heapq.heappop(self.h)[-1] if self.h else None
```

Follow-ups: change a case's priority (lazy deletion with a "removed" set), or aging (priority rises with wait time).

### 13. Diff / reconcile two datasets

**Pattern:** index both sides by key, then compute added, removed and changed (field-level). "Reconcile the agency's records with the vendor's."

```python
def reconcile(old, new, key="id"):
    a = {r[key]: r for r in old}
    b = {r[key]: r for r in new}
    added = [b[k] for k in b.keys() - a.keys()]
    removed = [a[k] for k in a.keys() - b.keys()]
    changed = {
        k: {f: (a[k].get(f), b[k].get(f)) for f in a[k].keys() | b[k].keys() if a[k].get(f) != b[k].get(f)}
        for k in a.keys() & b.keys() if a[k] != b[k]
    }
    return added, removed, changed
```

**Python idioms to have in your fingers, since there's no autocomplete:** `collections.defaultdict / Counter / deque / OrderedDict`, `heapq`, `itertools.groupby` (sort first), `dataclasses.dataclass`, `datetime.date.fromisoformat`, `json.loads`, `csv.DictReader(io.StringIO(s))`, `re.findall`, `sorted(key=lambda x: (a, -b))`, `assert` for quick tests.

---

## 4. Practical LLM-app questions

These could come up as a follow-up ("how would you add an LLM here?"), as a coding problem with a mocked model, or in Q&A. They matter most for the System Design round.

### Most likely coding version: "make this flaky model call robust"

They hand you `fake_llm(prompt) -> str` that sometimes returns bad JSON, missing fields or timeouts. You wrap it.

```python
import json

SCHEMA = {"claim_type": str, "amount": (int, float), "diagnosis_codes": list}

def validate(obj):
    errs = [f"{k}: expected {t}" for k, t in SCHEMA.items() if not isinstance(obj.get(k), t)]
    return errs

def extract(doc, llm, max_attempts=3):
    prompt = f"Return JSON with keys {list(SCHEMA)} for:\n{doc}"
    last_err = None
    for _ in range(max_attempts):
        try:
            raw = llm(prompt)
            obj = json.loads(raw)
        except (json.JSONDecodeError, TimeoutError) as e:
            last_err = str(e)
        else:
            errs = validate(obj)
            if not errs:
                return {"status": "ok", "data": obj}
            last_err = "; ".join(errs)
        prompt += f"\n\nYour last answer was invalid: {last_err}. Fix it."
    return {"status": "needs_human", "error": last_err}
```

Talking points: feed the validation error back into the retry. Never loop forever. Fail into human review, not into a guess. Use a real schema in production (Pydantic, or the provider's structured outputs / JSON-schema mode). Log every attempt.

### The design talk-through: a claims-triage or document-extraction pipeline

Use this order. It mirrors Brain Co.'s own blog, so it will sound familiar to them.

1. **Clarify the decision and the cost of being wrong.** Who acts on the output? What does a false approve cost compared with a false deny? What volume, and what latency (batch overnight or interactive)? What data can leave the customer's environment?
2. **Deterministic first.** Ingest → OCR/parse → normalize → **LLM only for what rules can't do** (reading free text, classifying) → deterministic rules make the decision. Their care-gap post: 36–62% F1 with an agent, 94.5% with a deterministic pipeline.
3. **Structured outputs.** Schema per document type, validation, and a retry that includes the error. Each extracted field carries a pointer to its evidence (page or span) so a reviewer can check it.
4. **Confidence → routing (staged autonomy).** High confidence and no rule hits goes straight through. Everything else goes to a human queue with the findings attached. Start with 100% human review (shadow mode) and widen auto-approval only as measured accuracy earns it.
5. **Evals.** A golden set labeled by domain experts. Per-field accuracy, plus precision/recall on the final decision, weighted toward the costly error. A regression suite that runs on every prompt or model change. Track reviewer overrides in production, since those become new eval cases.
6. **Guardrails.** PII handling and redaction, no free-form decisions without evidence, "insufficient information" as a valid output, prompt-injection awareness for uploaded documents, an audit log of inputs, model version, prompt version and output.
7. **Latency and cost.** Cache on content hash. A small model first, escalating to a larger one on low confidence (they have a per-task model router). Parallelize per-document extraction. Batch where latency allows. Cap output tokens.
8. **Reliability.** Idempotent processing keyed by document ID, retries with backoff on provider errors, a fallback model or provider, and a dead-letter queue for poison inputs.

### Your stories that fit (one line each, details in `interview-prep.md`)

- **Evals + staged rollout:** alert pipeline. You hand-graded outputs, added a happened / speculative / no-event gate when scores couldn't separate filler from news, and ran 11 days in production shadow before it sent anything. Filler went from 34% to 4%.
- **Deterministic before agentic:** search API used deterministic RAG on the first turn and a capped agent only on follow-ups (≤3 hops, ≤4 calls per hop, 45 s).
- **Reliability debugging:** another team's pipeline failed 65% of the time. Langfuse showed unbounded reasoning hitting 16,384 tokens, so you set a 2,048-token cap that truncates 0% of successful calls.
- **Inference cost and latency depth:** vLLM / RTX 5090 benchmarking. Use it only if latency or throughput comes up.

---

## 5. Two-day plan, ranked by payoff

### Saturday (about 4 hours)

1. **(20 min) CoderPad setup.** Open a free pad, write Python with no autocomplete, and run code plus `assert` tests. Find out how to run and how output shows. Test full-screen sharing on Zoom.
2. **(2 h) Four timed practical problems, out loud, 25 minutes each:** rules engine (#2), intervals/gaps (#6), KV store with transactions (#10), TTL cache (#8). For each: 3 minutes of clarifying questions first (say them aloud), code, then write 3–4 asserts including empty input. Record one on your phone and listen back for silences.
3. **(45 min) Idioms drill.** Write from memory: `Counter`, `defaultdict`, `heapq` with tuples, `deque`, `sorted` with a compound key, `csv.DictReader` from a string, `date.fromisoformat`, and `dataclass`. These are what you'd otherwise look up live.
4. **(30 min) Read section 2** and skim the three blog posts (deterministic vs. agentic, MCP context, Deployed at Brain Co.).

### Sunday (about 3–4 hours)

5. **(1 h) Mock the LLM-robustness problem.** Write `fake_llm` that returns bad JSON a third of the time, then build `extract()` from scratch without looking. Add one follow-up yourself: route to human review when `amount > 10000`.
6. **(1 h) Two more problems:** parse/validate (#1) plus group-by (#3) as one combined task, and the state machine (#4). Again timed and narrated.
7. **(30 min) Intro script**, about 60 seconds (below). Say it out loud five times.
8. **(30 min) Pipeline talk-through.** Explain the claims-triage design (section 4) out loud in 5 minutes. This also starts your System Design prep.
9. **(15 min) Pick your Q&A questions** (section 6).

### Monday morning

10. Two or three easy problems in Python to warm up, as they suggest (for example two-sum with a dict, merge intervals, a group-by). Stop by noon.
11. **Before 1:50 PM, clean your screen.** Close the jobbing repo, job tracker, email and Slack, and turn notifications off. Have only Zoom, CoderPad and one docs tab (python.org) open. Everything is visible when you share your entire screen.

### Low payoff, skip this weekend

Dynamic programming, hard graph problems, tries, segment trees, bit tricks. "No tricky puzzles" rules these out.

### 60-second intro (bullets, not a script)

- CMU M.S. in Software Engineering, May 2027. CS + CE at UW–Madison.
- Summer at NewsBreak's venture team on SportsBreak: sole backend author, primary iOS engineer, shipped to the App Store. Built the LLM features: search with citations and a breaking-news alert pipeline you evaluated and ran in shadow before launch.
- Before that: full-stack at ZenAI, working with recruiters until three companies signed. Plus CMU research on safety certificates, and LLM inference benchmarking.
- Close: "the part I like most is after the model works, making it reliable enough that people trust it," which is Brain Co.'s whole pitch.

### In-the-room checklist

- Restate the problem. Ask about 3 things: input shape, invalid input, output format, scale.
- Say the plan in 2–3 sentences and get a nod **before** typing.
- Write the simple version first. Name variables like the domain (`claim`, `coverage_periods`).
- Every 30 seconds of quiet, say what you're checking.
- Finish by running 3–4 asserts: normal, empty, a bad record, and the boundary.
- Then offer the next step ("If this grew to millions of rows I'd…") instead of optimizing unprompted.

---

## 6. Questions for Leo (pick 3, he's an AI Product Engineer)

- "What did your last month actually look like? Which deployment, how much was customer-facing compared with coding, and what surprised you?"
- "Your blog says coding agents now write a large share of PRs. How has that changed what you personally spend time on, and what do you look for in a new engineer because of it?"
- "On a deployment like claims or permitting, how do you decide something is ready to move from human review to straight-through? Who owns the evals: the product engineer, ML, or the customer's experts?"
- "How do new grads get placed? One customer and vertical, or rotating? What did a strong first project look like for the last new grad who joined?"

If you already asked Anjelica about placement on Nov 20, swap the last one for: "What's the hardest bug or failure you've had in production, and how did you catch it?"

---

## Sources

- **Candidate portal** for this role (pasted Nov 27). The only source for round format, language and AI-tool policy.
- Job descriptions: [AI Product Engineer, 2027 New Grad](https://jobs.ashbyhq.com/brainco/c1788246-305f-4e4f-8b03-8444c76a466e) (saved in `jd.md`), [AI Product Engineer](https://jobs.ashbyhq.com/brainco/4866bc74-52fa-4819-a9d0-3a5e73c31951), [ML Engineer, Applied AI](https://jobs.ashbyhq.com/brainco/58cff031-5b0b-4b92-a1ea-2ebf2495d89d), [AI Platform Engineer, Backend](https://jobs.ashbyhq.com/brainco/0b8c4f13-c8bd-4987-b3b3-0c1adb57c6d8). The stack terms come from Brain Co.'s public Ashby job-board API, pulled Nov 27.
- Brain Co. blog: [Deployed at Brain Co.](https://brain.co/blog/deployed-at-brain-co), [Summer platform engineering intern](https://brain.co/blog/summer-platform-engineering-intern-brain-co), [Engineering category](https://brain.co/blog-category/engineering). The care-gap, MCP and agents posts were read Nov 20 and summarized in `interview-prep.md`. Not re-checked today.
- Third-party, **unverified / generic**: [InterviewSense](https://www.interviewsense.org/companies/brain-co/), [Scoutify](https://scoutify.com/companies/brain-co/interview/), [PracHub](https://prachub.com/interview-guide/brain-software-engineer-interview-questions-guide-2026).
- **Different company, do not use:** [Brain Corp on Glassdoor](https://www.glassdoor.com/Interview/BRAIN-CORP-Interview-Questions-E433980.htm).

**Where public info is thin:** there are no firsthand Brain Co. interview reports anywhere I could find. No public info names their web framework, database or eval tooling, the exact model mix beyond the OpenAI partnership, or what past coding problems were. Section 3 is an informed guess based on their stated format and domain.
