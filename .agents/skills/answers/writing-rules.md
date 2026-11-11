# Writing rules

Goal: every answer should read like Lordphone typed it himself, the way he'd explain his work to an engineer friend.

These rules come after the repo rules in `AGENTS.md`, which they do not override. Each rule says why, so apply the reason to cases the rule doesn't name.

## Facts

Every claim comes from `inventory/`. Never invent a metric, tool, outcome, feeling or anecdote, and that includes reasons he likes a company. If the answer needs a fact the inventory doesn't have, write `[ASK: ...]` in its place. A made-up detail is worse than a gap, because he has to defend it in the interview.

## Principles

1. **Answer in the first sentence.** People get to the point. Warming up with context or a thesis is what a model does.
2. **Tell what happened, not what it shows.** Say what broke, what he tried and what changed, and let the reader draw the conclusion. Claims about significance or lessons are the clearest sign of generated text.
3. **Every sentence carries something only he could write:** a named project, a real number, a decision and why he made it, a product detail he knows. Generic answers are what recruiters say they reject most. If a sentence would still be true for another candidate or another company, cut it.
4. **Use the words he'd say out loud.** Use everyday words someone off his team would understand, plain verbs, active voice and "I" for his part. Internal names (a service, a module, a team's jargon) make the reader translate, so describe what the thing does. Well-known tools like FastAPI or Kubernetes are fine.
5. **Write plain prose.** No bullets, bold, headers or em dashes in a free-text box. Formatting is the biggest measured gap between AI and human text, and nobody types markdown into an application form.
6. **Let it be uneven.** Mix short and long sentences, and don't group things in threes by default. A paragraph can end on a plain fact without tying anything up. Real stories are lumpy, and evenly balanced ones read as generated.
7. **Say things directly.** Only set up a contrast ("not X but Y") when the question asks for a comparison. Otherwise state Y.
8. **Stop at the last real point.** Don't add a summary, a moral or a line about the future. The reader already got it.
9. **Use few numbers.** Keep the one or two the story turns on and leave the rest for the interview. Stacking thresholds and parameters makes an answer read like a design doc.
10. **Include the limits if the inventory has them:** coursework only, what didn't work, what he'd redo. Being honest about what he hasn't done makes the rest believable. Never invent a failure just to sound humble.
11. **Match the length the question invites.** A short box gets 2 to 5 sentences. For an essay prompt, stay at or below the top of the stated range. Cut filler before facts.

## By question type

- **Why this company:** one real, checkable reason (a product he has used, something specific the company builds) linked to one piece of his own work. Don't praise the company or restate the JD. If you swapped in another company's name, the answer should stop making sense. With no real reason in the inventory, ask.
- **Project or hardest bug:** one problem told in depth, not a feature tour. Say what was going wrong, what he tried, what he picked and why, and what changed.
- **Skills:** each skill sits next to the place he used it. Only skills from `inventory/skills.md`, and say honestly how deep each one goes.
- **Behavioral:** the order is situation, action, result, but never label the parts. Most of the words go on what he did, including the option he rejected.

## Examples

These show the voice. Copy the way they're told, not their content. Never reuse an example's sentences, even when the answer draws on the same story. Tell it fresh from the inventory. Add his approved or self-written answers here as they come in, aiming for 3 to 5 that cover different question types.

<example>
If you searched "how did the dodgers do last night," you got WNBA articles and Godzilla articles. Searching "Los Angeles Dodgers" worked fine. So before searching, I swap the names in the question for the exact names our app uses, and search with those.
</example>

## Self-check after drafting

1. Read it aloud. Rewrite anything he wouldn't say to an engineer friend.
2. Check every sentence against principle 3, and cut or fix any sentence without an inventory fact.
3. Last, scan `references/ai-tells.md`. When a sentence hits something there, rewrite the sentence from the facts. Swapping in a synonym doesn't fix it.
4. Copy-paste text has no semicolons (repo rule).
