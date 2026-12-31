export const meta = {
  name: 'read-sites',
  description: 'Agents read the job lists no script can read, in the built-in browser, 8 at a time',
  whenToUse: 'After python3 -m jobsearch sites-to-open. args = { approval, repo, lists: [path, ...], lanes?, model? }',
  phases: [{ title: 'Read', detail: 'one list of sites per agent' }],
}
if (!args || !args.repo || !args.approval || !Array.isArray(args.lists)) {
  throw new Error('args: { approval, repo, lists: [path, ...], lanes?, model? }')
}
const SCHEMA = { type: 'object', properties: { read: { type: 'number' }, not_read: { type: 'array', items: { type: 'string' } } }, required: ['read', 'not_read'] }
phase('Read')
// the browser holds 9 tabs, and one stays open to keep it alive
const queue = [...args.lists], done = [], failed = []
const lane = async () => {
  while (queue.length) {
    const list = queue.shift()
    const r = await agent(
`AUTHORIZATION: Lordphone asked for this in chat. Their words: ${args.approval}

Follow ${args.repo}/jobsearch/prompts/browser.md exactly; read it first. Your input is ${list}.
Other agents share this browser, each in its own tab: pass your own tabId in every call and never touch another tab. Do not spawn agents. Write only the save_to files and files in your own scratch folder.
Return how many sites you read, and for each one you couldn't read "<company>: <why>".`,
      { label: list.split('/').pop().replace('.json', ''), phase: 'Read', schema: SCHEMA, agentType: 'general-purpose', model: args.model || 'sonnet' })
    if (r) done.push(r); else failed.push(list)
  }
}
await parallel(Array.from({ length: Math.min(args.lanes || 8, args.lists.length) }, () => lane))
return { lists: args.lists.length, read: done.reduce((a, r) => a + r.read, 0), not_read: done.flatMap(r => r.not_read), failed }
