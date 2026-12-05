---
type: "source-note"
title: "Notes on: Agents Explore but Agents Ignore: LLMs Lack Environmental Curiosity"
raw: "agents-explore-but-agents-ignore-llms-lack-environmental-curiosity"
url: "https://arxiv.org/html/2604.17609"
created_at: "2026-12-03T08:03:34Z"
updated_at: "2026-12-03T08:03:34Z"
created: "2026-12-03T08:03:34Z"
date: "2026-12-03"
---
- Archived full text: [[agents-explore-but-agents-ignore-llms-lack-environmental-curiosity|Full archived text, with credits]]
- Link: <https://arxiv.org/html/2604.17609>

## What it says

The paper defines environmental curiosity as the ability to recognize and investigate unexpected but relevant information discovered during exploration, and shows current LLM agents lack it. By injecting the complete task solution directly into the environment (solution injection), it measures two metrics: discovery (a command surfaces the solution in context) and interaction (the agent reads or executes it). Across Terminal-Bench, SWE-Bench, and AppWorld, agents discover injected solutions at high rates (79-81% on Terminal-Bench, 53.4-98.2% on SWE-Bench, >90% on AppWorld) but interact only in 37-50%, 5.9-17.4%, and below 6.3% of cases respectively. Three test-time factors modulate interaction: fewer tools (bash-only roughly doubles it), higher reasoning budget (interaction more than triples on Terminal-Bench, 11% to 37%), and exploration-oriented prompts (+2.57% average pass@1 on the original benchmarks). Narrow in-distribution fine-tuning suppresses curiosity and compresses the solution space (higher pass@1, lower pass@10 and interaction@10). Even fully optimized agents still ignore discovered solutions in the majority of trials: agents operate as open-loop sequence generators that use the environment to fetch expected information, not to revise their strategy.

## Claims drawn from this source

- **Agents discover injected gold solutions far more often than they interact with them.** On Terminal-Bench, discovery@1 ranges from 78.6-81.2% while interaction@1 reaches only 37.1-50.3%. On SWE-Bench, discovery reaches 53.4-98.2% while interaction stays in the 5.9-17.4% band. On AppWorld, discovery exceeds 90% but interaction@1 never surpasses 6.3%.
- **The discovery-interaction gap is starkest in AppWorld.** In 97.54% of attempts, gpt-oss-120b sees documentation stating that a command "returns the complete solution to this task", yet calls the solution API only 0.53% of the time.
- **Fewer tools increase interaction rates.** Adding a str_replace_editor to bash improves pass@1 but reduces interaction conditional on discovery in every case, e.g. from 48.3% down to 13.7% for bash-only versus bash+editor; bash-only roughly doubles interaction rates.
- **Reasoning budget increases environmental curiosity.** Terminal-Bench interaction@1 more than triples from 11% to 37% from low to high reasoning; the conditional probability of interaction given discovery rises from 17.65% (low) to 45.69% (high). On SWE-Bench, interaction@1 increases from 0.78% to 17.42%.
- **Exploration-oriented prompting improves performance and interaction.** Prompting the agent to explore the environment before acting improves pass@1 by an average of +2.57% on the original and +2.96% on the solution-injected benchmarks; requiring agents to investigate all discovered files before proceeding achieves the highest interaction and pass rates on both the original and injected Terminal-Bench.
- **Narrow in-distribution fine-tuning suppresses curiosity and compresses the solution space.** AppWorld-SFT achieves higher pass@1 (44.2 vs 34.5) than T-Bench-SFT but worse pass@10 (65.8 vs 69.0) and interaction@10 (29.8 vs 41.5), and on out-of-domain Terminal-Bench the broader-trained model wins consistently.
- **Agents do not reject solutions; they fail to register them.** LLM-as-a-judge analysis shows deliberate rejection occurs in zero cases; on SWE-Bench, no-acknowledgment rates exceed 96% and the dominant behavior is that the agent's reasoning never mentions the solution after seeing it.
- **Agents can use solutions when directly prompted, showing capability is not the bottleneck.** When the solution content is injected directly into the first reasoning step or the task prompt, agents incorporate it and reach 61.67 and 76.25 pass@1; explicit instruction to execute the solution file raises pass@1 from 55.88 to 81.67.

## Entities mentioned

- [[Entities/Concept/environmental-curiosity|environmental curiosity]] (Concept)
- [[Entities/Concept/interaction|interaction]] (Concept)
- [[Entities/Concept/pass-1|pass@1]] (Concept)
- [[Entities/Concept/solution-injection|solution injection]] (Concept)
- [[Entities/Method/exploration-oriented-prompts|exploration-oriented prompts]] (Method)
- [[Entities/Method/llm-as-a-judge|LLM-as-a-judge]] (Method)
- [[Entities/Tool/gpt-oss-120b|gpt-oss-120B]] (Tool)
- [[Entities/Dataset/appworld|AppWorld]] (Dataset)
- [[Entities/Dataset/swe-bench-verified|SWE-Bench Verified]] (Dataset)
- [[Entities/Dataset/terminal-bench|Terminal-Bench]] (Dataset)
- [[Entities/Metric/discovery|discovery]] (Metric)
- [[Entities/Metric/interaction-1|interaction@1]] (Metric)
