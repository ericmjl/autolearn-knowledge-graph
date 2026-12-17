---
type: "source-note"
title: "Notes on: Randomness in Agent Evals… - Research Insights Made Simple"
raw: "randomness-in-agent-evals-research-insights-made-simple"
url: "https://polomodov.tech/en/research-insights/randomness-in-agentic-evals/"
created_at: "2026-12-17T03:03:11Z"
updated_at: "2026-12-17T03:03:11Z"
---

# Notes on: Randomness in Agent Evals… - Research Insights Made Simple

- Source: [[randomness-in-agent-evals-research-insights-made-simple]]
- Link: <https://polomodov.tech/en/research-insights/randomness-in-agentic-evals/>

## What it says

An episode summary on randomness in agent evaluations: an isolated score movement (e.g. 31% to 33% after an instruction change) does not establish improvement, because scores vary across runs and the same task can succeed or fail in different sampled attempts. The author reports a DeepSWE-preview with R2E-Gym experiment on SWE-bench Verified (three models, two harnesses, two temperatures, full histories retained) where scores ranged 31.6% to 37.0% across ten runs, a 5.4 percentage point spread. Zero temperature does not guarantee determinism because precision, parallelism, and request batching affect computation, and an early token difference can redirect a solution (Qwen3-32B in a Django task diverged at token 94, with one attempt succeeding and one failing). pass@k measures at least one success across attempts while pass^k requires success in every attempt, and dependable execution calls for the pass^k perspective. The practical recommendation is to report average pass@1, standard deviation, and scenario-appropriate pass@k and pass^k, and to treat an insufficient repeat budget as unresolved rather than absent.

## Claims drawn from this source

- **Isolated score movement does not establish improvement.** A hypothetical increase from 31% to 33% after an instruction change does not yet establish improvement.
- **Ten runs of the same benchmark vary widely.** On DeepSWE-preview with R2E-Gym, scores ranged between 31.6% and 37.0% across ten runs, a 5.4 percentage point range, across SWE-bench Verified with three models, two harnesses, and two temperatures, both harnesses retaining complete histories.
- **Zero temperature does not guarantee determinism.** Precision, parallelism, and request batching affect computation, so the same task still diverges across runs.
- **pass@k and pass^k measure different things.** pass@k measures at least one success across attempts; pass^k requires success in every attempt. Automatic verification and inexpensive retries favor pass@k; dependable execution calls for pass^k.
- **A single early token difference can redirect a solution.** In a Django task, Qwen3-32B at zero temperature diverged at token 94, after which one attempt succeeded and the other failed.
- **Task-run matrix separates average performance from per-task consistency.** A matrix of tasks and runs separates average run performance from consistency on an individual task.
- **Report pass@1 average, standard deviation, and scenario-appropriate pass@k and pass^k.** The practical recommendation is to report average pass@1, standard deviation, and scenario-appropriate pass@k and pass^k; an insufficient repeat budget can leave an effect unresolved, which does not establish its absence.
- **Numerical findings are limited.** The numerical findings are limited to one Python benchmark, open-weight models, and harnesses without history compaction; tool limits also differ.
