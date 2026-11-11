# Linguistic and stylistic markers of AI-generated (LLM) text, 2024-2026

Scope: English, current models. Goal: a catalog of tells an AI drafting job-application answers should avoid. Evidence strength is marked as **[corpus/peer-reviewed]**, **[editor consensus]** (Wikipedia WikiProject AI Cleanup, built from many tagged cases), or **[practitioner/folklore]** (blogs, newsletters, recruiter anecdote).

## 1. Which words and phrases are overrepresented in LLM text?

### Takeaway
Corpus studies confirm a measurable "excess vocabulary". It is mostly *style* words, especially verbs and evaluative adjectives (delve, underscore, showcase, crucial, pivotal, comprehensive, meticulous, commendable, intricate, fostering, enhance). The list drifts by model generation: "delve" spiked in 2023-24 and then fell sharply in 2025. Recent models lean on other words (leverage, foster, practical, quietly, steady, matters, multifaceted). Density is the signal. One such word is noise. Several in a short answer read as AI.

### Cited Findings
**Corpus studies [corpus/peer-reviewed]**
- Kobak et al. (Science Advances 2025, vol. 11 no. 27) analyzed more than 15M PubMed abstracts from 2010-2024. They estimate a lower bound of 13.5% of 2024 abstracts processed with LLMs, with subgroups ranging from under 5% to over 40% — [arXiv 2406.07016](https://arxiv.org/html/2406.07016); [search summary of published version](https://github.com/berenslab/llm-excess-vocab)
- Kobak excess ratios for 2024 versus a 2021-22 counterfactual. Rare words: *delves* r = 28.0, *underscores* r = 13.8, *showcasing* r = 10.7. Common words with the biggest frequency gap: *potential* (δ = 0.052), *findings* (δ = 0.041), *crucial* (δ = 0.037). Common-word marker set: across, additionally, comprehensive, crucial, enhancing, exhibited, insights, notably, particularly, within — [arXiv 2406.07016](https://arxiv.org/html/2406.07016)
- Kobak: 2024 excess vocabulary was almost entirely style words. Covid-era excess words were content nouns (covid, lockdown). Of the 379 excess style words in 2024, 66% were verbs and 14% adjectives — [arXiv 2406.07016](https://arxiv.org/html/2406.07016)
- Liang et al. (Stanford, "Monitoring AI-Modified Content at Scale") found a sharp rise in "commendable", "meticulous" and "intricate" in ICLR 2024 peer reviews. They estimate 6.5-16.9% of review text was substantially LLM-modified, with usage spiking near deadlines — [arXiv 2403.07183](https://arxiv.org/pdf/2403.07183); press coverage also lists "innovative" and "comprehensive" — [The Register](https://www.theregister.com/2024/03/19/ai_researchers_reviewing_peers/)
- Juzek & Ward (COLING 2025), "Why Does ChatGPT 'Delve' So Much?", identified 21 focal words that spiked in scientific writing. They found mixed evidence that RLHF causes the overuse — [arXiv 2412.11385](https://arxiv.org/abs/2412.11385v1); [ACL Anthology](https://aclanthology.org/2025.coling-main.426). A follow-up (arXiv 2508.01930, Aug 2025) reports stronger experimental support for learning from human feedback as a cause — [summary](https://fugumt.com/fugumt/paper_check/2508.01930v1_enmode)
- Antislop (Paech et al., ICLR 2026) found some slop patterns, including "it's not just X, it's Y", occur over 1,000 times more often in LLM output than in human text. It suppressed more than 8,000 patterns — [arXiv 2510.15061](https://arxiv.org/abs/2510.15061); [ICLR 2026](https://iclr.cc/virtual/2026/poster/10008156)
- Russell, Karpinska & Iyyer (ACL 2025): five frequent-LLM-user annotators, voting together, misclassified 1 of 300 articles and beat most commercial detectors. "AI vocabulary" was the most-cited clue, in about 53% of explanations — [arXiv 2501.15654](https://arxiv.org/pdf/2501.15654v2); [Emergent Mind summary](https://www.emergentmind.com/papers/2501.15654)

**Era-specific word lists [editor consensus]** (Wikipedia:Signs of AI writing, read Nov 2026)
- 2023 to mid-2024 (GPT-4): additionally, boasts, bolstered, crucial, delve, emphasizing, enduring, garner, intricate/intricacies, interplay, key, landscape, meticulously, pivotal, underscore, tapestry, testament, valuable, vibrant — [Wikipedia](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing)
- Mid-2024 to mid-2025 (GPT-4o): align with, bolstered, crucial, emphasizing, enhance, enduring, fostering, highlighting, pivotal, showcasing, underscore, vibrant — [Wikipedia](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing)
- Mid-2025 to mid-2026 (GPT-5): emphasizing, enhance, highlighting, showcasing, plus "notability" language — [Wikipedia](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing)
- Mid-2026 onward (the page labels it "GPT-6"): challenge, clearer, dependable, echoed, foster, leverage, matters, multifaceted, practical, prioritize, quietly, steady, universally. The page also notes more periods and commas and sentences of about 8-20 words — [Wikipedia](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing)
- "Delve" was heavy in 2023 and early 2024 and dropped sharply in 2025. Overuse of one word does not mean its synonyms are overused — [Wikipedia](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing)
- Puffery phrases: "stands/serves as", "is a testament/reminder", "a crucial/pivotal/vital/significant/key role/moment", "underscores its importance", "setting the stage for", "indelible mark" — [Wikipedia](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing)
- Superficial-analysis words, usually in a trailing "-ing" clause: highlighting/underscoring/emphasizing, ensuring, reflecting/symbolizing, contributing to, fostering, enhancing, "valuable insights", "align/resonate with" — [Wikipedia](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing)
- Copula avoidance: "serves as", "stands as", "marks", "functions as", "represents", "boasts/features/offers" replace plain "is/are". The page cites a study finding a drop of more than 10% in "is"/"are" in 2023 academic writing — [Wikipedia](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing)
- Chatbot residue: "Certainly!", "Of course!", "I hope this helps", "You're absolutely right!", "let me know". 2023-24 models also used "it's important to note" disclaimers — [Wikipedia](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing)
- Historical (2023-25) promotional words: "boasts a", "vibrant", "rich", "profound", "nestled". Blatant puffery became less common from about 2024 — [Wikipedia](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing)

**Practitioner lists [practitioner/folklore]**
- Phrase list from a 2025-26 newsletter: "At its core", "But here's…", "carries real weight", "genuine", "grounded", "It's worth noting that", "journey", "navigate", "nuanced", "powerful", "quiet", "resonate", "robust", "show up", "speaks to", "that matters", "That's not a x—it's a y", "The kind of X that…", "X is doing a lot of work", "tapestry", "underscore", "delve" — [ehprybylski Substack](https://ehprybylski.substack.com/p/current-ai-tells)
- Marketing hype words: unlock, elevate, transform, supercharge, empower, seamless, effortless, game-changer, next-level, level up — [ehprybylski Substack](https://ehprybylski.substack.com/p/current-ai-tells)
- Cover-letter specific: "passionate", "dynamic", "excited", and "I'm writing to express my interest in" are reportedly among the most common AI phrases — [HR.com blog](https://crm.hr.com/en/app/blog/2025/05/employers-concerned-as-61-of-applicants-use-ai-for_mauzl5ly.html). Recruiter frustration with "I'm excited to apply for X ROLE at Y COMPANY" openers is quoted by a university career blog — [MSU Career Center](https://www.career.msstate.edu/blog/2025/10/01/how-recruiters-actually-read-cover-letters/)
- A Jobseeker survey of 1,013 HR professionals (2025): 81.6% had seen AI-written cover letters. They spot them mainly by lack of personalization (61.1%) and style or tone (59.8%) — [Jobseeker](https://www.jobseeker.com/en/resume/articles/hr-trends-hiring-statistics). CV Genius (via Black Enterprise): 80% of hiring managers dislike AI-generated letters and 74% say they can spot them — [Black Enterprise](https://www.blackenterprise.com/hiring-managers-reject-ai-generated-job-applications/amp/)

### Inferences
- Words to ban in job answers, because they are both corpus-evidenced and common in applications: delve, underscore, showcase/showcasing, crucial, pivotal, comprehensive, meticulous, intricate, commendable, foster/fostering, enhance, leverage, tapestry, testament, vibrant, landscape, robust, seamless, "valuable insights", "align with", "resonate with", "navigate", "journey", "passionate", "excited to", "I'm writing to express my interest".
- Prefer plain verbs: "is" over "serves as", "used" over "leveraged", "built" over "spearheaded", "showed" over "underscored".
- Swapping in a synonym does not fix the problem. Era lists rotate, so the durable fix is concrete content, not a thesaurus.

### Gaps
- No corpus study directly measures "passionate", "I'm excited to" or "not only X but Y" in job applications. Those claims rest on recruiter surveys and vendor blogs.
- The Wikipedia "GPT-6" era list is editor observation, not a published frequency study. I could not verify it independently.
- Several viral recruiter statistics (an "HBR 89%" figure, a "SHRM 7.4 seconds" figure) could not be traced to primary sources and are omitted.

## 2. Structural tells

### Takeaway
The best-evidenced structural tells are present-participial ("-ing") clauses and nominalizations (peer-reviewed), negative-parallel "not X, it's Y" constructions (Antislop, plus editor consensus), em dashes (measured, but model-dependent), and formulaic vague-positive conclusions (expert-annotator study). Rule of three, uniform sentence length, bold inline headers, and one-sentence-paragraph cadence are strongly reported by editors and practitioners, with weaker quantitative backing.

### Cited Findings
- **Participial clauses and nominalizations [peer-reviewed].** Reinhart et al. (CMU, PNAS 2025) found instruction-tuned LLMs use present participial clauses at 2-5 times the human rate and nominalizations at about 1.5-2 times. GPT-4o used agentless passives at about half the human rate. Llama *base* models were close to human rates, which implicates instruction tuning — [arXiv 2410.16107](https://arxiv.org/abs/2410.16107); [CMU news](https://www.cmu.edu/dietrich/news/news-stories/2025/large-language-models-writing-text)
- **Trailing "-ing" significance clause [editor consensus].** Example: "...led the migration, ensuring reliability and highlighting the team's commitment to quality." The clause attaches unearned significance to a fact — [Wikipedia](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing)
- **Negative parallelisms [corpus + editor].** Forms include "Not only… but also", "It's not just X, it's Y", "Not X, but Y", "no X, no Y, just Z", and the reversed "Y rather than X". The page says "rather than" was extremely uncommon before mid-2026 and is now common — [Wikipedia](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing). The Antislop paper reports "it's not just X, it's Y" in functional writing thousands of times more often than in human text — [arXiv 2510.15061](https://arxiv.org/abs/2510.15061). Pseudo-insight framing such as "what if rest isn't lazy, but necessary?" is a related form — [ehprybylski](https://ehprybylski.substack.com/p/current-ai-tells)
- **Rule of three [editor consensus].** Overused triads of adjectives or short phrases make superficial explanations look comprehensive — [Wikipedia](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing). An editing checklist advises varying list lengths so prose doesn't settle into threes — [search summary of practitioner sources](https://agentpatterns.ai/instructions/ai-writing-tell-catalogue/)
- **Em dashes [measured, model-dependent].** Freeburg (arXiv 2603.27006, 2026) measured 12 instruction-tuned models. Rates ran from 0.0 per 1,000 words (Llama) to 9.1 (GPT-4.1, even when told to avoid them). Telling models to avoid markdown removed headers and bullets but not em dashes. A base-versus-instruct comparison suggests the tendency predates RLHF — [alphaXiv 2603.27006](https://www.alphaxiv.org/abs/2603.27006). Sean Goedecke reports GPT-3.5 did not overuse em dashes while GPT-4o used about 10x more, and he speculates the cause is scanned older print books — [seangoedecke.com](https://www.seangoedecke.com/em-dashes). A secondary source reports GPT-4.1 at about 3.28x the human rate, while another corpus puts it at about 2.27x — [Pebblous](https://blog.pebblous.ai/report/opus-5-5-em-dash-ai-tells-drift/en/)
- **Wikipedia does not list em dashes as a reliable sign by themselves**, and practitioners note humans use them too — [Wikipedia](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing); [ehprybylski](https://ehprybylski.substack.com/p/current-ai-tells)
- **Uniform sentence length [moderate evidence].** A 2023 study of six LLMs writing news found less sentence-length variation than humans, clustered in the 10-30 token range — [arXiv 2308.09067](https://arxiv.org/pdf/2308.09067). Wikipedia notes mid-2026 models write sentences of about 8-20 words — [Wikipedia](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing). Human texts show more cross-segment variation than AI texts — [search summary, arXiv 2507.00838](https://arxiv.org/abs/2507.00838v1)
- **Formulaic conclusions [peer-reviewed annotator data].** Experts flagged formulaic sentence and document patterns, especially vague, optimistic conclusions. Sentence structure was the second most common cue, at about 36% — [arXiv 2501.15654](https://arxiv.org/pdf/2501.15654v2)
- **Challenges-and-outlook formula [editor consensus].** "Despite its… faces several challenges…", "Despite these challenges", then a vague positive outlook — [Wikipedia](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing)
- **Formatting [editor consensus].** Title Case headings, overused boldface, inline-header vertical lists ("**Leadership:** led…"), emoji at the start of list items, and curly quotes — [Wikipedia](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing)
- **Other cadence tells [practitioner].** These include one-sentence paragraphs (ChatGPT), smooth transitions instead of jagged ones, conclusions that restate the intro, clickbait pivots ("But here's the thing", "Here's where it gets interesting"), colon-led reveals, rhetorical-question openers, and one-word emphasis sentences ("Simple.") — [ehprybylski](https://ehprybylski.substack.com/p/current-ai-tells). Stock transitions such as "Moreover", "Furthermore" and "In conclusion" — [search summary of editing checklists](https://agentpatterns.ai/instructions/ai-writing-tell-catalogue/)

### Inferences
- For short form answers, the most damaging patterns are a closing "-ing" clause on every sentence, a "not just X, but Y" pivot, triads of adjectives ("collaborative, innovative, and impactful"), and a last line that sums up a moral ("This experience taught me that...").
- Em dashes are cheap to avoid and widely perceived as a tell, even though the evidence is model-dependent. Dropping them costs nothing.
- Mixing very short and long sentences, and letting a list have two or four items instead of three, counters the cadence tells.

### Gaps
- I found no study isolating "colon-led reveals" or "tidy moral endings" quantitatively. The evidence is editor and expert-annotator observation.
- Per-model em-dash numbers conflict across secondary sources, and the Freeburg per-model table was not accessible beyond its abstract.

## 3. Tone tells

### Takeaway
The tone tells are generic enthusiasm, inflated significance, vague attribution, reflexive hedging or both-sidesing, flattery, and abstraction in place of specifics. Recruiters name the downstream symptom directly: lack of personalization is the top way they spot AI letters (61.1%).

### Cited Findings
- **Significance inflation:** minor details get tied to broader movements, and things are called "pivotal", "a testament", or "setting the stage" — [Wikipedia](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing)
- **Vague attribution:** "Industry reports", "Observers have cited", "Experts argue", and "such as" lists implying unsupported breadth — [Wikipedia](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing)
- **Hedging disclaimers:** "While specific details are limited…", "based on available information" — [Wikipedia](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing). In nonfiction, "while x is true, y is also the case" and presenting both sides when it isn't needed — [ehprybylski](https://ehprybylski.substack.com/p/current-ai-tells)
- **Sycophancy and chatbot warmth:** "You're absolutely right!", "Certainly!" — [Wikipedia](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing). Also empathetic "we get it" openers, excessive reassurance, therapy-speak, and uplifting endings regardless of subject — [ehprybylski](https://ehprybylski.substack.com/p/current-ai-tells)
- **Generic specificity:** precise-sounding but unverifiable details. Also social proof without names, vague aphorisms ("growth happens at the edge of comfort"), and weighty metaphors that collapse on reflection — [ehprybylski](https://ehprybylski.substack.com/p/current-ai-tells)
- **Missing personality:** no personal anecdote, little emotional range, even tone throughout — [ehprybylski](https://ehprybylski.substack.com/p/current-ai-tells)
- **Recruiters:** lack of personalization (61.1%) and style or tone (59.8%) are the top AI cues — [Jobseeker survey](https://www.jobseeker.com/en/resume/articles/hr-trends-hiring-statistics). Overused words include "passionate", "dynamic" and "excited" — [HR.com](https://crm.hr.com/en/app/blog/2025/05/employers-concerned-as-61-of-applicants-use-ai-for_mauzl5ly.html)
- **Expert annotators** also used originality, clarity and formality cues, which detectors struggle to capture — [arXiv 2501.15654](https://arxiv.org/html/2501.15654v1)

### Inferences
- In job answers, company flattery ("your innovative, mission-driven culture") plus generic enthusiasm ("I'm thrilled by the opportunity") is the highest-risk tone combination. The fix is one concrete, checkable reason: a product feature used, a specific team, an engineering blog post, an actual project with numbers from the inventory.
- Replace abstractions ("drove impact across the stack") with nouns and numbers ("cut p95 latency from X to Y on the order service").

### Gaps
- There is no quantitative study of flattery or enthusiasm frequency in AI cover letters specifically. The evidence is surveys and practitioner reports.

## 4. How human writing differs

### Takeaway
Human text is less uniform. It has more variation in sentence length and perplexity (burstiness), plainer verbs (is/has, "wrote" rather than "authored"), more agentless passives, fewer participial clauses and nominalizations, real anecdotes, uneven structure, and some imperfections. None of these markers is proof alone, and humans are poor detectors on average. Frequent LLM users, though, are very accurate.

### Cited Findings
- **Burstiness and perplexity.** GPTZero defines burstiness as how much perplexity varies across a document. Low perplexity together with low burstiness indicates machine text. Its founder's rule of thumb is that perplexity above about 85 is more likely human — [GPTZero support](https://support.gptzero.me/hc/en-us/articles/15130070230551-How-do-I-interpret-burstiness-or-perplexity); [Tech & Learning](https://techlearning.com/news/what-is-gptzero-the-chatgpt-detection-tool-explained)
- **The burstiness framing is dated.** GPTZero's July 2026 support page says it stopped using perplexity and burstiness as its detection basis in autumn 2023 and moved to a deep-learning classifier. The metrics now mostly explain results — [GPTZero support](https://support.gptzero.me/articles/9585228410-how-do-i-interpret-burstiness-or-perplexity). One writer reports deliberately writing low-burstiness prose and getting flagged as AI, which is anecdotal — [cjblunt](https://cjblunt.com/perplexing-perplexity/)
- **Grammar.** Humans use more agentless passives (about twice GPT-4o's rate) and fewer participial clauses and nominalizations — [arXiv 2410.16107](https://arxiv.org/abs/2410.16107)
- **Wikipedia's "signs of human writing".** Simple "is/has" constructions, plain words ("wrote" rather than "authored"), superlatives and definitive claims, qualifiers like "perhaps", and wordy phrases like "in order to" — [Wikipedia](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing)
- **Sentence length.** Humans spread sentence lengths more widely, while LLMs cluster at 10-30 tokens — [arXiv 2308.09067](https://arxiv.org/pdf/2308.09067)
- **Practitioner view.** Humans make typos, vary rhythm, use jagged transitions, include anecdotes, don't put an emotional beat on everything, and repeat words for emphasis where AI avoids repetition — [ehprybylski](https://ehprybylski.substack.com/p/current-ai-tells)
- **Ineffective indicators** that should not be "fixed" for their own sake: perfect grammar, mixed registers, bland or fancy prose in general, and transition words alone — [Wikipedia](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing)
- **Detection accuracy.** One 2025 study found human accuracy no better than chance. In another, 57% of AI German theses and 64% of human ones were recognized. Detectors such as GPTZero and Pangram have non-trivial error rates and can be fooled by paraphrasing — [Wikipedia](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing). Frequent LLM users, by contrast, misclassified only 1 of 300 articles — [arXiv 2501.15654](https://arxiv.org/pdf/2501.15654v2)
- **Convergence.** Human writing is increasingly influenced by LLMs, which blurs the markers — [Wikipedia](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing)

### Inferences
- Recruiters who screen many applications are effectively "frequent LLM readers", the group Russell et al. found highly accurate. Assume the reader will notice clustered tells.
- The most robust human signal for a job answer is idiosyncratic, checkable specificity: named systems, numbers, a decision and its reason, an odd detail. Uneven structure helps too, such as a two-item list, a short sentence after a long one, or ending on a fact rather than a moral.
- Deliberately adding typos is not advisable. It hurts the application more than it helps.

### Gaps
- I found no study measuring burstiness specifically in application essays or cover letters.
- Current commercial detectors (GPTZero's 2026 deep-learning model, Pangram) do not publish which features they weight, so their behavior on short form answers is unknown.
