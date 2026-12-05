---
title: "AppWorld"
---

AppWorld is a benchmark used to measure how agents interact with injected solutions. In AppWorld, discovery exceeds 90% while interaction@1 never surpasses 6.3%, making the discovery-interaction gap starkest.

**Type:** Dataset  
**Mentioned in:** 3 notes

## Notes that mention it

- [[Evergreen Notes/agents-discover-solutions-but-rarely-act-on-them|Agents discover solutions but rarely act on them]] — "in AppWorld the gap is stark: 97.54 percent of runs see documentation stating that a command "returns the complete solution to this task" while fewer than one percent call it."
- [[Source Notes/notes-on-agents-explore-but-agents-ignore-llms-lack-environmental-curiosity|Notes on: Agents Explore but Agents Ignore: LLMs Lack Environmental Curiosity]] — "The discovery-interaction gap is starkest in AppWorld."
- [[Source Notes/notes-on-your-agent-aced-the-task-will-it-do-it-again|Notes on: Your Agent Aced the Task. Will It Do It Again?]] — "a ReAct agent on AppWorld GPT-4.1 averages 77.4% (Mean@5)"

## Relations

- measured by [[Entities/Metric/discovery|discovery]] — "On AppWorld, discovery exceeds 90% but interaction@1 never surpasses 6.3%." ([[Source Notes/notes-on-agents-explore-but-agents-ignore-llms-lack-environmental-curiosity|Notes on: Agents Explore but Agents Ignore: LLMs Lack Environmental Curiosity]])
- measured by [[Entities/Metric/interaction-1|interaction@1]] — "On AppWorld, discovery exceeds 90% but interaction@1 never surpasses 6.3%." ([[Source Notes/notes-on-agents-explore-but-agents-ignore-llms-lack-environmental-curiosity|Notes on: Agents Explore but Agents Ignore: LLMs Lack Environmental Curiosity]])
- used to evaluate [[Entities/Tool/gpt-oss-120b|gpt-oss-120B]] — "The discovery-interaction gap is starkest in AppWorld. In 97.54% of attempts, gpt-oss-120b sees documentation stating that a command "returns the complete solution to this task", yet calls the solution API only 0.53% of the time." ([[Source Notes/notes-on-agents-explore-but-agents-ignore-llms-lack-environmental-curiosity|Notes on: Agents Explore but Agents Ignore: LLMs Lack Environmental Curiosity]])
- used to evaluate [[Entities/Method/react|ReAct]] — "a ReAct agent on AppWorld GPT-4.1 averages 77.4% (Mean@5)" ([[Source Notes/notes-on-your-agent-aced-the-task-will-it-do-it-again|Notes on: Your Agent Aced the Task. Will It Do It Again?]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
