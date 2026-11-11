# Verkada — Software Engineer - Computer Vision — selection

## NewsBreak title
AI Engineer Intern — JD is ML product work ("implement and deploy machine learning models", "prototype new features"). Heading plain "NewsBreak": not a new-venture JD.

## Used
- nb-ownership / nb-swiftui-app (believable): SportsBreak shipped, primary iOS + sole backend, ~6,000 installs, 1,119 peak DAU ("design, develop, test, deploy, maintain")
- nb-llm-pipeline (believable): embed, LLM score, LLM dedupe, 11-day production shadow, filler 34% → 4% (deploying and validating a model-driven pipeline)
- nb-agentic-search: hybrid retrieval (substring + Mongo $text + bge vector, RRF), deterministic entity resolver, 20/20 logged queries that returned nothing
- nb-retired-detector: deleted own detector after 19h production data showed a 15h median lag; kept as offline ground truth (evaluating against real data)
- nb-fastapi-backend (believable): 89 endpoints, 7 CronJobs on EKS, ~1,450 offline tests, ruff/pyright/pytest gate ("test, deploy")
- hd-lead-mvp + hd-langchain-apis + hd-mentor-process: 2 bullets (fill)
- za-mock-interview + za-auth-db (user-testing iteration, recruiters) / za-demos-contracts (three 200–500-person companies): 2 bullets
- cm-psc + cm-nl-safety: 2 research bullets — PSC beat Adaptive MPC in 3-DOF vehicle sims incl. ice; Bayesian estimators (LuGre); NL → formal specs with multi-turn LLMs. Kept because the JD asks for a Master's and algorithm work
- pj-my-av (pipeline + training fused): PyTorch CNN-GRU from 20-frame video, 33h Comma2k19, 240×320 frames, local CUDA + Vertex AI, streaming inference — the closest inventory item to camera/video ML
- pj-wisconsin-autonomous (encoders): real-time sensor data to an onboard NVIDIA Jetson (edge devices, cameras-on-devices context)
- Skills: PyTorch first in the ML row (JD lists TensorFlow / PyTorch / Keras / Caffe); Python first; NumPy, OpenCV, CUDA, Jetson from skills.md

## Skipped
- nb-eks-standup, nb-cronjob-outage, nb-catalog-cache, nb-third-party-proxy, nb-observability: infra depth, lower value than ML / vision for this JD
- nb-server-driven-ui, nb-live-activities, nb-ads-max, nb-app-store, nb-morning-digest, nb-dramabreak-*: mobile / product
- nb-llm-failure: LLM ops debugging; less relevant than research and my-av
- nb-jira-process, nb-cross-dept, ld-ece-fellow: process / leadership
- pj-jobbing, pj-codingplans, pj-cs537-os: less relevant than vision / edge projects

## Fit gaps (no inventory backing, not claimed)
Object detection / tracking models, multi-camera systems, TensorFlow / Keras / Caffe, one year of professional CV/ML experience. Not added.

## Page-fill check
- 1 page; bottom margin 0.36in (25.92 pt) → content limit 766.08 pt
- first build: last yMax 729.65 → 36.4 pt unused; filled with a second Haddee bullet and a split ZenAI bullet
- final: last content yMax 757.87 pt → unused 8.2 pt
- visual: no empty strip, no clipping, overlap, or cramped text

## Critique pass
- Weakest line: second Haddee bullet (schemas / PR reviews); kept as fill since the remaining inventory (infra, mobile) does less for a CV role
- Opening verbs: "Built" was on 3 bullets → ZenAI now "Engineered"; "Developed" was on 3 → my-av now "Trained"
- ZenAI: split user-testing iteration from contracts so growth is not attributed to user-testing alone
- Hybrid-search bullet: dropped the "blurry neighbor" clause (insider detail, hard to skim)
- Widows: none
