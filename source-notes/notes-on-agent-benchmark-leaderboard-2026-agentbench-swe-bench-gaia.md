---
type: "source-note"
title: "Notes on: Agent Benchmark Leaderboard 2026: AgentBench, SWE-bench, GAIA"
raw: "agent-benchmark-leaderboard-2026-agentbench-swe-bench-gaia"
url: "https://benchmarkingagents.com/for-production-monitoring/"
created_at: "2026-12-18T05:03:41Z"
updated_at: "2026-12-18T05:03:41Z"
---

# Notes on: Agent Benchmark Leaderboard 2026: AgentBench, SWE-bench, GAIA

- Source: [[agent-benchmark-leaderboard-2026-agentbench-swe-bench-gaia]]
- Link: <https://benchmarkingagents.com/for-production-monitoring/>

## What it says

This guide covers offline evaluation as the gating step and online monitoring as the ongoing practice that catches what offline eval missed. It walks through what to monitor (LLM-as-judge quality on sampled traces, latency percentiles, cost per call, input and output drift, user signals), how to sample (1-5% random, weighted toward high-value and high-signal events), cost-per-correct-answer as the underused metric, and two concrete drift detectors: embedding centroid cosine distance for input drift and fixed weekly canary prompts for output drift.

## Claims drawn from this source

- **Offline eval gates releases, online monitoring catches runtime regressions.** Offline eval runs against a fixed, versioned dataset before shipping; online monitoring runs continuously against a sample of live production traffic to catch distribution drift, model provider updates, and unexpected failures that offline eval missed.
- **A 5% relative drop in mean faithfulness over 7 days is a regression signal.** Sample 1-5% of production calls and run a faithfulness plus relevancy judge on the sampled responses, tracking the distribution over time; a drop in mean faithfulness of 5%+ relative to the previous 7 days is a regression signal worth investigating.
- **Input drift alerts fire when consecutive centroid cosine distance exceeds 0.05-0.10.** Track query embedding centroids for each rolling 7-day window and alert when cosine distance between consecutive centroids exceeds a threshold of 0.05-0.10 for most applications.
- **Output drift is caught with fixed canary prompts run weekly.** Maintain 20-50 fixed canary prompts from the golden dataset, run them weekly, and track response length distribution, refusal rate, and LLM-as-judge score, alerting on statistically significant changes.
- **A weighted 2% sample beats a random 5% sample.** Weight sampling toward high-signal events: 10-20% for premium users, 100% for error signals, top-10% high-cost calls, and 5-10% for new features in the first 7 days, then drop to steady state; a well-weighted 2% sample provides better signal quality than a random 5% sample.
- **Cost-per-correct-answer rewards cheap accuracy.** The formula is accuracy divided by cost per call, computed from the model's own labelled eval-set accuracy and per-token API prices times average input and output token counts; a smaller, cheaper model that is slightly less accurate frequently wins for high-volume routine tasks.
- **Latency tracks p50, p95, p99 separately for TTFT and total response time.** p50 matters for user experience, tail latency matters for reliability, and an average 800ms model that hits 10s p99 is worse than it appears on the median.
