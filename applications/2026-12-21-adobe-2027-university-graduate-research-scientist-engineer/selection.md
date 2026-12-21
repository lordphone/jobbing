# Selection — Adobe, 2027 University Graduate - Research Scientist/Engineer (R173582)

## NewsBreak title
**AI Engineer Intern** — JD is Adobe Research ML efficiency ("high-performance ML models", "Proficiency with Python and ML libraries like PyTorch"). Heading is plain "NewsBreak".

Header city: Mountain View, CA (Seattle-only posting; default).

Section order: research first ("Research & Work Experience") because this is an Adobe Research role and the JD stresses collaborating with scientists.

## Items used
- **cm-psc** → research bullet 1: PSC with PhD researchers, long-term safety of stochastic systems, beat Adaptive MPC in 3-DOF sims, extreme conditions including ice.
- **cm-nl-safety** → research bullet 2: multi-turn LLMs → formal safety specs; Bayesian estimators for road friction, LuGre tire models.
- **nb-llm-pipeline** → NB 1–2: bge embeddings, LLM scoring, LLM duplicate judge, 11-day production shadow, filler 34% → 4%; prompt ablations, 127-alert holdout, rejected the 91%-catch rule that killed the two highest-reach alerts (evaluation rigor).
- **nb-llm-failure** → NB 3: 65% failure rate, runaways at 16,384 tokens vs p95 1,197, 2048-token cap sized from the distribution (resource consumption of LLM inference).
- **nb-agentic-search** → NB 4: hybrid retrieval fused by RRF, 20/20 logged queries, 0.4 ms per resolve.
- **nb-catalog-cache** → NB 5: 13.2 MB per-user → 10.9 MB shared near 512 MiB pod limit; home-load copy 9.0 ms → 0.89 ms via shallow copy (efficiency under memory limits).
- **nb-fastapi-backend + nb-swiftui-app** → NB 6: 89 REST endpoints on EKS; SportsBreak ~6,000 installs, 1,119 peak DAU (JD: products used by many people).
- **za-mock-interview + za-demos-contracts** → one ZenAI bullet.
- **pj-my-av** (pipeline + training, two lines as inventory allows) → PyTorch CNN-GRU, 33 h Comma2k19, CUDA + Vertex AI, streaming inference (JD: PyTorch, computer vision, deployment).
- **pj-cs537-os** → pthread quicksort in C, xv6 syscalls + clone wrapper (JD: high-performance computing; systems fundamentals). No speedup claimed.
- **pj-codingplans** → KV cache, long context, quantization tests on LLM providers (closest inventory fact to "ML efficiency" / quantization; it is evaluation of others' quantization, not doing it).
- Skills: ML row leads with PyTorch, CUDA, NumPy, OpenCV, Vertex AI. Both AWS certifications kept.

## Items skipped
- Haddee (hd-*): web-app leadership; weakest fit for a research role and the page is full.
- nb-eks-standup, nb-cronjob-outage, nb-observability, nb-third-party-proxy, nb-ads-max, nb-live-activities, DramaBreak items, nb-jira-process: product / infra detail.
- nb-morning-digest: LLM product, no efficiency angle.
- pj-jobbing, pj-wisconsin-autonomous, ld-ece-fellow: weaker fit.
- No model compression, pruning, distillation, quantization work, TensorRT / ONNX, diffusion, or on-device ML in inventory; nothing claimed.

## Page-fill check
- Pages: 1
- Bottom margin: 0.36 in = 25.92 pt; page height 792 pt
- Last content bottom (pdftotext -bbox yMax): 762.80 pt
- Unused height: 3.28 pt
- Visual check: rendered at 80 dpi; no empty strip, clipping or overlap; not cramped.

## Critique pass
- First compile was two pages; dropped UW Operating Systems from coursework, the "bge Embeddings" skill and tightened the alert and PSC bullets; then the page was 71 pt short, so restored the SportsBreak backend line, added the shallow-copy latency to the cache bullet and the OS coursework project.
- Widows fixed: alert bullet ("to 4%."), my-av ("frame processing."), OS project ("clone wrapper.").
- Removed an inferred "rolling window" from the my-av training line; kept to "streaming inference ... in real time".
- Weakest line: SportsBreak backend line (product scale, not ML); kept because nothing unused is stronger for the page space.
- Fit flag: JD wants model compression / ML-efficiency experience; inventory has none beyond LLM token-cap and memory work.
