# Projects & Leadership

Usually 1–2 lines at the bottom. ECE fellow is leadership; the other two are projects.

## ld-ece-fellow

tags: leadership
facts:
- ECE Leadership & Engagement Fellow
- CMU
- Aug 2026 -- present
- owns budgeting, marketing, and outreach for ECE student programs
- company-sponsored hackathons, alumni events, tech event outings
approved:
- default: **ECE Leadership & Engagement Fellow** (CMU, Aug 2026 -- present): Own budgeting, marketing, and outreach for ECE student programs — company-sponsored hackathons, alumni events, and tech event outings.

## pj-my-av

tags: ml, systems
facts:
- https://github.com/lordphone/my-av
- PyTorch CNN-GRU
- real-time prediction of steering angle and speed
- from 20-frame (1s) video
- 33 hours of Comma2k19
- data pipeline: shuffling, temporal windowing, 240×320 frame processing
- trained on local CUDA and GCP Vertex AI
- streaming inference
approved:
- default: **my-av:** Built a CNN-GRU model that predicts steering angle and speed from 20-frame (1s) video; processed 33 hours of Comma2k19 footage and ran streaming inference on local CUDA and GCP Vertex AI.
- short: **my-av:** Built a CNN-GRU that predicts steering and speed from 1s video; trained on 33 hours of Comma2k19 on local CUDA and GCP Vertex AI.
- pipeline: **my-av:** Developed a PyTorch CNN-GRU for real-time steering-angle and speed prediction from 20-frame (1s) video; built a data pipeline over 33 hours of Comma2k19 with shuffling, temporal windowing, and 240×320 frame processing.
- training: **my-av:** Trained locally and on GCP Vertex AI and implemented streaming inference for autonomous driving.

`pipeline` and `training` are two bullets. Use both only when this project gets two lines.

## pj-wisconsin-autonomous

tags: systems, embedded
facts:
- Wisconsin Autonomous, Vehicle Integration
- integrated wheel-speed encoders on the competition rover
- voltage-to-frequency converters
- streamed / transmitted real-time data to the onboard NVIDIA Jetson
note: source paste was cut off after "transmitting real-time data to"; Jetson is from the current resumes.
approved:
- default: **Wisconsin Autonomous:** Integrated wheel-speed encoders on the competition rover and streamed real-time data to the onboard NVIDIA Jetson.
- encoders: **Wisconsin Autonomous:** Integrated wheel-speed encoders with voltage-to-frequency converters and streamed real-time data to the onboard NVIDIA Jetson.

## pj-codingplans

tags: llm, fullstack
facts:
- codingplans: website informing the public which LLM coding/token plans are trustworthy and worth the money
- bought plans out of pocket from companies including Z.AI, MiniMax, and Kimi
- task-specific tests: KV cache, long context, needle-in-a-haystack
- results show which providers nerfed caching or heavily quantized their models (cost-saving measures against users' interests)
- motivation: understand token cost without subsidization; keep providers in check as plans get more expensive
note: dates, stack, and URL not given yet.
approved:
- default: **codingplans:** Building a website that rates LLM coding/token plans; bought plans from Z.AI, MiniMax, and Kimi and tested KV caching, long context, and needle-in-a-haystack to show which providers nerfed caching or heavily quantized their models.

## pj-badminton-courts

tags: llm, personal
facts:
- personal tool built with AI coding tools
- he hosts a group of CMU badminton players every weekend
- manages everybody's usernames and passwords so the group can guarantee it has courts to play on
note: for written answers; not printed on resumes yet. Stack and dates not given.


## pj-cs537-os

tags: systems, c, concurrency, operating-systems
facts:
- UW–Madison undergraduate CS 537 operating systems coursework; user confirms writing multiple projects
- saved source: /Volumes/Recycle Bin/Files/school/UW-Madison/CS 537/
- C quicksort project (`p3a/psort.c`): recursive partitioning, pthread worker creation, mutex-protected thread-count updates, condition-variable completion signaling, dynamically allocated worker arguments, sorted-order check
- experience with C pointers, arrays, structs, dynamic allocation, recursion, and POSIX threading
- team xv6 project (`p3b/cs537-p3b`): contributed user-space syscall entry points (`usys.S`, commit 051d336, Lordphone Wen) and `sys_clone` wrapper (`sysproc.c`, commit 940d788, lordphone)
- `sys_clone` retrieves four pointer arguments with `argptr`, returns an error on argument failure, and calls kernel `clone`
- familiarity with the user/kernel system-call boundary and xv6 syscall argument handling
notes:
- inspected source and local Git history on 2026-10-08; did not build or run these archived projects
- quicksort archive is a prototype: DATA_LENGTH=100 versus worker-spawn threshold >100000; do not claim measured parallel speedup or production correctness
- kernel `clone` implementation is attributed to teammate Garry; do not claim sole ownership
- `join` is a stub returning 888; do not claim completed kernel threading or join support
- p4 contains starter/example files and stubbed MFS library operations; authorship and completed filesystem implementation are not established
- these files support C experience, not C++ experience
approved:
- default: Implemented a pthread-based quicksort in C for UW–Madison operating systems coursework and contributed xv6 system-call entry points and a clone wrapper with pointer-argument validation.

## pj-jobbing

tags: llm, agents, personal
resume: leave off every resume unless it becomes impressive; he decides when (his rule, 2026-12-30).
facts:
- https://github.com/lordphone/jobbing (public), started 2026-09-14
- personal job-search system built and run with Claude Code: agent skills plus Python scripts
- tracks 2027 new-grad hiring at ~1,900 companies; Sonnet sub-agents research 20 companies each, using only each company's own job board as proof a role is open
- validate.py checks every agent's research file and sends failures back for a rerun (missing or stale file, a status outside the format, a posting from the last run dropped with no reason)
- tailors a one-page LaTeX resume per application from an experience bank; rule: never invent a metric, tool, title or outcome; each resume gets a selection.md mapping every bullet to inventory facts, and a page-fill check (pdftotext bounding boxes, then a visual render)
- 130+ tailored applications logged in a tracker
- form-filling skill: the agent fills applications in a browser but never types passwords or solves CAPTCHAs, and submits only after his explicit yes per form
note: facts read from the repo on 2026-10-29.
