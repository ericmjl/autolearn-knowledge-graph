---
title: "Kimi-K2"
---

Kimi-K2 is a model evaluated in agentic-AI studies of token consumption and failure modes.

**Type:** Tool  
**Mentioned in:** 4 notes

## Notes that mention it

- [[Evergreen Notes/agents-underestimate-their-own-token-cost-before-execution|Agents underestimate their own token cost before execution]] — "while Kimi-K2 and Claude Sonnet-4.5 burn over 1.5 million more tokens"
- [[Source Notes/notes-on-how-do-ai-agents-spend-your-money-analyzing-and-predicting-token-consumption-in-agentic|Notes on: How Do AI Agents Spend Your Money? Analyzing and Predicting Token Consumption in Agentic Coding Tasks]] — "Kimi-K2 and Claude Sonnet-4.5 consume over 1.5 million more tokens on average than GPT-5 on the same tasks"
- [[Source Notes/notes-on-ibm-and-uc-berkeley-diagnose-why-enterprise-agents-fail-using-it-bench-and-mast|Notes on: IBM and UC Berkeley Diagnose Why Enterprise Agents Fail Using IT-Bench and MAST]] — "Kimi-K2 sits in the middle at 4.7."
- [[Evergreen Notes/pass-rate-over-seeds-is-noise-until-failures-are-grouped-by-cause|Pass-rate over seeds is noise until failures are grouped by cause]] — "Kimi-K2 compoundingly (4.7)"

## Relations

- contrasts with [[Entities/Tool/gpt-5|GPT-5]] — "Kimi-K2 and Claude Sonnet-4.5 consume over 1.5 million more tokens on average than GPT-5 on the same tasks" ([[Source Notes/notes-on-how-do-ai-agents-spend-your-money-analyzing-and-predicting-token-consumption-in-agentic|Notes on: How Do AI Agents Spend Your Money? Analyzing and Predicting Token Consumption in Agentic Coding Tasks]])
- depends on [[Entities/Method/deterministic-state-machine|deterministic state machine]] — "Kimi-K2 needs a deterministic state machine for termination" ([[Source Notes/notes-on-ibm-and-uc-berkeley-diagnose-why-enterprise-agents-fail-using-it-bench-and-mast|Notes on: IBM and UC Berkeley Diagnose Why Enterprise Agents Fail Using IT-Bench and MAST]])
- measured by [[Entities/Metric/failure-modes-per-failed-trace|failure modes per failed trace]] — "Gemini-3-Flash failed surgically (2.6 failure modes per failed trace), Kimi-K2 compoundingly (4.7), and GPT-OSS-120B catastrophically (5.3, with 24% loss of conversation history)" ([[Evergreen Notes/pass-rate-over-seeds-is-noise-until-failures-are-grouped-by-cause|Pass-rate over seeds is noise until failures are grouped by cause]])
- contrasts with [[Entities/Tool/gpt-5|GPT-5]] — "GPT-5 and GPT-5.2 stay near the efficient region (mild failure-subset increase), while Kimi-K2 and Claude Sonnet-4.5 burn over 1.5 million more tokens on the same tasks" ([[Evergreen Notes/agents-underestimate-their-own-token-cost-before-execution|Agents underestimate their own token cost before execution]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
