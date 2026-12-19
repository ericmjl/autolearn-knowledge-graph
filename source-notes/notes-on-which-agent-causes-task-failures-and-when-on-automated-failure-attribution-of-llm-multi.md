---
type: "source-note"
title: "Notes on: Which Agent Causes Task Failures and When? On Automated Failure Attribution of LLM Multi-Agent Systems"
raw: "which-agent-causes-task-failures-and-when-on-automated-failure-attribution-of-llm-multi"
url: "https://arxiv.org/abs/2505.00212"
created_at: "2026-12-19T13:02:00Z"
updated_at: "2026-12-19T13:02:00Z"
---

# Notes on: Which Agent Causes Task Failures and When? On Automated Failure Attribution of LLM Multi-Agent Systems

- Source: [[which-agent-causes-task-failures-and-when-on-automated-failure-attribution-of-llm-multi]]
- Link: <https://arxiv.org/abs/2505.00212>

## What it says

The paper proposes automated failure attribution for LLM multi-agent systems, the task of identifying which agent and which step in a task failure is responsible. The authors introduce the Who&When dataset, failure logs from 127 multi-agent systems annotated with the responsible agent and the decisive error step, and evaluate three automated methods on it. The best method reaches only 53.5% accuracy on identifying the failure-responsible agent and 14.2% on pinpointing the failure step, with some methods performing below random, and even state-of-the-art reasoning models such as OpenAI o1 and DeepSeek R1 fail to reach practical usability.

## Claims drawn from this source

- **Failure attribution in LLM multi-agent systems is underexplored and labor-intensive.** Identify the agent and step responsible for a task failure, which is a crucial clue for debugging but remains underexplored and labor-intensive.
- **Who&When spans failure logs from 127 multi-agent systems with fine-grained annotations.** The dataset links failures to specific agents and decisive error steps across 127 LLM multi-agent systems.
- **The best automated method reaches 53.5% agent-attribution accuracy but only 14.2% step attribution.** Three automated failure attribution methods are developed and evaluated on the dataset; the best achieves 53.5% accuracy in identifying the failure-responsible agent and 14.2% in pinpointing the failure step.
- **Some methods perform below random on agent attribution.** With 53.5% best-case agent accuracy, some of the three methods performed below random.
- **State-of-the-art reasoning models are not yet practically usable for attribution.** OpenAI o1 and DeepSeek R1 fail to achieve practical usability on the task.
