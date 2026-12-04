---
type: "source-note"
title: "Notes on: LLM Agent Evals: Graders, Metrics, and Release Gates"
raw: "llm-agent-evals-graders-metrics-and-release-gates"
url: "https://igor-ya.com/posts/llm-agent-evals-production-framework/"
created_at: "2026-12-04T19:02:17Z"
updated_at: "2026-12-04T19:02:17Z"
created: "2026-12-04T19:02:17Z"
date: "2026-12-04"
---
- Archived full text: [[llm-agent-evals-graders-metrics-and-release-gates|Full archived text, with credits]]
- Link: <https://igor-ya.com/posts/llm-agent-evals-production-framework/>

## What it says

Igor Yakushev lays out the minimal production set for evals on LLM agents: a capability suite for target scenarios, a regression suite built from incidents, trajectory checks at the tool-call level, a calibrated LLM-as-judge, and online monitoring on a traffic sample. Reliability is measured with pass^k, economics with cost_per_success, and releases are gated on thresholds with binary decisions. He allocates the trial budget by criticality, using 1-3 trials for smoke runs and 5-10 for critical scenarios before release, and treats any metric sitting within its error of a threshold as a contested case that gets extra trials instead of a coin flip.

## Claims drawn from this source

- **pass^k fits customer-facing agents; pass@k fits one-shot tools.** pass@k is the probability of at least one success in k attempts, fitting tools where one good attempt solves the task, such as code generation with tests. pass^k is the probability of success in all k attempts in a row, fitting customer-facing agents where behavioral consistency matters. A 75% per-trial rate gives pass^3 of only 42% (0.75 cubed).
- **Trial budget should be allocated by criticality, with extra trials for contested metrics.** The article recommends 1-3 trials per task in the per-commit smoke suite, 5-10 trials on critical scenarios in the nightly run and before release, plus targeted extra trials wherever a metric sits at a gate threshold.
- **Gates must account for statistical uncertainty.** The error of a pass-rate estimate follows binomial statistics (standard error sqrt(p(1-p)/n)). Five trials on a task with a true rate of 0.8 give roughly 18 points of error; 40 tasks with 5 trials each give 200 observations and about 3 points of suite-average error. If a result lies within the error of the threshold, the decision is made by adding trials on the contested tasks, not by a coin flip.
- **Use paired comparison when weighing two agent versions.** Comparing two agent versions on identical tasks and fixtures gives a per-pair delta with lower variance than the difference of two independent means, so it needs noticeably fewer runs for the same conclusion.
- **Cost per success counts full cost over successful tasks only.** The cost formula collects LLM, tools, infrastructure, and human review in the numerator and divides by successful tasks in the denominator.
- **Weak gates are cheap and wrong; the suite should degrade loudly.** According to the article, a 100% pass rate should not be a goal (a rigorous suite with a 60-80% pass rate is more informative), and outcome metrics alone should not be used, because they let trajectory degradations accumulate invisibly.
- **Release gates are binary with a red gate blocking the promote.** A minimal gate set checks capability_suite, regression_suite (1.0 pass rate), reliability (pass^3 >= 0.7 on critical scenarios), trajectory (zero schema and allowlist violations), judge calibration (agreement >= 0.8, verified within 30 days), and economics (cost_per_success <= baseline * 1.15). Any red gate blocks the promote without debate.
- **Suite replenishment comes from production logs, and the suite needs an owner.** A suite that is not replenished goes stale within a quarter. Failed sessions, escalations, and anomalous trajectory lengths become new regression tasks, clustered to avoid duplicates, with fixtures anonymized.

## Entities mentioned

- [[Entities/Concept/binomial-statistics|binomial statistics]] (Concept)
- [[Entities/Concept/capability-suite|capability suite]] (Concept)
- [[Entities/Concept/difference-of-two-independent-means|difference of two independent means]] (Concept)
- [[Entities/Concept/economics|economics]] (Concept)
- [[Entities/Concept/gates|gates]] (Concept)
- [[Entities/Concept/judge-calibration|judge calibration]] (Concept)
- [[Entities/Concept/llm-agent-evals|LLM Agent Evals]] (Concept)
- [[Entities/Concept/minimal-production-set|minimal production set]] (Concept)
- [[Entities/Concept/production-logs|production logs]] (Concept)
- [[Entities/Concept/regression-suite|regression suite]] (Concept)
- [[Entities/Concept/regression-tasks|regression tasks]] (Concept)
- [[Entities/Concept/release-gate|Release gate]] (Concept)
- [[Entities/Concept/suite-replenishment|suite replenishment]] (Concept)
- [[Entities/Method/llm-as-a-judge|LLM-as-a-judge]] (Method)
- [[Entities/Method/online-monitoring|online monitoring]] (Method)
- [[Entities/Method/paired-comparison|paired comparison]] (Method)
- [[Entities/Method/trajectory-checks|trajectory checks]] (Method)
- [[Entities/Dataset/capability_suite|capability_suite]] (Dataset)
- [[Entities/Dataset/regression_suite|regression_suite]] (Dataset)
- [[Entities/Metric/agreement|agreement]] (Metric)
- [[Entities/Metric/cost-per-success|cost per success]] (Metric)
- [[Entities/Metric/cost_per_success|cost_per_success]] (Metric)
- [[Entities/Metric/pass-k|pass@k]] (Metric)
- [[Entities/Metric/pass-3|pass^3]] (Metric)
- [[Entities/Metric/reliability|Reliability]] (Metric)
- [[Entities/Person/igor-yakushev|Igor Yakushev]] (Person)
