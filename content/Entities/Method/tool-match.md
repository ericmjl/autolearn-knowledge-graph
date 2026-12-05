---
title: "Tool Match"
---

Tool Match is a deterministic evaluator that checks whether the specific tool was invoked with the expected parameters.

**Type:** Method  
**Mentioned in:** 2 notes

## Notes that mention it

- [[Source Notes/notes-on-how-cresta-grades-its-ai-agent-evaluators|Notes on: How Cresta Grades Its AI Agent Evaluators]] — "Cresta's deterministic evaluators cover Tool Match (specific tool invoked with expected parameters), Article Match (correct knowledge base article retrieved), Variable Match (structured fields captured correctly), and Action Match (platform-level actions like transfers, hang-ups, escalations actually fired)."
- [[Evergreen Notes/production-trajectory-evaluation-stacks-deterministic-and-llm-judges|Production trajectory evaluation stacks deterministic and LLM judges]] — "adding Tool Match to an LLM judge moved a loan servicing agent from a 94% to a 71% pass rate"

## Relations

- contrasts with [[Entities/Method/llm-as-a-judge|LLM-as-a-judge]] — "A loan servicing agent passed an LLM requirement evaluator at a 94% rate across test cases; adding a Tool Match evaluator that checked the authentication tool was actually called dropped the combined pass rate to 71%, because the LLM judge had been inferring authentication from conversational context." ([[Source Notes/notes-on-how-cresta-grades-its-ai-agent-evaluators|Notes on: How Cresta Grades Its AI Agent Evaluators]])
- part of [[Entities/Method/deterministic-evaluators|deterministic evaluators]] — "Cresta's deterministic evaluators cover Tool Match (specific tool invoked with expected parameters), Article Match (correct knowledge base article retrieved), Variable Match (structured fields captured correctly), and Action Match (platform-level actions like transfers, hang-ups, escalations actually fired)." ([[Source Notes/notes-on-how-cresta-grades-its-ai-agent-evaluators|Notes on: How Cresta Grades Its AI Agent Evaluators]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
