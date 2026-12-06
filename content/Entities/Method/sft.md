---
title: "SFT"
---

SFT is a training stage used as a baseline or initialization before RL or DPO refinement; training with SFT then RL fixes search behavior.

**Type:** Method  
**Mentioned in:** 4 notes

## Notes that mention it

- [[Evergreen Notes/independent-verification-beats-shared-visibility-for-agent-quality|Independent verification beats shared visibility for agent quality]] — "training with SFT then RL fixes the search behavior without the verdict collapsing"
- [[Source Notes/notes-on-from-delegation-to-coordination-learning-efficient-multi-agent-deep-research|Notes on: From Delegation to Coordination: Learning Efficient Multi-Agent Deep Research]] — "Main-only and shared-credit RL both regress below SFT."
- [[Source Notes/notes-on-introspection-adapters-training-llms-to-report-their-learned-behaviors|Notes on: Introspection Adapters: Training LLMs to Report Their Learned Behaviors]] — "using SFT followed by a DPO refinement stage"
- [[Evergreen Notes/sft-on-synthetic-multi-turn-trajectories-lifts-small-verifiers-past-large-outcome-reward|SFT on synthetic multi-turn trajectories lifts small verifiers past large outcome reward models]] — "15K synthetic SFT samples and 50K RL rollouts"

## Relations

- improved on by [[Entities/Method/dpo|DPO]] — "DPO refinement after SFT substantially improves verbalization accuracy" ([[Source Notes/notes-on-introspection-adapters-training-llms-to-report-their-learned-behaviors|Notes on: Introspection Adapters: Training LLMs to Report Their Learned Behaviors]])
- improved on by [[Entities/Method/lead-rl|LEAD-RL]] — "while LEAD-RL improves accuracy while reducing critical-path cost 39.5% relative to SFT." ([[Source Notes/notes-on-from-delegation-to-coordination-learning-efficient-multi-agent-deep-research|Notes on: From Delegation to Coordination: Learning Efficient Multi-Agent Deep Research]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
