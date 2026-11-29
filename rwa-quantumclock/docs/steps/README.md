# Step log

One page per major step, written when the step was done. Each page says what was done, why, with which
inputs and outputs (with SHA-256 fingerprints), what was checked, and what went differently from the plan.

The overall flow is in [../EXPERIMENT.md](../EXPERIMENT.md).

| # | Step | Date | Tag | Status |
|---|---|---|---|---|
| 1 | [Fix the sample](01_sample.md) | 2026-11-26 | `quantumclock-q1-plan` | done |
| 2 | [Collect on-chain data](02_collection.md) | 2026-11-26 | `quantumclock-v0.3-data` | done |
| 3 | [Interpret the data](03_facts.md) | 2026-11-27 | `quantumclock-v0.3.1` | done |
| 4 | [Development runs on real data](04_dev_real.md) | 2026-11-27 | `quantumclock-v0.3.2` | done |
| 5 | [Top-up collection: Backed role holders (Q1b)](05_q1b.md) | 2026-11-27 | `quantumclock-v0.3.4` | done |
| 6 | [RQ1: labels and discovery score](06_rq1.md) | 2026-11-27 | `quantumclock-v0.3.7` | done |
| 7 | [Freeze, then the held-out run](07_held_out.md) | 2026-11-27 | `quantumclock-v1.0-frozen`, `quantumclock-v1.0-results` | done |
| 8 | [AI runs (H10, H13)](08_ai_runs.md) | 2026-11-27 | `quantumclock-v1.0-ai` | done |
| 9 | [Manuscript for Expert Systems with Applications](09_manuscript.md) | 2026-11-28 | `quantumclock-v1.0-eswa` (on submission) | in progress |
| 10 | [Checks after the held-out run (not pre-registered)](10_post_hoc_checks.md) | 2026-11-28 | – | done |
| 11 | [Stronger baselines and calendar robustness (post-registration)](11_baselines_calendars.md) | 2026-11-28 | – | done |
| 12 | [Labels, the language-model test and the explanation checks (post-registration)](12_labels_llm_explanations.md) | 2026-11-29 | – | done |
| 13 | [Dependency on rwa-threatlab, and source attribution in explanations](13_dependency_attribution.md) | 2026-11-29 | – | done |

Earlier development (prototype on the 25-token census, development seeds only): tags `quantumclock-v0.1.1` and
`quantumclock-v0.2.1`.
