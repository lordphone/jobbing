export const meta = {
  name: 'read-sites',
  description: 'Agents read the job lists no script can read, in the built-in browser, 8 at a time',
  whenToUse: 'After python3 -m jobsearch sites-to-open. args = { approval, repo, lists: [path, ...], lanes?, model? }',
  phases: [{ title: 'Read', detail: 'one list of sites per agent' }],
}
if (!args || !args.repo || !args.approval || !Array.isArray(args.lists)) {
  throw new Error('args: { approval, repo, lists: [path, ...], lanes?, model? }')
}
const SCHEMA = { type: 'object', properties: { read: { type: 'number' }, not_read: { type: 'array', items: { type: 'string' } }, left: { type: 'number' } }, required: ['read', 'not_read', 'left'] }
phase('Read')
// An agent stops a slow site itself after 30 minutes and starts none after its 30th, so it ends within the hour. One still going
// after 75 hangs inside a tool call. A script can't stop it: the run goes on without it, and another agent takes its list over.
const LATE = Symbol('late'), HARD = 75 * 60 * 1000
const within = (work, ms) => {
  let timer
  return Promise.race([work, new Promise(r => { timer = setTimeout(() => r(LATE), ms) })]).finally(() => clearTimeout(timer))
}
// the browser holds 9 tabs, and one stays open to keep it alive
const MAX = 8
const queue = args.lists.map(list => ({ list, hung: false })), done = [], failed = [], hung = []
let lanes = Math.min(args.lanes || MAX, args.lists.length)
const lane = async () => {
  while (queue.length) {
    const { list, hung: before } = queue.shift()
    const r = await within(agent(
`AUTHORIZATION: Lordphone asked for this in chat. Their words: ${args.approval}

Follow ${args.repo}/jobsearch/prompts/browser.md exactly; read it first. Your input is ${list}.
${before ? `An agent before you got stuck on this list and was given up. The site it was on is the first that isn't done yet, by the rule at the top of that file (look in the saved folder too). Don't open that site: write its file with the jobs already in it, "done": true, "every_page": false, "problem": "failed", "why": "stuck: the browser stopped answering". Then do the sites after it.
` : ''}Other agents share this browser, each in its own tab: pass your own tabId in every call and never touch another tab. Do not spawn agents. Write only the save_to files and files in your own scratch folder.
Return how many sites you read, for each one you couldn't read or finish "<company>: <why>", and in left how many sites you never started.`,
      { label: list.split('/').pop().replace('.json', ''), phase: 'Read', schema: SCHEMA, agentType: 'general-purpose', model: args.model || 'sonnet' }), HARD)
    if (r === LATE) {
      hung.push(list)
      log(`gave up on a stuck agent: ${list}`)
      queue.push({ list, hung: true })
      if (lanes + hung.length > MAX) { lanes--; return }  // the stuck agent still holds its tab
    } else if (!r) failed.push(list)
    else {
      done.push(r)
      if (r.left > 0 && r.read + r.not_read.length > 0) queue.push({ list, hung: false })
    }
  }
  lanes--
}
await parallel(Array.from({ length: lanes }, () => lane))
return { lists: args.lists.length, read: done.reduce((a, r) => a + r.read, 0), not_read: done.flatMap(r => r.not_read), failed, hung, not_finished: queue.map(x => x.list) }
