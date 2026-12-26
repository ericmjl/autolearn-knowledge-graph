---
type: "source-note"
title: "Notes on: TraceLab and the Anatomy of a Coding Agent Workload: What 350,000 LLM Steps Reveal About Prefix Caching, Compaction, and Token Budgets — and How to Tune Your Codex CLI Accordingly"
raw: "tracelab-and-the-anatomy-of-a-coding-agent-workload-what-350-000-llm-steps-reveal-about"
url: "https://codex.danielvaughan.com/2026/07/17/tracelab-coding-agent-workload-characterisation-codex-cli-prefix-cache-compaction-token-budget-serving/"
created_at: "2026-12-26T00:03:14Z"
updated_at: "2026-12-26T00:03:14Z"
---

# Notes on: TraceLab and the Anatomy of a Coding Agent Workload: What 350,000 LLM Steps Reveal About Prefix Caching, Compaction, and Token Budgets — and How to Tune Your Codex CLI Accordingly

- Source: [[tracelab-and-the-anatomy-of-a-coding-agent-workload-what-350-000-llm-steps-reveal-about]]
- Link: <https://codex.danielvaughan.com/2026/07/17/tracelab-coding-agent-workload-characterisation-codex-cli-prefix-cache-compaction-token-budget-serving/>

## What it says

According to the new source, coding agent workloads look nothing like chatbot traffic: they are long autonomous loops with very large prefixes, small outputs, and high but imperfect prefix cache hit rates, and each compaction event destroys the prefix cache and forces a full re-prefill (prefill amplification 5.3x). The same source translates the findings into Codex CLI tuning: set the compaction threshold high enough to avoid unnecessary compaction, count only growth after the stable prefix, cap tool output, and route by session profile.

## Claims drawn from this source

- **Coding agent workloads are long autonomous loops with large prefixes and small outputs.** TraceLab traced about 4,265 sessions from 43 developers using Claude Code and Codex across 23 model versions over nine months, roughly 350,000 LLM steps and 432,510 tool calls. Median prefix tokens exceed 116K while median output tokens sit at 184-252, and the top three tools account for over 80% of invocations.
- **Prefix cache hit rates are high overall but drop on user-initiated steps.** The overall 95.7% token-weighted hit rate masks a gap: user-initiated steps hit only 84.4%, versus 97.5% for tool-result steps. Human thinking time drives the difference, and retaining prefix cache entries across 5-minute gaps would cut costs 12.8% and append tokens 45.9%.
- **Compaction destroys the prefix cache and amplifies prefill.** Compaction occurs in 9.7% of sessions overall, 18.4% of Codex sessions and 4.5% of Claude Code sessions. Each compaction event causes the summarised content to differ from the original token sequence, forcing the next step to re-prefill from scratch; measured prefill amplification is 5.3x, driven by the 3.4-9.6% of steps with full cache misses.
- **Prefix tokens dominate spend despite the cached-input discount.** Even with a 10x price discount on cached input tokens, prefix tokens still account for about 59.5% of cost because of their volume, so controlling context growth is the highest-leverage cost reduction.
- **Tool latency is heavily tailed.** Calls exceeding one minute represent only 4% of invocations but consume 85% of total tool time. Codex also shows an 18.6% overhead gap between end-to-end request time and internal execution time.
- **Sessions are bimodal, with human thinking time dominating elapsed time.** Human thinking time accounts for 92.3% of elapsed session time. Mean session duration is 8.2 hours but the median is 5.1 minutes; mean response time is 4.3 minutes versus a 38.3-second median.
- **Tuning recommendations map findings to config knobs.** Recommended knobs include a high compaction threshold (120000), body_after_prefix scope to avoid false triggers on the stable prefix, a 12000 tool output token cap, flex service tier, and per-profile routing: investigate profiles use cheaper models with an 80000 limit, build profiles use stronger models with a 160000 limit and a tighter 8000 output cap.
