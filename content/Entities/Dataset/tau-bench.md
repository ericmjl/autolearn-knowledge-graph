---
title: "tau-bench"
---

tau-bench is a benchmark in which an LLM plays a realistic customer across turns with real tool calls and a changing database, measuring pass^k reliability across runs.

**Type:** Dataset  
**Mentioned in:** 5 notes

## Notes that mention it

- [[Source Notes/notes-on-a-green-exit-code-is-not-evidence-that-the-work-happened|Notes on: A green exit code is not evidence that the work happened]] — "tau-bench pass^k measures how often an agent succeeds every time."
- [[Source Notes/notes-on-how-to-evaluate-an-ai-agent-before-production|Notes on: How to evaluate an AI agent before production]] — "In the tau-bench 2024 paper, best function-calling agents solved fewer than half the tasks and pass^8 in retail dropped below 25%"
- [[Source Notes/notes-on-monitoring-and-discovering-reward-hacking-with-internal-representations-during-llm|Notes on: Monitoring and Discovering Reward Hacking with Internal Representations during LLM Evaluations]] — "On tau-bench and ShoppingBench, probes surface validated environment-specific hacks"
- [[Source Notes/notes-on-multi-agent-simulation-how-to-test-complex-agentic-workflows-in-a-sandbox-before-they|Notes on: Multi-Agent Simulation: How to Test Complex Agentic Workflows in a Sandbox Before They Touch Production]] — "Sierra's tau-bench has an LLM play a realistic customer across turns with real tool calls and a changing database"
- [[Evergreen Notes/release-gates-consume-statistical-consistency-and-calibrated-judgment-not-one-green-run|Release gates consume statistical consistency and calibrated judgment, not one green run]] — "because tau-bench shows a correct result reached by a wrong path still breaks the policy"

## Relations

- measured by [[Entities/Metric/pass-k|pass@k]] — "tau-bench pass^k measures how often an agent succeeds every time." ([[Source Notes/notes-on-a-green-exit-code-is-not-evidence-that-the-work-happened|Notes on: A green exit code is not evidence that the work happened]])
- proposed by [[Entities/Organization/sierra|Sierra]] — "Sierra's tau-bench has an LLM play a realistic customer across turns with real tool calls and a changing database" ([[Source Notes/notes-on-multi-agent-simulation-how-to-test-complex-agentic-workflows-in-a-sandbox-before-they|Notes on: Multi-Agent Simulation: How to Test Complex Agentic Workflows in a Sandbox Before They Touch Production]])
- used to evaluate [[Entities/Method/probe|probe]] — "On tau-bench and ShoppingBench, probes surface validated environment-specific hacks" ([[Source Notes/notes-on-monitoring-and-discovering-reward-hacking-with-internal-representations-during-llm|Notes on: Monitoring and Discovering Reward Hacking with Internal Representations during LLM Evaluations]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
