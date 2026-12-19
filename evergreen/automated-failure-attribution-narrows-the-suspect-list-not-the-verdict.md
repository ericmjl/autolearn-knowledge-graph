---
type: "evergreen"
title: "Automated failure attribution narrows the suspect list, not the verdict"
created_at: "2026-12-19T13:10:14Z"
updated_at: "2026-12-19T13:10:14Z"
inputs: ["notes-on-which-agent-causes-task-failures-and-when-on-automated-failure-attribution-of-llm-multi", "full-execution-traces-make-multi-agent-failure-attribution-work", "focused-agents-outperform-tool-heavy-monoliths"]
provenance_urls: ["https://arxiv.org/abs/2505.00212", "https://arxiv.org/html/2604.22708v1", "https://blog.langchain.dev/langgraph-multi-agent-workflows/", "https://en.wikipedia.org/wiki/Multi-agent_system"]
refutation_status: "untested"
answers_questions: ["How do focused multi-agent graphs decide which agent to improve first when a graph-level failure occurs?"]
---

# Automated failure attribution narrows the suspect list, not the verdict

Agent synthesis

Automated failure attribution narrows the suspect list, not the verdict. The best method on the Who&When benchmark reaches 53.5% accuracy for the failure-responsible agent and only 14.2% for the decisive step, so no single automated score can certify which focused agent to improve first.

The mechanism is observability with a steep ceiling. According to [[notes-on-which-agent-causes-task-failures-and-when-on-automated-failure-attribution-of-llm-multi|the Who&When source]], the benchmark spans failure logs from 127 LLM multi-agent systems annotated with the responsible agent and the decisive error step; of the three automated methods evaluated there, some perform below random, and even OpenAI o1 and DeepSeek R1 fail to reach practical usability. In [[full-execution-traces-make-multi-agent-failure-attribution-work|the full-traces note]], complete traces lift agent-level attribution to 65.9% and step-level to 30.3%, step metadata degrades step attribution by 76%, and early-phase failures attribute at 8% in the first third of steps versus 52% late.

Read together with [[focused-agents-outperform-tool-heavy-monoliths|the focused-agents note]], decomposition gains its independent evaluation only when the diagnostic loop is honest about attribution limits. Agent-level scores of about half accuracy work as triage that routes flagged checkpoints toward full-trace and manual investigation; only the manual loop, paired with replayable traces, decides which agent to improve first. Keep attribution manual and trace-backed, never let a single 53% number pick the agent, and route the suspected agent for full-context re-evaluation (see: [[full-execution-traces-make-multi-agent-failure-attribution-work|full step-level traces before any improvement cycle]]).

## Where it comes from

- [[notes-on-which-agent-causes-task-failures-and-when-on-automated-failure-attribution-of-llm-multi|Which Agent Causes Task Failures and When? On Automated Failure Attribution of LLM Multi-Agent Systems]]

## What this builds on

- [[full-execution-traces-make-multi-agent-failure-attribution-work|Full execution traces make multi-agent failure attribution work]]
- [[focused-agents-outperform-tool-heavy-monoliths|Focused agents outperform tool-heavy monoliths]]
