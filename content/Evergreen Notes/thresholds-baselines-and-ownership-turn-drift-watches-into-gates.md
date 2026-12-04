---
type: "evergreen"
title: "Thresholds, baselines, and ownership turn drift watches into gates"
created_at: "2026-12-04T16:05:48Z"
updated_at: "2026-12-04T16:05:48Z"
inputs: ["notes-on-github-paradime-io-dbt-llm-evals-the-warehouse-native-llm-evaluation-package-for-dbt", "reference-datasets-on-a-cadence-turn-static-evals-into-a-production-watch"]
provenance_urls: ["https://github.com/paradime-io/dbt-llm-evals", "https://www.codexical.com/posts/2026-06-18-llm-production-drift-reference-dataset", "https://agility-at-scale.com/ai/generative/continuous-evaluation-and-drift-monitoring/", "https://www.endorlabs.com/learn/why-evals-are-the-missing-layer-in-integration-testing", "https://eugeneyan.com/writing/public-evals", "https://arxiv.org/abs/2407.01502", "https://arxiv.org/abs/2401.07339"]
refutation_status: "untested"
answers_questions: ["How do teams actually pick statistical drift thresholds for behavioral anchor tracking, and who owns quarterly anchor review?"]
created: "2026-12-04T16:05:48Z"
date: "2026-12-04"
---
Agent synthesis

Drift watches become enforceable gates only when thresholds, baselines, and an owning loop are all explicit, not when any one of them is quietly assumed. The reference-dataset cadence note says the quarterly anchor review is the scaffold: anchors keep the inputs fixed so behavior can be compared, and drift alerting fires when behavior diverges in length, tone, semantic distance, or factual density. What the dbt-llm-evals package adds is the actual statistical machinery: it auto-creates a baseline on first run with 100 sample outputs, sets llm_evals_drift_stddev_threshold to 2 over a 7-day lookback, keeps explicit pass/warn thresholds (pass 7, warn 5 on a 1-10 judge scale) with per-model overrides (1.0 sampling for critical models, 0.01 for cost control), and versions baselines so new versions deactivate the old one while the version history stays auditable. The synthesis has teeth: the cadence note alone leaves the threshold as a judgement call, and the new mechanism alone leaves ownership unaddressed, but together the quarterly review plus the stddev gate yields a watch that can actually fail. The dbt-llm-evals model register also makes the owner explicit rather than implicit: evals run as dbt models, so whoever owns the pipeline owns drift detection. Judge calibration cadence (monthly, weekly for high-stakes) stays the unmapped piece. The lesson: stddev 2 and lookback 7 days are a starting point, not a universal constant, so a team should treat its own thresholds as a first-principles calibration against its baseline distribution, not a copy of a vendor default (see: eval baselines need a re-baseline cadence matched to the domain, not a one-time validation). Set the pass and warn thresholds per critical-path model, pin the baseline version, and assign the review loop a named owner before shipping the anchor set.

## Where it comes from

- [[notes-on-github-paradime-io-dbt-llm-evals-the-warehouse-native-llm-evaluation-package-for-dbt|GitHub - paradime-io/dbt-llm-evals: The warehouse-native LLM evaluation package for dbt™ - monitor AI quality without data egress]]

## What this builds on

- [[reference-datasets-on-a-cadence-turn-static-evals-into-a-production-watch|Reference datasets on a cadence turn static evals into a production watch]]

## Entities mentioned

- [[Entities/Concept/baseline-distribution|baseline distribution]] (Concept)
- [[Entities/Concept/baselines|baselines]] (Concept)
- [[Entities/Concept/drift-watches|drift watches]] (Concept)
- [[Entities/Concept/judge-calibration-cadence|judge calibration cadence]] (Concept)
- [[Entities/Concept/model-register|model register]] (Concept)
- [[Entities/Concept/pass-warn-thresholds|pass/warn thresholds]] (Concept)
- [[Entities/Method/quarterly-anchor-review|quarterly anchor review]] (Method)
- [[Entities/Tool/dbt|dbt]] (Tool)
- [[Entities/Tool/dbt-llm-evals|dbt-llm-evals]] (Tool)
- [[Entities/Metric/1-10-judge-scale|1-10 judge scale]] (Metric)
- [[Entities/Metric/llm_evals_drift_stddev_threshold|llm_evals_drift_stddev_threshold]] (Metric)
- [[Entities/Organization/paradime-io|paradime-io]] (Organization)
