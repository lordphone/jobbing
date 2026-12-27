# Project deep dive

Questions that ask for one project or feature end to end: what it does, why, a challenge or tradeoff, and how it was built.

---

## Full-stack feature, challenge, and AI use

- question: Describe one full-stack application or feature you built (internship or personal project). What does it do, and why did you build it? What was one technical challenge or tradeoff you worked through? How did you use AI while building it and how did it help? Add a link (repo, paper, or demo) if you have one.
- company: Quora (Full Stack Software Engineer, New Grad)
- author: him (rewritten from his draft, commit f1e08743)
- date: 2026-10-20
- story: [agent-cache](../stories.md#agent-cache); inventory `nb-catalog-cache`, `nb-server-driven-ui`, `nb-ownership`

```text
I built the World tab for SportsBreak (along with most of the rest of the app), a sports news app I worked on during my internship at NewsBreak (https://apps.apple.com/app/id6762649287). It's the app's landing page, giving users direct access to the sports news relevant to them.

When I started on the project, the mostly frontend iOS app was making 25 to 30 separate requests just to load that one page, and every layout change needed another App Store review. I moved the work to the backend with a backend-for-frontend design, so the app now makes one call to a single FastAPI endpoint to render the page. The response also describes the layout, so we could add new sections without shipping an app update.

A challenge I ran into was caching. As our user base grew, the Kubernetes pod's memory kept creeping toward its limit. It turned out the original cache was keyed by user, so every user had their own 13 MB copy of basically the same catalog and nothing was ever reused. I re-keyed it on the content instead, so everyone shares one copy of about 11 MB and memory no longer grows with every new user.

That cache was written by an AI agent. The code looked clean and my tests passed, which is why it got through. I used coding agents for most of what I wrote at NewsBreak, and they're how I kept up as the only iOS engineer and the main backend author. But the cache changed how I review their output. Now I also ask what the code will cost once real traffic hits it, not just whether it works.
```

---

## Most complex project

- question: Please describe your most complex project.
- company: Formlabs (Software Engineer, API & Automation)
- date: 2026-10-23
- story: [retired-detector](../stories.md#retired-detector); inventory `nb-llm-pipeline`, `nb-retired-detector`

```text
The most complex thing I've built was the breaking-news alert system for SportsBreak, a sports app I worked on during my NewsBreak internship. When something big happened to a team you follow, the app was supposed to notify you within a few minutes, and it shouldn't bother you with stories that don't matter.

My first try ranked stories by how many publishers wrote about them. I ran it on real traffic without sending anything, and after 19 hours it was clear it didn't work. By the time enough sites cover a story, it's already hours old. So I threw it out and started over.

The new version runs as a scheduled job on Kubernetes. It pulls in new articles, has an LLM score how important each one is, and compares that score to what's normal for that topic over the past week. Before sending, it checks whether the user already got an alert about the same event, and nobody gets more than 2 a day.

Before letting it reach real phones, I ran it silently for 11 days and logged why it did or didn't send each alert. Going through those by hand, I noticed the LLM scored fluff about the same as real news. So I added a step that just asks whether something actually happened. That took filler from about a third of alerts down to 4%. It's live now, and the typical user gets fewer than 2 alerts a day.
```

---

## Project you're proud of

- question: Please write a short note on a project you're proud of:
- company: Cursor (Software Engineer, New Grad 2027)
- date: 2026-11-11
- author: Claude (written by a form agent during the 2026-11-10 batch; he has not reviewed it)
- story: [agent-cache](../stories.md#agent-cache); inventory `nb-ownership`, `nb-server-driven-ui`, `nb-catalog-cache`

```text
I'm proudest of SportsBreak, a sports news iOS app I worked on during my internship at NewsBreak (https://apps.apple.com/app/id6762649287). I was the primary iOS engineer and the only backend author, so I got to own the product from the SwiftUI screens down to the FastAPI service behind them.

The part I like most is the World tab, the app's landing page. When I picked it up, the app made 25 to 30 requests just to load it, and every layout change had to wait on App Store review. I moved that work to the backend, so the app now makes one call and the response describes the layout itself. That let us add new sections without shipping an app update, and if the app sees a section type it doesn't know, it just skips it instead of breaking the page.

I wrote most of it with coding agents, and that's also where I learned to review them properly. An agent wrote the catalog cache, and it looked clean and passed my tests, but it was keyed per user, so every user got their own 13 MB copy and nothing was ever reused. I re-keyed it on the content, and now everyone shares one copy of about 11 MB. Since then I check what agent code will cost under real traffic, not just whether it works.
```

---

## Build-team experience / something you built (owned, failed, tested)

- question: Formula SAE, Formula Electric, Baja, robotics or similar build-team experience: name your team, subsystem and one result you personally delivered. If none, describe a comparable hands-on project. (Optional.) (JD also asks for a short description of something you built: what you owned, what failed and how you tested the fix.)
- company: Relling Systems (Robotics Software Engineer - New Grad)
- date: 2026-11-11
- author: Claude (written by a form agent during the 2026-11-10 batch; he has not reviewed it)
- story: not in stories.md yet; inventory `pj-wisconsin-autonomous`, `nb-ownership`, `nb-fastapi-backend` (`regression`)

```text
At UW-Madison I was on Wisconsin Autonomous, on the Vehicle Integration subsystem. The result I personally delivered was the rover's wheel-speed sensing: I integrated the wheel-speed encoders through voltage-to-frequency converters and streamed the readings in real time to the onboard NVIDIA Jetson.

The thing I've owned most end to end is the backend for SportsBreak, a sports news iOS app I worked on during my NewsBreak internship. I was the only backend author, from the first commit to 89 FastAPI endpoints on Kubernetes. One failure that stuck with me: the production MongoDB cluster was older than 4.4 and rejected a $meta query that one of our search legs depended on. That leg died silently, but the endpoint still returned HTTP 200, so nothing in the logs looked wrong.

To test the fix and keep it fixed, I made my hand-written MongoDB fake reproduce the production cluster's behavior and raise on that query. That raise is the regression test. If anyone writes the query that way again, the suite fails before it ships. The full suite, about 1,450 tests, runs offline in 0.17 seconds and gates every merge in CI.
```

---

## Favorite thing you have built (Julius AI)

- question: What your favorite thing you've built or had a chance to work on
- company: Julius AI (Software Engineer - Product, New Grad)
- date: 2026-11-11
- author: Claude (written by a form agent during the 2026-11-10 batch; he has not reviewed it)
- story: `nb-agentic-search` (inventory/newsbreak.md)

```text
My favorite thing I've built is the AI search in SportsBreak, the sports news app I worked on during my NewsBreak internship (https://apps.apple.com/app/id6762649287). It's one streaming endpoint that takes a question like "how did the Dodgers do last night" and answers it with cited sources.

What I liked most was deciding how much to let the model decide. On the first question, the code plans the retrieval and the model just writes the answer, so it's fast and predictable. On follow-ups, the model picks from 5 tools like scores and standings, but it's capped at 3 hops and 45 seconds so it can't wander off. The model also never writes a link itself. It only cites a source by number and the server fills in the real URL, so it can't make one up.

The hardest part was the search itself. The raw question pulled in WNBA and Godzilla articles for a Dodgers query. I tried embeddings to figure out which team a question was about, but they kept returning one blurry match, so I wrote a deterministic entity resolver instead. It got 20 out of 20 real logged queries right that used to return nothing, in about 0.4 ms each.

```

---

## Most beautiful technical idea

- question: What is the most beautiful technical idea you've ever encountered?
- company: Cohere (Web Developer)
- date: 2026-11-11
- author: Claude (written by a form agent during the 2026-11-10 batch; he has not reviewed it)
- story: inventory `nb-server-driven-ui`

```text
The most beautiful idea I've run into is server-driven UI. Instead of hardcoding a screen into the app, the server sends back a description of the layout, and the app only knows how to draw each piece. The screen becomes data.

What I find beautiful about it is how much it takes away. A mobile app normally needs a new release and an App Store review for every layout change. With server-driven UI, the app learns a small set of building blocks once, and after that a new page is just a different response. It's the same reason the web works so well. Your browser doesn't need an update for every new website.

I built this for SportsBreak, a sports news app I worked on during my internship at NewsBreak. Its landing page used to make 25 to 30 requests, and every layout change waited on review. I moved it behind one backend call whose response describes the page, across 27 widget types, so we could add new sections to the feed, topics catalog and search without shipping an app update. My favorite part is one small rule: if the app sees a widget type it doesn't know yet, it skips it instead of breaking the page. That rule is what lets the server keep moving ahead of the app.

It's also a big part of why this role appeals to me. A CMS-driven site like cohere.com runs on the same idea, where editors change a page by changing content, not code.
```

---

- question: What is the strongest evidence that you would be exceptional in this role? Be specific and quantify the result.
- company: Hedge (Software Engineer, New Grad)
- date: 2026-12-20
- author: Claude (he asked for "chill slightly quirky"; not yet reviewed)
- story: inventory `nb-llm-pipeline`, `nb-fastapi-backend`

```text
I built a breaking-news alert system at NewsBreak that people actually got on their phones. The first version scored every article from 0 to 100 and sent the top ones, and it kept sending junk. So I hand-graded a pile of alerts and found that stories where nothing had happened scored a median of 89, and confirmed events scored 90. A better threshold was never going to fix that. I added a step where the model first says whether the event happened, is speculation, or isn't an event at all, then ran the whole thing in shadow on production traffic for 11 days with a logged reason for every decision. Filler went from 34% of alerts to 4%, and then it went live. I was also the only backend author on that app from the first commit, and it reached about 6,000 installs.
```

---

- question: What's a project you've worked on that you're proud of?
- company: Monogram (Software Engineer, Agent Capabilities)
- date: 2026-12-20
- author: Claude (written by a form agent during the 2026-12-20 batch; he has not reviewed it)
- story: inventory `nb-agentic-search`

```text
The project I'm proudest of is the AI search I built for SportsBreak, the sports news app I worked on during my NewsBreak internship (https://apps.apple.com/app/id6762649287). You ask it something like "how did the Dodgers do last night" and it streams back an answer with sources.

The decision I spent the most time on was how much freedom to give the model. On the first question, my code does the retrieval and the model only writes the answer, so it's fast and predictable. On follow-ups the model can call five tools, things like scores and standings, with a cap on hops and time so it can't loop forever. It also can't write a link. It cites a source by number and the server fills in the real URL, so every citation points to an article that exists.

Search itself was the hardest part. If you searched the Dodgers question as typed, you got WNBA and Godzilla articles. I tried embeddings to work out which team the question meant, and they kept landing on one blurry match. So I switched to plain rules that swap the names in the question for the exact team names the app uses. That got 20 of 20 real logged queries right that used to return nothing.
```

---

- question: What's the most impressive thing you've built? Tell us what it does, your role, and what was hard about it.
- company: Netic (Software Engineer, Product, New Grad)
- date: 2026-12-27
- author: Claude (written by a form agent during the 2026-12-27 batch; he has not reviewed it)
- story: [agent-cache](../stories.md#agent-cache); inventory `nb-ownership`, `nb-app-store`, `nb-server-driven-ui`, `nb-catalog-cache`

```text
SportsBreak, a sports news iOS app I worked on during my internship at NewsBreak (https://apps.apple.com/app/id6762649287). I was the primary iOS engineer and the only backend author, so I worked on everything from the SwiftUI screens to the FastAPI service behind them. It went live about 20 days into my internship and reached about 6,000 installs.

The hard part was the landing page, which shows you news for the sports and teams you care about. The app was making 25 to 30 requests just to load it, and every layout change had to wait for App Store review. I moved that work to the backend, so the app makes one call and the response also describes the layout. After that we could add new sections without an app update. If the app gets a section type it doesn't know, it skips it and the rest of the page still loads.

Then the server's memory started climbing toward its limit as more people joined. The page's cache was keyed by user, so everyone had their own 13 MB copy of nearly the same data. A coding agent had written that cache and my tests passed, so I didn't catch it until it was in production. I changed the key to the content itself, and now everyone shares one 11 MB copy.
```

---

- question: What's the most impressive thing you've built? Tell us what it does, your role, and what was hard about it.
- company: Netic (Forward Deployed Engineer, New Grad)
- date: 2026-12-27
- author: Claude (written by a form agent during the 2026-12-27 batch; he has not reviewed it)
- story: [retired-detector](../stories.md#retired-detector); inventory `nb-llm-pipeline`, `nb-retired-detector`

```text
The breaking-news alerts in SportsBreak, a sports news app I worked on during my internship at NewsBreak. When something big happens to a team you follow, you get a push. An LLM scores each new article, my code compares that score to what's normal for the topic, and a last LLM check keeps you from getting two alerts about the same event. I designed and built the whole pipeline.

The hard part was getting it to know what's worth buzzing someone's phone for. My first version went by how many publishers had covered a story. I ran it on production traffic without sending anything, and after 19 hours, 20 of the 26 alerts it would have sent were more than 6 hours old. I deleted it two days after writing it.

The second version had the LLM score articles from 0 to 100. I graded alerts by hand and found that stories where nothing had happened scored a median of 89, and confirmed events scored 90. No cutoff could separate those. So I had the model also say whether the event happened, was speculation or wasn't an event at all, and used that as a filter. I ran it silently for 11 days with a logged reason for every decision, then turned it on for real users. Filler went from 34% of alerts to 4%. The filter has a cost, since it also blocked 13% of the good alerts.
```

---

## Most technically difficult thing built (Machina)

- question: What is the most technically difficult thing you have built, and what made it hard?
- company: Machina (Software / Infrastructure Engineer)
- date: 2026-12-27
- author: Claude (written by a form agent during the 2026-12-27 batch; he has not reviewed it)
- story: [retired-detector](../stories.md#retired-detector); inventory `nb-llm-pipeline`, `nb-retired-detector`

```text
The breaking-news alerts for SportsBreak, a sports app I worked on during my NewsBreak internship. When something big happened to a team you follow, your phone was supposed to buzz within minutes, and it had to stay silent for everything else.

My first version waited for several publishers to cover a story. I ran it on production traffic without sending anything, and after 19 hours I could see it was typically 15 hours behind the first article. I deleted it and started over. The new version has an LLM score each article as it arrives, compares that score with the past week for the same topic, and checks whether you already got an alert about the same event.

The scores were the hard part. I graded alerts by hand and found that stories where nothing had happened had a median score of 89 out of 100, and confirmed events had 90, so no cutoff could separate them. I added a step where the model has to say whether the event happened, is speculation, or isn't an event at all. I also tried a rule that caught 91% of the filler, but it would have killed the two real alerts that reached the most people that day, so I dropped it. After 11 days of silent runs with a logged reason for every decision, filler was down from 34% of alerts to 4%, and it went live.
```
