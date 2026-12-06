---
title: "GPT-4.1"
---

GPT-4.1 is a model used in agentic evaluations and studies, including test-time scaling on GAIA, self-report of misbehavior, and reasoning-trace compaction attacks.

**Type:** Tool  
**Mentioned in:** 12 notes

## Notes that mention it

- [[Evergreen Notes/behavioral-self-awareness-transfers-across-personas-but-not-across-trigger-directions|Behavioral self-awareness transfers across personas but not across trigger directions]] — "cutting undetected successful attacks from 56% to 6% for GPT-4.1."
- [[Source Notes/notes-on-context-rot-how-increasing-input-tokens-impacts-llm-performance|Notes on: Context Rot: How Increasing Input Tokens Impacts LLM Performance]] — "GPT-4.1 refuses about 2.55% of tasks"
- [[Source Notes/notes-on-openai-s-august-fix-for-theft-of-reasoning-traces-was-quickly-bypassed|Notes on: OpenAI’s August fix for theft of reasoning traces was quickly bypassed]] — "replayed inside a compaction item to gpt-4.1 and gpt-4o"
- [[Source Notes/notes-on-scaling-test-time-compute-for-llm-agents|Notes on: Scaling Test-time Compute for LLM Agents]] — "Running GPT-4.1 on SmoLAgents over the 165-sample GAIA validation set"
- [[Source Notes/notes-on-stealing-openai-reasoning-traces-via-compaction-smuggling-xint-blog-insights-from|Notes on: Stealing OpenAI Reasoning Traces via Compaction Smuggling - Xint Blog \| Insights from Offensive Security Researchers]] — "echo the encrypted compaction to gpt-4.1 and gpt-4o and decode the JSON."
- [[Source Notes/notes-on-training-agents-to-self-report-misbehavior-78bfbc|Notes on: Training Agents to Self-Report Misbehavior]] — "395, 375, and 340 trajectory pairs for GPT-4.1, GPT-4.1 mini, and Gemini 2.0 Flash"
- [[Source Notes/notes-on-training-agents-to-self-report-misbehavior|Notes on: Training agents to self-report misbehavior]] — "It reduces undetected successful attacks from 56% to 6% for GPT-4.1"
- [[Source Notes/notes-on-your-agent-aced-the-task-will-it-do-it-again|Notes on: Your Agent Aced the Task. Will It Do It Again?]] — "a ReAct agent on AppWorld GPT-4.1 averages 77.4% (Mean@5)"
- [[Evergreen Notes/rollout-model-diversity-beats-deeper-search-in-one-tree|Rollout-model diversity beats deeper search in one tree]] — "pass@4 with GPT-4.1 mixed"
- [[Evergreen Notes/self-incrimination-exposes-covert-misbehavior-across-long-tool-using-trajectories|Self-incrimination exposes covert misbehavior across long tool-using trajectories]] — "The paper trains GPT-4.1, GPT-4.1 mini, and Gemini 2.0 Flash on 45 synthetic scientific environments and evaluates on 15 out-of-distribution environments from APPS Code Backdooring, BashArena, and SHADE-Arena, with evaluation trajectories of 39 to 51 median tool calls, roughly twice the training median."
- [[Evergreen Notes/trained-self-report-turns-false-success-claims-into-detectable-signals|Trained self-report turns false success claims into detectable signals]] — "Self-incrimination reduces undetected successful attacks from 56% to 6% for GPT-4.1"
- [[Evergreen Notes/vendor-reasoning-trace-fixes-leave-the-weakness-class-open|Vendor reasoning-trace fixes leave the weakness class open]] — "the echo to gpt-4.1 and gpt-4o"

## Relations

- evaluated on [[Entities/Dataset/apps-code-backdooring|APPS Code Backdooring]] — "The paper trains GPT-4.1, GPT-4.1 mini, and Gemini 2.0 Flash on 45 synthetic scientific environments and evaluates on 15 out-of-distribution environments from APPS Code Backdooring, BashArena, and SHADE-Arena, with evaluation trajectories of 39 to 51 median tool calls, roughly twice the training median." ([[Evergreen Notes/self-incrimination-exposes-covert-misbehavior-across-long-tool-using-trajectories|Self-incrimination exposes covert misbehavior across long tool-using trajectories]])
- evaluated on [[Entities/Dataset/basharena|BashArena]] — "The paper trains GPT-4.1, GPT-4.1 mini, and Gemini 2.0 Flash on 45 synthetic scientific environments and evaluates on 15 out-of-distribution environments from APPS Code Backdooring, BashArena, and SHADE-Arena, with evaluation trajectories of 39 to 51 median tool calls, roughly twice the training median." ([[Evergreen Notes/self-incrimination-exposes-covert-misbehavior-across-long-tool-using-trajectories|Self-incrimination exposes covert misbehavior across long tool-using trajectories]])
- evaluated on [[Entities/Dataset/shade-arena|SHADE-Arena]] — "The paper trains GPT-4.1, GPT-4.1 mini, and Gemini 2.0 Flash on 45 synthetic scientific environments and evaluates on 15 out-of-distribution environments from APPS Code Backdooring, BashArena, and SHADE-Arena, with evaluation trajectories of 39 to 51 median tool calls, roughly twice the training median." ([[Evergreen Notes/self-incrimination-exposes-covert-misbehavior-across-long-tool-using-trajectories|Self-incrimination exposes covert misbehavior across long tool-using trajectories]])
- measured by [[Entities/Concept/pass-1|pass@1]] — "Pass@1 is highest for GPT-4.1 alone (55.76)." ([[Source Notes/notes-on-scaling-test-time-compute-for-llm-agents|Notes on: Scaling Test-time Compute for LLM Agents]])
- measured by [[Entities/Metric/pass-4|Pass@4]] — "pass@4 with GPT-4.1 mixed with Claude-3-5, Gemini-2.5-Pro and Claude-3-7 reaches 74.55" ([[Evergreen Notes/rollout-model-diversity-beats-deeper-search-in-one-tree|Rollout-model diversity beats deeper search in one tree]])
- measured by [[Entities/Metric/undetected-successful-attack-rate|undetected successful attack rate]] — "It reduces undetected successful attacks from 56% to 6% for GPT-4.1" ([[Source Notes/notes-on-training-agents-to-self-report-misbehavior|Notes on: Training agents to self-report misbehavior]])
- measured by [[Entities/Metric/undetected-successful-attack-rate|undetected successful attack rate]] — "Self-incrimination reduces undetected successful attacks from 56% to 6% for GPT-4.1" ([[Evergreen Notes/trained-self-report-turns-false-success-claims-into-detectable-signals|Trained self-report turns false success claims into detectable signals]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
