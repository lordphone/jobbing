# Production failure

Questions about a system he owned that broke in production and what he changed.

---

## 5-day silent scheduled-job outage (Machina)

- question: Tell us about a time a system you owned failed in production. What did you change?
- company: Machina (Software / Infrastructure Engineer)
- date: 2026-12-27
- author: Claude (written by a form agent during the 2026-12-27 batch; he has not reviewed it)
- story: inventory `nb-cronjob-outage` (not in stories.md yet)

```text
I was the only backend author on SportsBreak, and the scheduled Kubernetes job that pushes live score updates to people's lock screens stopped running for 5 days without anyone being told. One run had been deployed with an empty image tag, so Kubernetes kept trying to pull an image that didn't exist. It doesn't count that as a failure, so the run stayed active. The job was set to never overlap with itself, which meant every later run was skipped while it waited on the stuck one.

I added two deadlines. One kills a run that has been active too long, and the other controls how late a missed run is still allowed to start. A stuck run can't block the ones after it anymore. I fixed the cause but not the detection. We still had no metric for whether each scheduled job had succeeded, and that's what I'd add next.
```

---

## Caught my own mistake (Ear)

- question: When was the last time you caught your own mistake before anyone else did? What was the mistake, and what did you change afterward? (Be specific. We value authenticity over polish)
- company: Bland (Internal Platform Engineer)
- date: 2027-01-01
- author: Claude
- story: `pj-ear` (inventory/projects.md)

```text
Last month, in Ear, a Mac dictation app I'm building by myself. When I stopped dictating, the last few words never got typed. The app watches the keyboard so it can hold Enter until your words are in, and the text it types passes through that same watcher. I was shutting the watcher down too soon, so the end of the sentence got lost. I fixed the order so the last words are typed before it shuts down. Later I found clicking elsewhere mid-sentence had a similar problem, so clicks now wait for the last words too.
```
