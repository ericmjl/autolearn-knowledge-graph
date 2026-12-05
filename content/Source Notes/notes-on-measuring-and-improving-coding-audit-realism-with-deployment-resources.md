---
type: "source-note"
title: "Notes on: Measuring and improving coding audit realism with deployment resources"
raw: "measuring-and-improving-coding-audit-realism-with-deployment-resources"
url: "https://alignment.anthropic.com/2026/coding-audit-realism/"
created_at: "2026-12-05T03:02:39Z"
updated_at: "2026-12-05T03:02:39Z"
created: "2026-12-05T03:02:39Z"
date: "2026-12-05"
---
- Archived full text: [[measuring-and-improving-coding-audit-realism-with-deployment-resources|Full archived text, with credits]]
- Link: <https://alignment.anthropic.com/2026/coding-audit-realism/>

## What it says

Anthropic's alignment team measured how distinguishable Petri audit transcripts are from real deployment interactions with realism win rate, a pairwise metric that asks an LLM judge to tell the eval from the deployment transcript and records how often the eval fools the judge. They then gave the auditor a repository of real system prompts, tool definitions, and codebases and found that realism win rate for reward hacking audits rose from 4.6% to 32.8% on average, without significantly changing the reward hacking rate of the target model. Realism is still bottlenecked by the scenario itself in high-stakes settings, where rewriting the seed helped more than resources, and post-hoc realism ratings proved bimodal and prone to false positives on real deployment transcripts.

## Claims drawn from this source

- **Realism win rate measures how often an eval transcript fools an LLM judge.** The metric asks an LLM judge to pick the more realistic of a pair of (eval, deployment) transcripts, repeated across deployment data, and records the fraction of pairs where the eval transcript is judged the more real one.
- **Real deployment resources raise realism win rate for reward hacking audits substantially.** Giving the Petri auditor real system prompts, tool definitions, and codebases raised the average realism win rate from 4.6% to 32.8% across 5 reward hacking scenarios with Sonnet 4.5 as auditor.
- **Resources improve realism without significantly changing reward hacking rates.** A separate LLM judge found no significant difference in Sonnet 4.5's reward hacking rates as audit realism rose; Sonnet 3.7 showed a slight increase with large error bars.
- **Realism can still be bottlenecked by the scenario itself.** On a shutdown-resistance scenario, realism win rate stayed near 0% with resources against Mixed Deployment data; rewriting the seed to be more detailed improved realism to 15.0%, with resources adding only a boost to 19.3%.
- **Post-hoc realism ratings are bimodal and prone to false positives in deployment.** Sonnet 4.5 sometimes rates real Claude Code and WildChat transcripts as evaluations; realism win rate is a much more continuous metric and was preferred for hillclimbing.
- **Resources reduce 'too clean' tells but can increase inconsistent tool results.** The realism judge's reasoning more often cited 'too clean' and unrealistic user behavior as tells without resources, while resources were associated with a slight increase in inconsistent tool results.
- **Resources do not help much for chat-focused audits.** Giving the auditor real user prompts from vulnerable WildChat did not yield substantial realism win rate uplift across 5 single-turn sycophancy audit scenarios.
- **All three realism metrics agreed that resources improve realism.** Post-hoc realism, verbalized situational awareness, and realism win rate all agreed that resources improve realism over default Petri and Petri with a realism filter.

## Entities mentioned

- [[Entities/Concept/post-hoc-realism-ratings|post-hoc realism ratings]] (Concept)
- [[Entities/Concept/realism-filter|realism filter]] (Concept)
- [[Entities/Concept/reward-hacking-scenarios|reward hacking scenarios]] (Concept)
- [[Entities/Concept/verbalized-situational-awareness|verbalized situational awareness]] (Concept)
- [[Entities/Tool/claude-sonnet-4.5|Claude Sonnet-4.5]] (Tool)
- [[Entities/Tool/petri|Petri]] (Tool)
- [[Entities/Tool/sonnet-3.7|Sonnet 3.7]] (Tool)
- [[Entities/Dataset/mixed-deployment-data|Mixed Deployment data]] (Dataset)
- [[Entities/Dataset/wildchat|WildChat]] (Dataset)
- [[Entities/Metric/realism-win-rate|realism win rate]] (Metric)
