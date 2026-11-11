# Techniques for Short, Human-Sounding Job Application Answers (New-Grad SWE)

## Classic plain-writing advice that applies (Orwell, Strunk & White, Paul Graham, Zinsser)

### Takeaway
All four sources give the same core rules: short ordinary words, cut every word that does no work, active voice, concrete specifics over abstractions, and no stock phrases. Paul Graham adds that plain writing exposes empty content, which makes it useful as a self-check.

### Cited Findings
- Orwell's six rules ("Politics and the English Language", 1946), paraphrased: (1) never use a metaphor, simile or figure of speech you are used to seeing in print, (2) never use a long word where a short one will do, (3) if you can cut a word, cut it, (4) prefer active to passive, (5) never use a foreign phrase, scientific word or jargon if an everyday English equivalent exists, (6) break any of these rules sooner than say anything outright barbarous — [Duke Scientific Writing](https://sites.duke.edu/scientificwriting/orwells-6-rules/); [Open Culture](https://openculture.com/2016/05/george-orwells-six-rules-for-writing-clear-and-tight-prose.html)
- Orwell also gives a set of questions a writer should ask, one of them being "Could I put it more shortly?" — [Writers Write](https://www.writerswrite.co.za/?p=330471)
- Strunk & White, *Elements of Style* (4th ed.), rules include "Use the active voice", "Put statements in positive form", "Use definite, specific, concrete language", "Omit needless words". Example trims: "the fact that" becomes "because" or "since" — [Elements of Style 4th ed. (archive.org)](https://archive.org/stream/pdfy-2_qp8jQ61OI6NHwa/Strunk%20%26%20White%20-%20The%20Elements%20of%20Style%2C%204th%20Edition_djvu.txt)
- Strunk & White's guidance prefers the specific to the general, the definite to the vague, and the concrete to the abstract — [Baylor Writing Center](https://uwc.artsandsciences.baylor.edu/sites/g/files/ecbvkj1351/files/2022-12/style_tips_from_strunk_and_white.pdf). A standard commentary example contrasts "a period of unfavorable weather" (abstract) with "it rained for a week" (concrete) — [49 Writers](https://49writers.org/deb-le-mot-juste/)
- Paul Graham, "Write Simply": use ordinary words and simple sentences. Fancy words should be used only on purpose, "never ... by accident". Draft fast and then revise over days, cutting as you go. Plain writing exposes empty thinking: "If you say nothing simply, it will be obvious to everyone, including you." — [Paul Graham, Write Simply](https://paulgraham.com/simply.html)
- Zinsser, *On Writing Well*: calls clutter "the disease of American writing". Clutter is any word or phrase that takes up space without adding meaning, and redundant adverbs and vague qualifiers are the classic cases. He would bracket clutter in student drafts so students could judge whether each phrase did any work. He also prefers active voice to passive — [LitCharts ch. 3 Clutter](https://litcharts.com/lit/on-writing-well/chapter-3-clutter); [Shortform](https://www.shortform.com/blog/simple-writing/) (secondary summaries)

### Inferences
- Edit rules for application answers that follow from these sources:
  - Swap abstract nouns for the real thing ("a data pipeline" becomes "a Python job that pulled 2M rows from Postgres nightly").
  - Swap nominalizations for verbs ("performed an optimization of" becomes "sped up").
  - Delete intensifiers ("very", "truly", "deeply", "passionate").
  - Use active voice with "I" as the subject.
- Use Graham's test on every sentence: if it would be true of any candidate at any company, it says nothing. Cut it or replace it with a fact from the candidate's own inventory.
- Zinsser's bracket technique works for editing AI drafts too: bracket every phrase that adds no fact, then delete the brackets.

### Gaps
- I didn't read the primary texts of Zinsser or Orwell in full. The Zinsser points come from secondary summaries, apart from the widely quoted "disease" line.

## Techniques specific to application answers ("Why us", project, skills, behavioral)

### Takeaway
Coaches agree on one point: be specific. Name a real product you have used or a real experience, tie it to work you have done, and give evidence such as a number. Generic answers read as mass-applying. Recruiters mostly spot AI answers by their generic language and missing personal detail, not with detection tools.

### Cited Findings
- "Why do you want to work here": the common advice is to open with a specific product you have used, connect it to work you have already done, and back claims with evidence such as a number. A good answer is one that "could not fit just any company". Generic replies signal mass-applying — [Design Gurus (Freshworks)](https://www.designgurus.io/answers/detail/how-to-answer-why-do-you-want-to-work-at-freshworks); [Big Interview](https://resources.biginterview.com/why-do-you-want-to-work-here/); [HubSpot](https://blog.hubspot.com/marketing/why-do-you-want-to-work-here)
- One guide warns that "why here" is about the company, not a recap of your qualifications. It also warns against proposing a feature change too early, because it can backfire — [Built In](https://builtin.com/job-interview/why-do-you-want-work-here) (from search summary, not fetched in full)
- Recruiters flag AI-written cover letters mainly by generic language and missing personal detail. Most rely on gut instinct rather than detection tools. A TopResume 2024 figure says 67% of recruiters can identify AI letters (cited secondhand on a vendor blog, low reliability) — [CoverLetterCopilot](https://coverlettercopilot.ai/blog/recruiters-human-vs-ai-cover-letters)
- Another vendor-blog figure: 80% of recruiters view obviously AI-generated content negatively, but 63% view AI-assisted letters favorably when they are customized with real achievements. This is a low-reliability vendor stat, but the direction matches other reporting — [CoverLetterCopilot](https://coverlettercopilot.ai/blog/recruiters-human-vs-ai-cover-letters)
- About half of job seekers use AI tools to apply, which floods employers with low-quality applications — [FT via Slashdot](https://tech.slashdot.org/story/24/08/13/142256). Talent-acquisition staff are concerned about AI-written responses to application questions written with minimal effort — [Fortune](https://fortune.com/europe/2024/08/14/ai-indispensable-job-seekers-cv-resume-job-applications-recruiters)

### Inferences
- Because so many applicants use AI and recruiters judge by genericness, the most valuable rule is that each sentence must carry a fact only this candidate could write. That means a named course, project, number, tool, or product detail from the inventory.
- Per-question rules for a new-grad SWE:
  - **Why company:** start with the specific thing (a product feature you used, a technical blog post or open-source repo, or a problem domain that matches a project you built). Make one link to your own work. Stop. Don't list the company's values back to them, and don't restate the JD.
  - **Project:** open with what it does and who used it. Then give one hard technical problem, the decision you made, and its tradeoff. End with a result number if the inventory has one. A tradeoff or a limitation makes it sound real. "I'd redo the schema" is credible.
  - **Relevant skills:** name the skill and the place you used it in the same sentence ("Go, for the rate limiter in my internship"). Never give a bare list of adjectives.
  - **Length:** respect the form's limit. 2-5 sentences for short boxes is typical. Shorter answers survive better because filler is where AI tells live.
- Register: first person, contractions ("I'd", "didn't"), and sentences of mixed length. Contractions are rarely banned in style lists, but stiff, contraction-free prose is a common sign of LLM output. This is an inference, and I found no direct source.

### Gaps
- I found no rigorous study, only vendor surveys, on how recruiters read short application answers versus cover letters.
- GreatFrontEnd's engineer-specific "why work here" guide returned HTTP 429, so I couldn't read it.
- I found no HN thread directly on this topic in the searches I made.

## How people "humanize" AI drafts in practice (banned-phrase lists, voice samples, read-aloud)

### Takeaway
In practice people combine three things: (1) a banned-phrase and banned-structure list (stop-slop, Wikipedia's "Signs of AI writing"), (2) a voice guide built from the writer's own unedited samples, and (3) targeted editing feedback instead of "make it sound human". Lists alone don't create a voice. Samples alone let AI-isms leak back in.

### Cited Findings
- **stop-slop** (Hardik Pandya, a Claude skill on GitHub) bans phrase categories (throat-clearing openers, emphasis crutches, business jargon, all adverbs, vague declaratives, meta-commentary). It also bans structures (binary contrasts, negative listings, dramatic fragmentation, rhetorical setups, false agency, narrator-from-a-distance voice, passive voice). Sentence-level rules: no em dashes, no sentences opening with a Wh- word, no staccato fragments, no lazy extremes, active voice. It scores drafts 1–10 on Directness, Rhythm, Trust, Authenticity and Density, and anything under 35/50 gets revised — [stop-slop GitHub](https://github.com/hardikpandya/stop-slop)
- stop-slop's phrase list includes:
  - Openers: "Here's the thing:", "The truth is", "It turns out", "Let me be clear".
  - Emphasis: "Full stop.", "Let that sink in.", "Make no mistake".
  - Jargon with swaps: navigate becomes handle, unpack becomes explain, lean into becomes accept, landscape becomes field, deep dive becomes analysis, moving forward becomes next.
  - Intensifiers: really, just, literally, genuinely, honestly, actually, deeply, truly, fundamentally, crucially.
  - Fillers: "At its core", "In today's [X]", "It's worth noting", "When it comes to", "In a world where".
  - Telling instead of showing: "This is what leadership actually looks like".
  - Vague importance claims: "The stakes are high", "The implications are significant".
  - Source: [stop-slop phrases.md](https://raw.githubusercontent.com/hardikpandya/stop-slop/main/references/phrases.md)
- **Wikipedia:Signs of AI writing** (WikiProject AI Cleanup) lists these tells:
  - Inflated significance: "stands as", "is a testament", "pivotal moment", "indelible mark".
  - Superficial "-ing" tails: "highlighting its importance", "reflecting broader trends", "fostering".
  - Vague attributions: "experts argue".
  - Formulaic "despite challenges..." passages.
  - AI vocabulary: delve, crucial, pivotal, tapestry, testament, underscore, showcase, intricate, vibrant.
  - Copula avoidance: "serves as", "boasts" instead of "is" or "has".
  - Negative parallelism: "not just X, but Y" and "it's not X, it's Y".
  - Rule-of-three lists.
  - The page stresses that density matters more than any single word, and that these are signs, not proof.
  - Source: [Wikipedia: Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing)
- Coverage of the same page notes that smoothing specific facts into generic statements is itself a tell — [FlowingData](https://flowingdata.com/2025/10/20/signs-of-ai-writing-on-wikipedia/)
- **Voice from samples** (Blattman's "voice pack" guide):
  - Collect writing you still stand behind, sorted by type. For email, use a random sample of about 100 sent messages, not favorites.
  - Separate your words from quoted text, and flag anything AI helped write.
  - Annotate each sample with its audience and purpose.
  - Have the AI find consistent habits and cite the passages behind each one, then correct its reading.
  - Write a core guide plus per-genre guides, with annotated examples and an avoid-list.
  - Correct specific problems ("they already know the background, cut the context") instead of saying "make it shorter".
  - If you can't name what's wrong, ask for two versions and say which you prefer and why.
  - Source: [Blattman, Teaching AI Your Voice](https://claudeblattman.com/build-your-own/voice/)
- Other voice guides:
  - Without negative constraints, the LLM slips AI-isms back into your voice.
  - A 300–500 word style guide works best paired with samples. A guide says what to avoid but can't show what you sound like.
  - Match samples to the target format, since your email voice differs from your blog voice.
  - A voice prompt can't create a voice the source material lacks.
  - Sources: [Mailmeteor](https://mailmeteor.com/blog/ai-writing-style); [FindSkill](https://findskill.ai/courses/ai-for-writers/lesson-6-voice-style); [Arslan substack](https://arslandg.substack.com/p/the-non-technical-persons-cheat-sheet) (via search summary)
- Read-aloud: Tech Interview Handbook advises writing bullet outlines rather than scripts and practicing them aloud so answers sound natural — [Tech Interview Handbook](https://www.techinterviewhandbook.org/behavioral-interview/)

### Inferences
- A workflow suited to this repo: generate only from inventory facts plus his own voice samples (unedited chat or email he wrote himself). Run a banned-list pass (stop-slop plus the Wikipedia vocabulary). Then do a read-aloud pass: any sentence he wouldn't say to a friend gets rewritten.
- A short banned list for application answers: passionate, thrilled, excited to, delve, leverage, utilize, robust, seamless, cutting-edge, pivotal, crucial, testament, tapestry, journey, landscape, "I am confident that", "not only X but Y", "align with your mission", "fast-paced environment", "I believe my skills make me a strong fit", any closing summary sentence, triplet lists of adjectives, and em dashes.
- Prompt pattern: give facts as bullets, a word limit, two or three of his own samples, and the banned list. Ask for an answer "as he'd type it into the box in five minutes". Then ask the model to flag any sentence that contains no inventory fact.

### Gaps
- I didn't verify stop-slop's exact current phrase count. Third-party counts differ.
- I found no controlled evidence that these edits change recruiter outcomes. Support is practitioner consensus only.

## Behavioral stories that sound real (STAR without labels, numbers, reflection)

### Takeaway
Use STAR as a hidden skeleton, not as labels. Put most of the words into your own actions and the alternatives you weighed. Use "I" for your part. Give a measurable result, and close with a short reflection on what you learned or would change.

### Cited Findings
- Tech Interview Handbook:
  - In the Action, say what you did, why, and what alternatives you considered. Pay special attention to Actions, since they show the behaviors being assessed.
  - The Result should include what you learned and what you did after.
  - Add a fifth "R" for Reflection.
  - Frame the task as a goal you set yourself where true.
  - Prepare 3–5 high-involvement stories across categories (launch, deadline or failure, mentoring, mistakes).
  - Outline in bullets rather than memorizing scripts.
  - Source: [Tech Interview Handbook](https://www.techinterviewhandbook.org/behavioral-interview/)
- Saying "we" instead of "I" is a common mistake. Name your specific role — [DEV Community (OfferBull)](https://dev.to/offerbull_7816fe72f10d9bc/how-to-answer-behavioral-interview-questions-using-the-star-method-with-ai-practice-tips-12ge); [study portal](https://senior-dot-net-study-portal.dloizides.com/practice/sub-notes/behavioral-questions.html)
- Candidates tend to be thin on the Action, and results should be measurable — [DEV Community (Pattanashetti)](https://dev.to/shashikumar_pattanashetti/mastering-the-star-method-a-guide-to-behavioral-tech-interviews-23gp). Spoken answers should run about 90 seconds — [study portal](https://senior-dot-net-study-portal.dloizides.com/practice/sub-notes/behavioral-questions.html)

### Inferences
- In written form: one sentence of situation (with a concrete stake such as a deadline, a user, or a bug). Then 2–3 sentences of "I" actions, including the option you rejected. One sentence with the real number. One sentence on what you'd do differently. Never write "Situation:" or "Result:".
- Admitting a mistake or a tradeoff is the strongest realism signal, and the reflection step makes room for one. It must be a real one from the inventory, not an invented flaw.

### Before/after examples (illustrative; bracketed facts are placeholders for inventory facts)

The placeholder facts in brackets must come from `inventory/`. Never invent them.

**Why company**
- Before (AI-style): "I am deeply passionate about [Company]'s mission to revolutionize the payments landscape. Your commitment to innovation and excellence aligns perfectly with my values, and I am excited to leverage my skills in a fast-paced environment."
- After: "I've used [product] since [context] and the part I keep noticing is [specific feature]. In [project], I built [similar thing] and ran into [concrete problem], so I'd like to work on it at [Company]'s scale."
- Rules applied: lead with the specific thing, make one link to your own work, cut the mission and values talk, use contractions, no closing summary.

**Project**
- Before: "I spearheaded the development of a robust, scalable full-stack application that seamlessly integrated cutting-edge technologies, showcasing my ability to deliver impactful solutions."
- After: "I built [what it does] for [who used it] in [stack]. The hard part was [specific problem]. I tried [option A], it [failed because...], so I switched to [option B]. That got [metric]. If I did it again I'd [real change]."
- Rules applied: concrete nouns, one problem, the alternative you weighed, a number, an admitted tradeoff.

**Relevant skills**
- Before: "I possess strong proficiency in Python, Java and SQL, along with excellent problem-solving, communication and teamwork skills."
- After: "Python is what I use most: [project] and [internship task]. I've written SQL against [real DB] for [purpose]. I know Java from [course] but I haven't shipped production Java."
- Rules applied: each skill sits next to where it was used, the triplet of soft skills is gone, and the limit is honest.

**Behavioral**
- Before: "Situation: Our team faced a challenging deadline. Task: I needed to ensure success. Action: I collaborated effectively with stakeholders. Result: We delivered the project successfully, which taught me the value of communication."
- After: "[Two days] before [deadline], [concrete failure]. I [specific action] instead of [rejected option] because [reason]. We shipped on [date] with [number]. Next time I'd [real change], because the root cause was [mine or the process]."
- Rules applied: no labels, "I" for the actions, the alternative weighed, a real number, a reflection.

### Gaps
- Sources are mostly interview-prep sites of mixed quality. I found no authoritative research on written behavioral answers specifically. The before/after pairs above are constructed illustrations, not quotes from sources.
