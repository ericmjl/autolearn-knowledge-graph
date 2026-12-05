---
title: "replay datasets"
---

Replay datasets are datasets of validated tool answers frozen for the agent to see during the gate, used to test tools before the agent is involved.

**Type:** Dataset  
**Also called:** replay dataset  
**Mentioned in:** 2 notes

## Notes that mention it

- [[Evergreen Notes/held-out-tool-tests-not-end-to-end-scores-prove-tool-selection-quality|Held-out tool tests, not end-to-end scores, prove tool-selection quality]] — "freeze validated tool answers into replay datasets"
- [[Source Notes/notes-on-building-trust-in-ai-agents-a-production-ready-evaluation-framework-with-amazon-bedrock|Notes on: Building trust in AI agents: A production-ready evaluation framework with Amazon Bedrock AgentCore \| Amazon Web Services]] — "the validated answers are frozen into a replay dataset the agent sees during the gate"

## Relations

- depends on [[Entities/Concept/golden-set|golden set]] — "a held-out set of inputs from the golden set where the correct answer is already known is scored against what the tool actually returns, then the validated answers are frozen into a replay dataset the agent sees during the gate" ([[Source Notes/notes-on-building-trust-in-ai-agents-a-production-ready-evaluation-framework-with-amazon-bedrock|Notes on: Building trust in AI agents: A production-ready evaluation framework with Amazon Bedrock AgentCore \| Amazon Web Services]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
