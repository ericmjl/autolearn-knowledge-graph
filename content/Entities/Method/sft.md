---
title: "SFT"
---

SFT is a training stage that gives models initial supervision, such as on corrected trajectories or synthetic samples, before later RL.

**Type:** Method  
**Mentioned in:** 5 notes

## Notes that mention it

- [[Evergreen Notes/independent-verification-beats-shared-visibility-for-agent-quality|Independent verification beats shared visibility for agent quality]] — "training with SFT then RL fixes the search behavior without the verdict collapsing"
- [[Source Notes/notes-on-autocompact-learning-when-to-compact-context-in-long-horizon-coding-agents|Notes on: AutoCompact: Learning When to Compact Context in Long-Horizon Coding Agents]] — "SFT is performed on the corrected trajectories, with 1,052 cold-start examples from 379 SWE-rebench tasks using GPT-5.5-Codex as judge"
- [[Source Notes/notes-on-from-delegation-to-coordination-learning-efficient-multi-agent-deep-research|Notes on: From Delegation to Coordination: Learning Efficient Multi-Agent Deep Research]] — "Main-only and shared-credit RL both regress below SFT."
- [[Source Notes/notes-on-introspection-adapters-training-llms-to-report-their-learned-behaviors|Notes on: Introspection Adapters: Training LLMs to Report Their Learned Behaviors]] — "using SFT followed by a DPO refinement stage"
- [[Evergreen Notes/sft-on-synthetic-multi-turn-trajectories-lifts-small-verifiers-past-large-outcome-reward|SFT on synthetic multi-turn trajectories lifts small verifiers past large outcome reward models]] — "15K synthetic SFT samples and 50K RL rollouts"

## Relations

- improved on by [[Entities/Method/dpo|DPO]] — "DPO refinement after SFT substantially improves verbalization accuracy" ([[Source Notes/notes-on-introspection-adapters-training-llms-to-report-their-learned-behaviors|Notes on: Introspection Adapters: Training LLMs to Report Their Learned Behaviors]])
- improved on by [[Entities/Method/lead-rl|LEAD-RL]] — "while LEAD-RL improves accuracy while reducing critical-path cost 39.5% relative to SFT." ([[Source Notes/notes-on-from-delegation-to-coordination-learning-efficient-multi-agent-deep-research|Notes on: From Delegation to Coordination: Learning Efficient Multi-Agent Deep Research]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
