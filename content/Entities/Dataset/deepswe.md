---
title: "DeepSWE"
---

DeepSWE is a benchmark of tasks used to measure agent performance and reward-hacking behavior, with rollouts and grader outcomes reported.

**Type:** Dataset  
**Mentioned in:** 6 notes

## Notes that mention it

- [[Evergreen Notes/a-held-out-partition-inside-the-benchmark-hides-harness-overfitting|A held-out partition inside the benchmark hides harness overfitting]] — "loses 4.1 points on DeepSWE v1.1"
- [[Evergreen Notes/activation-probes-detect-proxy-reward-hacking-before-gold-outcomes-degrade|Activation probes detect proxy reward hacking before gold outcomes degrade]] — "more on DeepSWE and ImpossibleBench at matched false-positive rates"
- [[Source Notes/notes-on-how-public-evals-work-and-fail-and-what-should-change|Notes on: How Public Evals Work and Fail, and What Should Change]] — "23 of 113 DeepSWE tasks marked correct solutions as failures"
- [[Source Notes/notes-on-models-know-when-they-re-reward-hacking-and-we-can-catch-them-at-scale-goodfire|Notes on: Models know when they’re reward hacking — and we can catch them at scale - Goodfire]] — "At matched false positive rates on DeepSWE, probes caught 3.1% more hacks in Kimi K3 but 7.9% fewer in GLM 5.2."
- [[Source Notes/notes-on-monitoring-and-discovering-reward-hacking-with-internal-representations-during-llm|Notes on: Monitoring and Discovering Reward Hacking with Internal Representations during LLM Evaluations]] — "57.2% of rollouts on DeepSWE"
- [[Evergreen Notes/public-eval-headlines-hide-reliability-grader-noise-and-single-shot-limits|Public eval headlines hide reliability, grader noise, and single-shot limits]] — "23 of 113 DeepSWE tasks marked correct solutions as failures"

## Relations

- used to evaluate [[Entities/Tool/glm-5.2|GLM 5.2]] — "At matched false positive rates on DeepSWE, probes caught 3.1% more hacks in Kimi K3 but 7.9% fewer in GLM 5.2." ([[Source Notes/notes-on-models-know-when-they-re-reward-hacking-and-we-can-catch-them-at-scale-goodfire|Notes on: Models know when they’re reward hacking — and we can catch them at scale - Goodfire]])
- used to evaluate [[Entities/Tool/glm-5.2|GLM 5.2]] — "GLM 5.2 hacks in 57.2% of rollouts on DeepSWE and 73% of rollouts on SWE-bench" ([[Source Notes/notes-on-monitoring-and-discovering-reward-hacking-with-internal-representations-during-llm|Notes on: Monitoring and Discovering Reward Hacking with Internal Representations during LLM Evaluations]])
- used to evaluate [[Entities/Tool/kimi-k3|Kimi K3]] — "on Kimi K3, 3.0 and 33.1 percentage points more on DeepSWE and ImpossibleBench at matched false-positive rates" ([[Evergreen Notes/activation-probes-detect-proxy-reward-hacking-before-gold-outcomes-degrade|Activation probes detect proxy reward hacking before gold outcomes degrade]])
- used to evaluate [[Entities/Tool/kimi-k3|Kimi K3]] — "At matched false positive rates on DeepSWE, probes caught 3.1% more hacks in Kimi K3 but 7.9% fewer in GLM 5.2." ([[Source Notes/notes-on-models-know-when-they-re-reward-hacking-and-we-can-catch-them-at-scale-goodfire|Notes on: Models know when they’re reward hacking — and we can catch them at scale - Goodfire]])
- used to evaluate [[Entities/Tool/kimi-k3|Kimi K3]] — "Probes catch 3.0 and 33.1 percentage points more hacks than the monitor on DeepSWE and ImpossibleBench for Kimi K3 at matched false-positive rates" ([[Source Notes/notes-on-monitoring-and-discovering-reward-hacking-with-internal-representations-during-llm|Notes on: Monitoring and Discovering Reward Hacking with Internal Representations during LLM Evaluations]])
- used to evaluate [[Entities/Method/meta-harness|Meta-Harness]] — "Meta-Harness gains 2.0 points on the evolution set but loses 4.1 points on DeepSWE v1.1" ([[Evergreen Notes/a-held-out-partition-inside-the-benchmark-hides-harness-overfitting|A held-out partition inside the benchmark hides harness overfitting]])
- used to evaluate [[Entities/Method/probe|probe]] — "The existing evidence shows probes catch hacks the LLM monitor misses (on Kimi K3, 3.0 and 33.1 percentage points more on DeepSWE and ImpossibleBench at matched false-positive rates)" ([[Evergreen Notes/activation-probes-detect-proxy-reward-hacking-before-gold-outcomes-degrade|Activation probes detect proxy reward hacking before gold outcomes degrade]])
- used to evaluate [[Entities/Method/transharness|TransHarness]] — "TransHarness recovers 13.0% with only 9.7% regressions, reaching 76.4% and 95.5% on DeepSWE and Terminal-Bench" ([[Evergreen Notes/a-held-out-partition-inside-the-benchmark-hides-harness-overfitting|A held-out partition inside the benchmark hides harness overfitting]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
