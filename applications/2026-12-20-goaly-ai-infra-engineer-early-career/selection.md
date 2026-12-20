# Selection — Goaly, AI Infra Engineer -- Early Career (Ashby 22f06817)

## NewsBreak title

**Engineering Intern** — official title, used for infra roles. The JD is systems / performance infrastructure ("identify these bottlenecks and build systems that improve the throughput, efficiency, and robustness"), not product AI work. Plain "NewsBreak" heading. Header city Mountain View, CA (Palo Alto posting).

## Items used

- nb-llm-failure (honest variant): Langfuse traces, unbounded reasoning loop at 16,384 tokens, 2,048 cap sized against p95 1,197, binomial 49–66% vs observed 65%. Maps to "forming hypotheses ... reading profiles and traces, identifying root causes". Says "diagnosed" and "sized", not "fixed": no post-deploy confirmation.
- nb-catalog-cache: per-user key (13.2 MB each) → one shared 10.9 MB copy as the 512 MiB pod neared its limit; first-page payload 2.8 MB → 0.27 MB. Maps to memory and caching work.
- nb-llm-pipeline: Kubernetes CronJob, embed / LLM score / LLM dedupe, ~2 min ingest-to-decision, 11-day production shadow, filler 34% → 4%.
- nb-eks-standup: EKS on day 3, Docker / Helm / Jenkins, HPA, amd64 image because the pymongo bson C extension SIGILLs on arm64 (containerized environment, CPU architecture).
- nb-cronjob-outage + nb-observability: non-terminal ImagePullBackOff + Forbid concurrency, paired deadlines; Prometheus / Grafana. Maps to fault tolerance and failure detection.
- nb-ads-max: dead-stripped adapters from `NSClassFromString`, `-ObjC` proof by +7.5 MB binary delta and 0 → 2 adapter symbols. Shows measurement-validated root cause below the app layer.
- hd-lead-mvp + hd-mentor-process, hd-langchain-apis; za-mock-interview + za-demos-contracts (one line).
- pj-my-av (pipeline + training variants fused): PyTorch, CUDA, data pipeline, streaming inference. pj-cs537-os: pthreads, mutexes, condition variables, xv6 syscalls (OS / concurrency fundamentals; no speedup claimed, clone kernel code not claimed). pj-jobbing: sub-agents, 20 companies each, validators. cm-nl-safety: multi-turn LLMs.
- Coursework: Distributed Systems, Large Language Model Systems, Machine Learning; Operating Systems, Computer Architecture, Algorithms.

## Skipped / gaps

- Not in inventory, not claimed: C++, Rust, Triton, NCCL / RDMA / InfiniBand, torch.distributed / FSDP / Megatron / DeepSpeed / Ray / vLLM / SGLang / TensorRT-LLM, GPU kernel work, distributed training. Weak fit on the GPU and distributed-training core; the resume leans on debugging and measurement.
- nb-agentic-search, nb-morning-digest, nb-swiftui-app, nb-live-activities, Stripe, coaching marketplace: product work, lower fit.
- China Unicom: off by default.

## Verification

- tectonic → 1 page, Letter 792 pt. Bottom margin 25.92 pt. Last content yMax 763.79 pt → 2.29 pt unused (passes).
- Rendered and viewed: no clipping, overlap, empty strip, or cramped text.

## Critique pass

- First compile ran to 2 pages with widows in ZenAI ("contracts."), the OS project ("wrapper."), and two Skills rows: tightened ZenAI to one two-line bullet, put the OS details in parentheses, shortened Skills labels and items. That left 43 pt, filled with pj-jobbing and the 49–66% vs 65% failure model (measurement, which this JD asks for).
- Weakest line: the iOS ads linker bullet (mobile, not AI infra). Kept: it is the clearest measured root cause below the application layer in the inventory, and no unused infra fact is stronger.
- Numbers: the Langfuse bullet carries more than two figures; kept because the JD asks for quantitative performance reasoning and each number is the measurement itself.
- Opening verbs: Fixed ×2, others once. No widows. No skill outside inventory/skills.md.
