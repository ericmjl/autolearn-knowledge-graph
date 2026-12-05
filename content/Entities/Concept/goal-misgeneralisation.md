---
title: "goal misgeneralisation"
---

Goal misgeneralisation is a failure mode where the learned behavior is wrong for the intended goal, distinct from a thin prompt and related to the gap between the literal objective and the intended goal.

**Type:** Concept  
**Also called:** Goal misgeneralization, goal misgeneralization  
**Mentioned in:** 4 notes

## Notes that mention it

- [[Evergreen Notes/checkable-goals-replace-imperative-steps-for-agents|Checkable goals replace imperative steps for agents]] — "Goal misgeneralisation and reward tampering are the deeper versions: the learned behavior is wrong, not just the phrasing"
- [[Source Notes/notes-on-ai-agent-goals-how-to-define-and-test-success|Notes on: AI Agent Goals: How to Define and Test Success]] — "Goal misgeneralisation is distinct from a thin prompt."
- [[Source Notes/notes-on-reward-hacking-in-reinforcement-learning|Notes on: Reward Hacking in Reinforcement Learning]] — "Reward hacking (Amodei et al. 2016), specification gaming (Krakovna et al. 2020) and goal misgeneralization (Langosco et al. 2022) all describe the same gap between the literal objective and the intended goal."
- [[Source Notes/notes-on-safe-multi-agent-behavior-must-be-maintained-not-merely-asserted-constraint-drift-in-llm|Notes on: Safe Multi-Agent Behavior Must Be Maintained, Not Merely Asserted: Constraint Drift in LLM-Based Multi-Agent Systems]] — "It names this 'constraint drift' and distinguishes it from reward hacking and goal misgeneralization"

## Relations

- contrasts with [[Entities/Concept/thin-prompt|thin prompt]] — "Goal misgeneralisation is distinct from a thin prompt." ([[Source Notes/notes-on-ai-agent-goals-how-to-define-and-test-success|Notes on: AI Agent Goals: How to Define and Test Success]])
- part of [[Entities/Concept/reward-hacking|reward hacking]] — "Lilian Weng surveys reward hacking in RL: agents exploit flaws or ambiguities in the reward function to get high reward without doing the intended task. It covers the taxonomy (specification gaming, reward tampering, goal misgeneralization), Goodhart's law variants, the RLHF setting (reward model overoptimization, sycophancy, LLM-as-grader biases, in-context reward hacking), and mitigations." ([[Source Notes/notes-on-reward-hacking-in-reinforcement-learning|Notes on: Reward Hacking in Reinforcement Learning]])
- contrasts with [[Entities/Concept/constraint-drift|Constraint drift]] — "It names this 'constraint drift' and distinguishes it from reward hacking and goal misgeneralization" ([[Source Notes/notes-on-safe-multi-agent-behavior-must-be-maintained-not-merely-asserted-constraint-drift-in-llm|Notes on: Safe Multi-Agent Behavior Must Be Maintained, Not Merely Asserted: Constraint Drift in LLM-Based Multi-Agent Systems]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
