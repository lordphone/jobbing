# Writing rules

Rules for every written application answer. Source: `reports/Sounding human in job answers.md` (research, 2026-11-11). They come after the repo's own rules in `AGENTS.md`, which they do not override.

## Ground rules

| # | Rule |
|---|------|
| 1 | Every claim maps to a fact in `inventory/`. Never invent a metric, tool, title, outcome, product experience, feeling or anecdote. If the answer needs a fact the inventory lacks (for example, which of the company's products he has used), leave a visible `[ASK: ...]` placeholder instead of guessing. |
| 2 | Swap test: every sentence must carry at least one specific item (a named project, course, tool, number, system, product feature or decision). If a sentence would still be true for another candidate or another company, cut it or replace it. |
| 3 | First person, "I" for his own actions. Use "we" only for genuinely shared work, and then say what his part was. |
| 4 | Plain verbs: built, wrote, fixed, used, cut, moved, tested, broke, learned. Use "is" and "has", not "serves as" or "boasts". |
| 5 | Contractions are fine (I'd, didn't, it's). Write it as he'd type it into the box, not as a formal letter. |
| 6 | Vary sentence length on purpose. Put at least one short sentence (under 8 words) near a long one. No paragraph of identical-length sentences, and no run of bullets that all share a structure. |
| 7 | Lists of 2 or 4 items, not reflexive triplets. Never write a triplet of adjectives. |
| 8 | End on a fact, a next step or an honest limit. Never end on a moral, a summary of the answer, or optimism about the future. |
| 9 | Respect the form's limit. With no limit, short boxes get 2 to 5 sentences and essay prompts (e.g. 200 to 400 words) use no more than the top of the range. Cut filler before cutting facts. |
| 10 | Punctuation: no em dashes or en dashes used as dashes (use a comma, period, colon or parentheses). No semicolons in copy-paste text (repo rule). Straight quotes. No bold, headers, emoji or inline "**Label:**" lists inside an answer. |
| 11 | Final pass: flag every sentence with no inventory fact, run the banned list below, and read the answer as if spoken. Rewrite anything he would not say out loud to an engineer friend. |

## Banned words and phrases

Density is what triggers the reader, but in a short answer even one of these costs more than it adds. Replace each with a concrete fact or a plain word.

| Category | Banned |
|---|---|
| Corpus-evidenced LLM vocabulary | delve, underscore, showcase/showcasing, highlight (as a verb about significance), crucial, pivotal, vital, comprehensive, meticulous, intricate, commendable, notably, additionally, moreover, furthermore, multifaceted, tapestry, testament, landscape, realm, vibrant, interplay, enduring, garner, bolster |
| Mid-2026 era favorites (use sparingly; rewrite if 2+ appear) | foster, leverage, enhance, prioritize, dependable, practical, steady, quietly, matters ("that matters", "what matters"), clearer, echoed, universally |
| Resume buzz verbs | spearheaded, orchestrated, honed, streamlined, utilized, championed, drove impact, empowered |
| Buzz adjectives | dynamic, results-driven, detail-oriented, self-starter, robust, seamless, cutting-edge, innovative, scalable (unless a number backs it), passionate, impactful, world-class |
| Hype verbs | unlock, elevate, transform, supercharge, revolutionize, level up, game-changer, next-level |
| Enthusiasm and opener clichés | "I'm writing to express my interest", "I am excited/thrilled to apply", "I've always been passionate about", "I am confident that", "I believe my skills make me a strong fit", "fast-paced environment", "align(s) with my values/your mission", "resonate(s) with me" |
| Puffery and significance | "serves as", "stands as", "is a testament to", "a pivotal/crucial/key role", "setting the stage for", "valuable insights", "speaks to", "carries real weight" |
| Filler and throat-clearing | "At its core", "It's worth noting", "When it comes to", "In today's [X]", "In a world where", "Here's the thing", "The truth is", "It turns out", "Let me be clear", "journey", "navigate", "deep dive", "show up" |
| Intensifiers | very, truly, deeply, genuinely, really, incredibly, fundamentally, crucially, honestly, literally |
| Chatbot residue | "Certainly", "Of course", "I hope this helps", "Great question" |

## Banned structures

| Structure | Example to avoid | Do instead |
|---|---|---|
| Negative parallelism | "It's not just a tool, it's a platform." "Not only X but also Y." "No X, no Y, just Z." "Y rather than X." | State Y directly. |
| Trailing "-ing" significance clause | "...shipped the fix, ensuring reliability and highlighting my attention to detail." | End the sentence at the fact. Add a second sentence only if it holds a new fact. |
| Nominalization | "performed an optimization of the query" | "sped up the query" |
| Adjective triplet | "collaborative, innovative, and impactful" | Delete, or give one concrete example. |
| Moral or summary ending | "This experience taught me the value of communication." | End on what changed, a number, or what he'd do differently. |
| "Despite challenges" formula | "Despite these challenges, I persevered..." | Name the specific problem and what he did. |
| Clickbait pivot or colon reveal | "But here's the thing:" / "The result? Faster builds." | Plain declarative sentence. |
| One-word emphasis sentence | "Simple." "Full stop." | Delete. |
| Rhetorical-question opener | "What makes a great engineer?" | Open with the fact. |
| STAR labels | "Situation: ... Task: ... Action: ... Result: ..." | Keep STAR as an invisible skeleton. |
| Company flattery or JD echo | "Your commitment to innovation and excellence..." / restating the posting's requirements | One specific, checkable reason tied to his own work. |
| Vague attribution or both-sidesing | "Experts agree...", "While X is true, Y is also important" | Take one position, backed by his own experience. |

## Per-question rules

**Why this company.** Open with one specific, checkable thing: a product or feature he has used, a named team, an engineering blog post, an open-source repo, or a problem domain. Then draw one link to a real project or experience from the inventory that touches the same problem. Stop there. Do not recite the mission or values, restate the JD, recap his qualifications, or propose product changes. If the inventory and conversation give no real reason he cares about this company, ask him with `[ASK: ...]`. Do not manufacture interest. Test: if you replaced the company name, the answer should stop making sense.

**Project deep dive.** First sentence: what it does, who used it, and the stack, from the inventory. Then pick one hard technical problem, the option he tried or rejected, why, and what he chose. Give a result number only if the inventory has one. Do not round, estimate or improve it. End with a real tradeoff, limitation or "I'd redo X" if the inventory supports one. One problem told in depth beats a feature list.

**Relevant skills.** Each skill appears in the same sentence as where he used it ("Python, for [inventory project]"). Only skills listed in `inventory/skills.md` count. Order by relevance to the JD. State depth honestly, including "coursework only" or "haven't used it in production" where true. No soft-skill triplets (problem-solving, communication, teamwork). Show a soft skill through an action if it matters, or leave it out.

**Behavioral stories.** STAR without labels. One sentence of situation with a concrete stake (a deadline, a user, a bug, a reviewer), then 2 or 3 sentences of his own actions using "I", including the alternative he rejected and why. Then the real outcome, with a number if the inventory has one, and one sentence on what he'd do differently or what he does now. Use only stories, mistakes and conflicts recorded in the inventory or told to you by him. Never invent a failure to sound humble. Conflict stories describe the other person neutrally and keep the focus on his actions.

## Drafting workflow

Gather the relevant inventory facts as bullets first, then draft inside the word limit. If his own unedited writing exists (past answers he wrote himself, messages), use two or three samples as voice references, matched to this format. Run the swap test and the banned list, mark any sentence with no inventory fact, and fix or cut it. Then read the answer aloud as a final check. When unsure between two phrasings, pick the shorter, plainer one.
