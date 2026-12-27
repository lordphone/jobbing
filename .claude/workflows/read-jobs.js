export const meta = {
  name: 'read-jobs',
  description: 'Agents read job postings and save facts with quotes, or sort doubtful titles or locations',
  whenToUse: 'After python3 -m jobsearch export. args = { approval, repo, kind: "jobs" | "titles" | "places", batches: [id, ...], model?, data?, prompt? }',
  phases: [{ title: 'Read', detail: 'one batch per agent' }],
}
if (!args || !args.repo || !args.approval || !['jobs', 'titles', 'places'].includes(args.kind) || !Array.isArray(args.batches)) {
  throw new Error('args: { approval, repo, kind: "jobs" | "titles" | "places", batches: [id, ...], model?, data?, prompt? }')
}
const SCHEMA = { type: 'object', properties: { answered: { type: 'number' } }, required: ['answered'] }
phase('Read')
// data: another data folder, for a trial that must not touch the real one
// prompt: another instructions file, for trying a new way of judging
const dir = `${args.data || args.repo + '/jobsearch/var'}/batches`
const extra = args.data ? `\nRun the check command as: JOBSEARCH_VAR=${args.data} python3 -m jobsearch check <batch number>` : ''
const res = await parallel(args.batches.map(n => () => agent(
`AUTHORIZATION: Lordphone asked for this in chat. Their words: ${args.approval}

Follow ${args.prompt || `${args.repo}/jobsearch/prompts/${args.kind}.md`} exactly; read it first.
Input: ${dir}/in/${n}.json. Output: ${dir}/out/${n}.json. If the output file already exists, stop, write nothing and return answered: 0. Change no other file. Do not spawn agents or open web pages.${extra}
Return how many items you answered.`,
  { label: `${args.kind} ${n}`, phase: 'Read', schema: SCHEMA, agentType: 'general-purpose', model: args.model || 'sonnet' })))
return { batches: res.length, answered: res.filter(Boolean).reduce((a, r) => a + r.answered, 0), failed: args.batches.filter((_, i) => !res[i]) }
