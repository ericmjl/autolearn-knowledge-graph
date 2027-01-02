---
type: "source-note"
title: "Notes on: Harness Transferability in LLM Agents: What Transfers, Across What, and How Should We Measure It?"
raw: "harness-transferability-in-llm-agents-what-transfers-across-what-and-how-should-we"
url: "https://arxiv.org/abs/2612.33451v2"
created_at: "2027-01-02T17:02:23Z"
updated_at: "2027-01-02T17:02:23Z"
---

# Notes on: Harness Transferability in LLM Agents: What Transfers, Across What, and How Should We Measure It?

- Source: [[harness-transferability-in-llm-agents-what-transfers-across-what-and-how-should-we]]
- Link: <https://arxiv.org/abs/2612.33451v2>

## What it says

The authors examined the comparisons reported in 35 studies to distinguish the benefits of reusing a harness from the benefits of further development. Seventeen studies provided 22 comparisons in a new setting: in 15, the transferred harness or component stayed unchanged. In two studies of coding agents, transferring a complete harness across model families improved task success by 3.4 to 10.1 percentage points over the initial configuration. Neither study isolated what individual tools or middleware contributed on the new models. Paired comparisons show baseline choice shifts the case for reuse: for video agents, reuse beat the initial configuration in 5 of 6 planner transfers but lost to a harness built for the receiving planner in all six; in a four-domain study, adapting a transferred harness won over independent development in one domain, and when the optimizer also inherited and updated the search history, reuse won in all four. The authors propose FT-Eval to compare these strategies under matched adaptation and inference budgets.

## Claims drawn from this source

- **22 comparisons came from 17 of 35 studies.** The authors examined the comparisons reported in 35 studies; 17 of them provided 22 comparisons in a new setting.
- **15 of 22 transfers shipped unchanged.** In 15 of the 22 comparisons, the transferred harness or component remained unchanged.
- **Complete-harness transfer beat the initial configuration by 3.4 to 10.1 points on coding agents.** In two studies of coding agents, transferring a complete harness across model families improved task success by 3.4 to 10.1 percentage points over the initial configuration.
- **Component contributions were never isolated.** Neither coding-agent study isolated the contributions of individual tools or middleware on the new models.
- **Video-agent reuse beat the initial config but lost to a native harness.** Reuse improved accuracy over the initial configuration in five of six planner transfers, but fell short of a harness developed for the receiving planner in all six.
- **Adapting a transferred harness beat independent development in one of four domains.** In a study spanning four domains, adapting a transferred harness outperformed independent development in one domain.
- **Inheriting and updating search history made reuse win in all four domains.** When the optimizer also inherited and updated the search history, reuse performed better in all four domains.
- **FT-Eval compares strategies under matched budgets.** The authors propose FT-Eval to compare reuse and development strategies under matched adaptation and inference budgets.
