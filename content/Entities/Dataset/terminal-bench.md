---
title: "Terminal-Bench"
---

Terminal-Bench is a benchmark of tasks used to measure agent performance, with pass rates and task outcomes reported across runs.

**Type:** Dataset  
**Mentioned in:** 9 notes

## Notes that mention it

- [[Evergreen Notes/a-held-out-partition-inside-the-benchmark-hides-harness-overfitting|A held-out partition inside the benchmark hides harness overfitting]] — "reaching 76.4% and 95.5% on DeepSWE and Terminal-Bench"
- [[Evergreen Notes/agents-discover-solutions-but-rarely-act-on-them|Agents discover solutions but rarely act on them]] — "Across Terminal-Bench, SWE-Bench, and AppWorld, agents discover the injected gold solution in 78 to 98 percent of runs"
- [[Evergreen Notes/extreme-fidelity-loss-not-average-accuracy-exposes-degraded-hosted-routing|Extreme fidelity loss, not average accuracy, exposes degraded hosted routing]] — "pronounced EFL coincides with a decline in Terminal-Bench pass rate as task exposure increases"
- [[Source Notes/notes-on-agents-explore-but-agents-ignore-llms-lack-environmental-curiosity|Notes on: Agents Explore but Agents Ignore: LLMs Lack Environmental Curiosity]] — "Across Terminal-Bench, SWE-Bench, and AppWorld, agents discover injected solutions at high rates"
- [[Source Notes/notes-on-capable-language-models-can-outgrow-the-benefits-of-collaboration-mit-media-lab|Notes on: Capable language models can outgrow the benefits of collaboration – MIT Media Lab]] — "in 94% of validation configurations on SWE-bench Verified and Terminal-Bench"
- [[Source Notes/notes-on-more-agents-more-samples-or-more-thinking-untangling-coordination-ensembling-and-test|Notes on: More Agents, More Samples, or More Thinking? Untangling Coordination, Ensembling, and Test-Time Compute in Multi-Agent LLMs]] — "under matched iterations the mean difference is -0.042 (-0.017 on SWE-bench Verified, -0.067 on Terminal-Bench)"
- [[Source Notes/notes-on-paper-page-ventor-qtest-threat-model-driven-verification-of-vendor-hosted-llm-apis|Notes on: Paper page - Ventor-QTest: Threat-Model-Driven Verification of Vendor-Hosted LLM APIs]] — "Terminal-Bench pass rate"
- [[Source Notes/notes-on-your-eval-suite-has-a-variance-problem-before-it-has-a-score-problem|Notes on: Your eval suite has a variance problem before it has a score problem]] — "a Terminal-Bench audit found undeserved failures from unspecified script filepaths"
- [[Evergreen Notes/task-properties-not-agent-count-decide-when-multi-agent-complexity-pays|Task properties, not agent count, decide when multi-agent complexity pays]] — "the threshold matches the sign of the multi-agent effect in 94% of validation configurations on SWE-bench Verified and Terminal-Bench"

## Relations

- measured by [[Entities/Metric/discovery|discovery]] — "On Terminal-Bench, discovery@1 ranges from 78.6-81.2% while interaction@1 reaches only 37.1-50.3%." ([[Source Notes/notes-on-agents-explore-but-agents-ignore-llms-lack-environmental-curiosity|Notes on: Agents Explore but Agents Ignore: LLMs Lack Environmental Curiosity]])
- measured by [[Entities/Metric/interaction-1|interaction@1]] — "Terminal-Bench interaction@1 more than triples from 11% to 37% from low to high reasoning" ([[Source Notes/notes-on-agents-explore-but-agents-ignore-llms-lack-environmental-curiosity|Notes on: Agents Explore but Agents Ignore: LLMs Lack Environmental Curiosity]])
- measured by [[Entities/Metric/pass-rate|pass rate]] — "decline in Terminal-Bench pass rate as task exposure increases" ([[Evergreen Notes/extreme-fidelity-loss-not-average-accuracy-exposes-degraded-hosted-routing|Extreme fidelity loss, not average accuracy, exposes degraded hosted routing]])
- used to evaluate [[Entities/Concept/capability-saturation-threshold|capability-saturation threshold]] — "an empirical capability-saturation threshold (roughly 45% baseline) predicts the sign of multi-agent gains in 94% of validation configurations on SWE-bench Verified and Terminal-Bench." ([[Source Notes/notes-on-capable-language-models-can-outgrow-the-benefits-of-collaboration-mit-media-lab|Notes on: Capable language models can outgrow the benefits of collaboration – MIT Media Lab]])
- used to evaluate [[Entities/Concept/multi-agent-coordination|multi-agent coordination]] — "the threshold correctly predicts the effect of multi-agent coordination on performance in 94% of validation configurations on SWE-bench Verified and Terminal-Bench." ([[Source Notes/notes-on-capable-language-models-can-outgrow-the-benefits-of-collaboration-mit-media-lab|Notes on: Capable language models can outgrow the benefits of collaboration – MIT Media Lab]])
- used to evaluate [[Entities/Concept/solution-injection|solution injection]] — "The new source sharpens the same mechanism with solution injection. Across Terminal-Bench, SWE-Bench, and AppWorld, agents discover the injected gold solution in 78 to 98 percent of runs" ([[Evergreen Notes/agents-discover-solutions-but-rarely-act-on-them|Agents discover solutions but rarely act on them]])
- used to evaluate [[Entities/Method/transharness|TransHarness]] — "TransHarness recovers 13.0% with only 9.7% regressions, reaching 76.4% and 95.5% on DeepSWE and Terminal-Bench" ([[Evergreen Notes/a-held-out-partition-inside-the-benchmark-hides-harness-overfitting|A held-out partition inside the benchmark hides harness overfitting]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
