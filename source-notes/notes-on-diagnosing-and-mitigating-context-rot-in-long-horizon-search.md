---
type: "source-note"
title: "Notes on: Diagnosing and Mitigating Context Rot in Long-horizon Search"
raw: "diagnosing-and-mitigating-context-rot-in-long-horizon-search"
url: "https://arxiv.org/html/2606.29718"
created_at: "2026-12-30T05:01:33Z"
updated_at: "2026-12-30T05:01:33Z"
---

# Notes on: Diagnosing and Mitigating Context Rot in Long-horizon Search

- Source: [[diagnosing-and-mitigating-context-rot-in-long-horizon-search]]
- Link: <https://arxiv.org/html/2606.29718>

## What it says

This paper studies long-horizon agentic search and shows that under extensive context, models terminate inconclusively (give up or uncertain incorrect answer) long before exhausting the window. It reframes seven context-management methods as test-time scaling strategies, gives model-dependent selection principles, and adds a behavior-aware parallel-sampling filter that gains 2.6% to 4.9%.

## Claims drawn from this source

- **Inconclusive search failures dominate later stages of long trajectories.** As trajectory length increases, confident incorrect answers dominate early while uncertain-incorrect and give-up outcomes grow rapidly, becoming the dominant outcomes in later stages.
- **Inconclusive search failures hit easy and moderately difficult queries too.** Across low-, medium-, and high-difficulty query groups, give-up and uncertain-incorrect outcomes remain common among unsuccessful trajectories, especially on BrowseComp and BrowseComp-Plus, indicating premature termination on queries the model could solve.
- **Struggle score predicts inconclusive search failures.** Classifying each trajectory step as struggle or not using an LLM judge, the proportion of unsuccessful-exploration (struggle) steps rises within the same trajectory-length bin and again within the same struggle-score bin, so accumulation of unsuccessful exploration drives the failure mode.
- **Prompting the model to continue searching is weak.** Issuing at most two continue-searching prompts after give-up or uncertain-incorrect yields only a negligible reduction in the inconclusive search failure rate without intervening on the accumulated context.
- **Context management is a test-time scaling strategy.** Context compaction, trimming, and isolation all lower the peak context length, which lowers the upper bound on unsuccessful exploration traces retained, reduce inconclusive search failures, and improve accuracy, at the cost of more tool calls and more unfinished trajectories.
- **Method selection is model-dependent.** For Qwen3.5-397B-A17B with strong agentic ability, context isolation via sub-agent calls (FoldAgent) performs best; for GLM-4.7 with weaker ability, FoldAgent is among the worst and keep-latest with summarization achieves the best accuracy-cost balance.
- **Behavior-aware filtering gains 2.6% to 4.9%.** Filtering out trajectories ending in give-up or uncertain-answer before aggregation (retaining only confident answers) yields an average performance gain of 2.6% to 4.9% across three aggregation methods, greatest on high-ISF datasets like BrowseComp and BrowseComp-Plus.
- **Low-ISF datasets favor parallel sampling over context management.** On xbench-DeepSearch, where inconclusive search failure rates are lower, the ReAct agent with optimized parallel sampling can match or outperform the best context management method under the same number of tool calls.
