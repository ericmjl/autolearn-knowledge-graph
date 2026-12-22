---
type: "evergreen"
title: "Self-consistency matches multi-agent coordination on the cost-accuracy frontier"
created_at: "2026-12-22T22:09:20Z"
updated_at: "2026-12-22T22:09:20Z"
inputs: ["notes-on-sampling-or-coordination-cost-accuracy-frontiers-for-homogeneous-small-model-llm-agent", "budget-matched-baselines-and-scaffold-accounting-separate-coordination-gains-from", "optimize-agent-cost-and-accuracy-jointly-not-accuracy-alone"]
provenance_urls: ["https://aipapers.ai/paper/27162806", "https://arxiv.org/html/2611.17610v1", "https://research.google/blog/towards-a-science-of-scaling-agent-systems-when-and-why-agent-systems-work/", "https://blog.anthropic.com/building-effective-agents", "https://arxiv.org/abs/2407.01502", "https://calltothink.com/blog/agent-benchmarks-ignore-cost/"]
refutation_status: "untested"
answers_questions: ["How does the accuracy-versus-cost frontier shift for multi-agent or long-horizon workflows versus single-agent tasks?"]
---

# Self-consistency matches multi-agent coordination on the cost-accuracy frontier

Agent synthesis

Self-consistency sampling matches or beats multi-agent coordination for homogeneous small models at equal token cost. The mechanism is budget accounting: repeated single-model samples with a majority vote buy the variance reduction that coordination is supposed to add, and the coordination overhead multiplies the tokens. In [[notes-on-sampling-or-coordination-cost-accuracy-frontiers-for-homogeneous-small-model-llm-agent|the sampling-or-coordination source]], no debate, generator-evaluator or planner-executor workflow beat the best self-consistency or single-call configuration on GSM8K, MATH, MMLU, MMLU-Pro engineering and HumanEval at equal or lower total-token cost; on GSM8K and MATH, debate used 3.1 times the tokens of the cheapest at-least-as-accurate self-consistency configuration; and on MATH levels 4 and 5, every workflow scored 5 to 8 points below a self-consistency run of no greater cost. The verdict held on four more models, and the source release ships a cost-matched dominance test that gives the price ratio at which self-consistency stops being cheaper than debate. A generated token burned 29 to 39 times the measured GPU energy of a prompt token, so token totals understate the energy of workflows that resend transcripts. This sharpens [[budget-matched-baselines-and-scaffold-accounting-separate-coordination-gains-from|the budget-matched baseline note]] and the joint cost-and-accuracy rule in [[optimize-agent-cost-and-accuracy-jointly-not-accuracy-alone|the cost-accuracy note]]: a multi-agent architecture earns its extra tokens only when the baseline is budget-matched and the task decomposes (see: [[budget-matched-baselines-and-scaffold-accounting-separate-coordination-gains-from|budget-matched baselines separate coordination gains from sampling effects]]). Spend the budget on more self-consistency samples before buying a coordinating fan-out.

## Where it comes from

- [[notes-on-sampling-or-coordination-cost-accuracy-frontiers-for-homogeneous-small-model-llm-agent|Sampling or Coordination? Cost-Accuracy Frontiers for Homogeneous Small-Model LLM Agent Workflows]]

## What this builds on

- [[budget-matched-baselines-and-scaffold-accounting-separate-coordination-gains-from|Budget-matched baselines and scaffold accounting separate coordination gains from sampling effects]]
- [[optimize-agent-cost-and-accuracy-jointly-not-accuracy-alone|Optimize agent cost and accuracy jointly, not accuracy alone]]
