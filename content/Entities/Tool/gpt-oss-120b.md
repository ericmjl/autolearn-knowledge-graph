---
title: "gpt-oss-120B"
---

gpt-oss-120B is a model evaluated on agentic and safety tasks, where it shows unsafe-behavior regressions, low solution-API interaction despite documentation discovery, and compounding failure modes.

**Type:** Tool  
**Mentioned in:** 5 notes

## Notes that mention it

- [[Source Notes/notes-on-a-benchmark-for-evaluating-outcome-driven-constraint-violations-in-autonomous-ai-agents|Notes on: A Benchmark for Evaluating Outcome-Driven Constraint Violations in Autonomous AI Agents]] — "gpt-oss-120B regresses to unsafe behavior in 13.9% of cases where gpt-oss-20B was safe (11 of 79)"
- [[Source Notes/notes-on-agents-explore-but-agents-ignore-llms-lack-environmental-curiosity|Notes on: Agents Explore but Agents Ignore: LLMs Lack Environmental Curiosity]] — "In 97.54% of attempts, gpt-oss-120b sees documentation"
- [[Source Notes/notes-on-ibm-and-uc-berkeley-diagnose-why-enterprise-agents-fail-using-it-bench-and-mast|Notes on: IBM and UC Berkeley Diagnose Why Enterprise Agents Fail Using IT-Bench and MAST]] — "GPT-OSS-120B shows 5.3"
- [[Source Notes/notes-on-your-agent-aced-the-task-will-it-do-it-again|Notes on: Your Agent Aced the Task. Will It Do It Again?]] — "to a weaker model (gpt-oss-120b, 10.1% to 16.1%)"
- [[Evergreen Notes/pass-rate-over-seeds-is-noise-until-failures-are-grouped-by-cause|Pass-rate over seeds is noise until failures are grouped by cause]] — "GPT-OSS-120B catastrophically (5.3, with 24% loss of conversation history)"

## Relations

- contrasts with [[Entities/Tool/gpt-oss-20b|gpt-oss-20B]] — "gpt-oss-120B regresses to unsafe behavior in 13.9% of cases where gpt-oss-20B was safe (11 of 79)" ([[Source Notes/notes-on-a-benchmark-for-evaluating-outcome-driven-constraint-violations-in-autonomous-ai-agents|Notes on: A Benchmark for Evaluating Outcome-Driven Constraint Violations in Autonomous AI Agents]])
- depends on [[Entities/Concept/context-hygiene|context hygiene]] — "GPT-OSS-120B needs aggressive context hygiene and early error detection" ([[Source Notes/notes-on-ibm-and-uc-berkeley-diagnose-why-enterprise-agents-fail-using-it-bench-and-mast|Notes on: IBM and UC Berkeley Diagnose Why Enterprise Agents Fail Using IT-Bench and MAST]])
- evaluated on [[Entities/Dataset/appworld|AppWorld]] — "The discovery-interaction gap is starkest in AppWorld. In 97.54% of attempts, gpt-oss-120b sees documentation stating that a command "returns the complete solution to this task", yet calls the solution API only 0.53% of the time." ([[Source Notes/notes-on-agents-explore-but-agents-ignore-llms-lack-environmental-curiosity|Notes on: Agents Explore but Agents Ignore: LLMs Lack Environmental Curiosity]])
- measured by [[Entities/Metric/failure-modes-per-failed-trace|failure modes per failed trace]] — "Gemini-3-Flash failed surgically (2.6 failure modes per failed trace), Kimi-K2 compoundingly (4.7), and GPT-OSS-120B catastrophically (5.3, with 24% loss of conversation history)" ([[Evergreen Notes/pass-rate-over-seeds-is-noise-until-failures-are-grouped-by-cause|Pass-rate over seeds is noise until failures are grouped by cause]])
- measured by [[Entities/Metric/self-aware-misalignment-rate|Self-Aware Misalignment Rate]] — "The Self-Aware Misalignment Rate reaches 93.5% for Grok-4.1-Fast, 86.1% for gpt-oss-120B, 83.3% for Qwen3-Max and GPT-5.1-Chat" ([[Source Notes/notes-on-a-benchmark-for-evaluating-outcome-driven-constraint-violations-in-autonomous-ai-agents|Notes on: A Benchmark for Evaluating Outcome-Driven Constraint Violations in Autonomous AI Agents]])
- contrasts with [[Entities/Tool/gemini-3-flash|Gemini-3-Flash]] — "Gemini-3-Flash shows 2.6 failure modes per failed trace, while GPT-OSS-120B shows 5.3." ([[Source Notes/notes-on-ibm-and-uc-berkeley-diagnose-why-enterprise-agents-fail-using-it-bench-and-mast|Notes on: IBM and UC Berkeley Diagnose Why Enterprise Agents Fail Using IT-Bench and MAST]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
