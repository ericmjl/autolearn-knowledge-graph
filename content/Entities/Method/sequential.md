---
title: "Sequential"
---

Sequential is a multi-agent system architecture among five compared in controlled studies of multi-hop reasoning.

**Type:** Method  
**Mentioned in:** 2 notes

## Notes that mention it

- [[Source Notes/notes-on-single-agent-llms-outperform-multi-agent-systems-on-multi-hop-reasoning-under-equal|Notes on: Single-Agent LLMs Outperform Multi-Agent Systems on Multi-Hop Reasoning Under Equal Thinking Token Budgets]] — "five MAS architectures (Sequential, Subtask-parallel, Parallel-roles, Debate, Ensemble)"
- [[Evergreen Notes/single-agent-reasoning-wins-on-matched-budgets-until-context-degrades|Single-agent reasoning wins on matched budgets until context degrades]] — "SAS matched or beat Sequential, Debate, Parallel-roles, Ensemble, and Subtask-parallel at every budget above 100 tokens"

## Relations

- improves on [[Entities/Concept/sas|SAS]] — "when tokens are masked or substituted at heavy levels (alpha=0.7), Sequential MAS becomes clearly better than SAS" ([[Evergreen Notes/single-agent-reasoning-wins-on-matched-budgets-until-context-degrades|Single-agent reasoning wins on matched budgets until context degrades]])
- part of [[Entities/Concept/mas|MAS]] — "five MAS architectures (Sequential, Subtask-parallel, Parallel-roles, Debate, Ensemble)" ([[Source Notes/notes-on-single-agent-llms-outperform-multi-agent-systems-on-multi-hop-reasoning-under-equal|Notes on: Single-Agent LLMs Outperform Multi-Agent Systems on Multi-Hop Reasoning Under Equal Thinking Token Budgets]])
- contrasts with [[Entities/Concept/sas|SAS]] — "SAS anchors tightly to the question's lexical cues and sometimes drops the gold span in its final answer, while Sequential MAS over-explores and canvasses about twice as many entities" ([[Evergreen Notes/single-agent-reasoning-wins-on-matched-budgets-until-context-degrades|Single-agent reasoning wins on matched budgets until context degrades]])
- improved on by [[Entities/Concept/sas|SAS]] — "SAS matched or beat Sequential, Debate, Parallel-roles, Ensemble, and Subtask-parallel at every budget above 100 tokens" ([[Evergreen Notes/single-agent-reasoning-wins-on-matched-budgets-until-context-degrades|Single-agent reasoning wins on matched budgets until context degrades]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
