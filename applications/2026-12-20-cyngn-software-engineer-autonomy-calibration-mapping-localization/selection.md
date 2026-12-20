# Selection — Cyngn, Software Engineer, Autonomy - Calibration, Mapping & Localization

## NewsBreak title

**Software Engineering Intern** — default; the JD is a "Software Engineer" robotics role, and none of the NewsBreak title variants (backend, iOS, AI) fit better. Plain "NewsBreak" heading. Header city Mountain View, CA (the role is at Cyngn's Mountain View HQ).

## Layout

Research moved above Work Experience as its own section (same `\role` macro, location blank per inventory): the JD asks for robotics fundamentals, probability, and state estimation, which only the CMU research shows. NewsBreak kept to five bullets.

## Items used

- cm-psc: online adaptive PSC with PhD researchers, long-term safety for stochastic systems under environmental uncertainty, outperformed Adaptive MPC in 3-DOF vehicle simulations, LuGre tire models, ice.
- cm-nl-safety: Bayesian estimators for real-time road-friction adaptation; multi-turn LLMs mapping instructions to formal safety specs and estimator priors. Maps to "state estimation" and "probability theory".
- nb-fastapi-backend: Python backend, 89 endpoints, ~1,450 offline tests, ruff / pyright / pytest gate. Maps to "unit testing, code review, and version control".
- nb-llm-pipeline: per-topic rolling 7-day percentile, calibrated in production shadow on 4,100+ decision rows, filler 34% → 4%. Maps to "tune and test ... algorithms" and "metrics for performance validation".
- nb-agentic-search (entities): eval harness against the real committed catalog, not a fixture; 20/20 P@1; 0.4 ms per resolve. Maps to "tooling and metrics for performance validation".
- nb-llm-failure: Langfuse traces; binomial model predicted 49–66% vs observed 65% (probability applied to debugging). "Diagnosed" and "checked", not "fixed".
- nb-cronjob-outage: debugging production systems.
- hd-lead-mvp + hd-mentor-process; za-mock-interview + za-demos-contracts.
- pj-my-av (CUDA, driving video, steering), pj-wisconsin-autonomous (encoders, V-to-F converters, Jetson: hands-on hardware on a vehicle), pj-cs537-os (C, pthreads; closest inventory evidence to the C++ requirement, but C only).
- Coursework: Machine Learning, Distributed Systems, Foundations of Software Engineering; Computer Architecture, Algorithms, Operating Systems.

## Skipped / gaps

- **Not in inventory, not claimed:** C++ (required), ROS2, Lidar mapping / SLAM (LOAM, GICP, FastLIO), EKF, GTSAM / g2o / Ceres, Lie groups, sensor calibration, camera SLAM. This is a weak fit; flagged.
- iOS, ads, Stripe, digest, catalog cache, EKS standup: off-JD.
- pj-jobbing, codingplans, ECE fellow: lower fit than the robotics projects.
- Haddee schemas/API line and the second ZenAI line: lower fit than the robotics projects.
- cu-traffic-data: left off by the default rule.

## Verification

- tectonic → 1 page, Letter 792 pt. Bottom margin 25.92 pt (0.36 in). Last content yMax 755.84 pt → 10.24 pt unused (passes).
- Rendered and viewed: no clipping, overlap, or empty strip.

## Critique pass

- Widows fixed: "streaming inference." (my-av) and "GCP" (Tools row; dropped "Unit Testing" as redundant with pytest).
- Adding the OS project overflowed by 1 pt; shortened my-av to two lines, which left 12.23 pt. Loosened the coursework and Skills row gaps from 1 pt to 1.5 pt (modest spacing change, after content options) to get 10.24 pt.
- "Real production catalog" corrected to "the real catalog, not a fixture" (inventory: committed catalog). "Stochastic vehicle systems" corrected to "stochastic systems".
- "Built" opened three bullets: ZenAI line changed to "Engineered".
- Weakest line: the Kubernetes outage bullet (infra, not robotics). Kept: it shows production debugging and nothing robotics-specific in inventory was left unused.
