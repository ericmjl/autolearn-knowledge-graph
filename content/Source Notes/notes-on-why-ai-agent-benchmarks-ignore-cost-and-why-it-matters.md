---
type: "source-note"
title: "Notes on: Why AI Agent Benchmarks Ignore Cost (And Why It Matters)"
raw: "why-ai-agent-benchmarks-ignore-cost-and-why-it-matters"
url: "https://calltothink.com/blog/agent-benchmarks-ignore-cost/"
created_at: "2026-12-02T23:02:55Z"
updated_at: "2026-12-02T23:02:55Z"
created: "2026-12-02T23:02:55Z"
date: "2026-12-02"
---
- Archived full text: [[why-ai-agent-benchmarks-ignore-cost-and-why-it-matters|Full archived text, with credits]]
- Link: <https://calltothink.com/blog/agent-benchmarks-ignore-cost/>

## What it says

An essay arguing that agent leaderboards report accuracy only and leave cost off the page, so they mislead anyone who intends to deploy. It reports the Kapoor et al. HumanEval table (LATS tree-search 88.0% at $134.50/run, direct GPT-4 89.6% at $1.93, retry 92.0% at $2.51) and splits the audience: for a lab studying models, accuracy at fixed compute is the sound question; for a downstream builder using an API, dollar cost relative to accuracy is the construct that matters. It argues complexity buys search paid in tokens, that simple baselines capture most available accuracy, and that agents should be chosen from the accuracy-versus-cost frontier by buying the accuracy a task needs, not the most there is.

## Claims drawn from this source

- **The most elaborate tree-search agent was beaten on accuracy by the cheapest baselines.** On the HumanEval coding benchmark, LATS (tree-search) scored 88.0% at a total cost of $134.50 per run, while calling GPT-4 directly with no agent scaffolding scored 89.6% at $1.93 and a simple retry loop scored 92.0% at $2.51.
- **Cost can differ by almost two orders of magnitude at substantially similar accuracy.** Kapoor and Narayanan found that for substantially similar accuracy the cost can differ by almost two orders of magnitude, and that cost was a top-line metric in none of the agent papers they reviewed.
- **The purpose of the benchmark changes the question it should answer.** For model evaluation, controlling for compute is reasonable, so accuracy at fixed compute is the sound question; for downstream evaluation, cost is the actual construct of interest, since a builder does not care about parameters and simply cares about dollar cost relative to accuracy.
- **Escalation from a cheap model buys two orders of magnitude off the price for a few points of accuracy.** An escalation row started every task on a cheap model and moved up only when a test fails: 85.0% at twenty-seven cents. Kapoor and Narayanan report no significant accuracy difference between the warming strategy and the best-performing agent architecture.
- **Complexity buys search, and search is paid for in tokens.** A tree-search agent calls the model many times, keeps several lines of attack alive, and discards most of them; every discarded path is still billed, so when the base model is already good, most of that search confirms an answer the model would have reached on the first try.
- **Inference-time gains widened the accuracy-cost gap.** Reasoning models improve by spending more compute per question; ARC-AGI reported a high-compute run at thousands of dollars per task against roughly $5 for a human, and a 2025 enterprise benchmarking effort ran over 5.5 billion tokens across 35 model configurations.
- **Read a leaderboard as a frontier, not a ranking.** Plot accuracy against cost per task, treat any score reported without a cost as unpriced, buy the accuracy the application needs rather than the most there is, and build the cheap baseline (retry, warm, escalate) first so the elaborate agent must beat it on accuracy per dollar.

## Entities mentioned

- [[Entities/Concept/accuracy-versus-cost-frontier|accuracy-versus-cost frontier]] (Concept)
- [[Entities/Concept/reasoning-models|Reasoning models]] (Concept)
- [[Entities/Concept/retry-loops|retry loops]] (Concept)
- [[Entities/Method/escalation|escalation]] (Method)
- [[Entities/Method/lats|LATS]] (Method)
- [[Entities/Method/warming-strategy|warming strategy]] (Method)
- [[Entities/Tool/gpt-4|GPT-4]] (Tool)
- [[Entities/Dataset/arc-agi|ARC-AGI]] (Dataset)
- [[Entities/Dataset/humaneval|HumanEval]] (Dataset)
- [[Entities/Metric/accuracy|accuracy]] (Metric)
- [[Entities/Metric/cost|cost]] (Metric)
- [[Entities/Person/kapoor-and-narayanan|Kapoor and Narayanan]] (Person)
