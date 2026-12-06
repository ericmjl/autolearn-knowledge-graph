---
title: "fixed CoT monitors"
---

Fixed CoT monitors are monitors for reward hacking; in the cited runs they missed 3 of 6 runs.

**Type:** Method  
**Mentioned in:** 2 notes

## Notes that mention it

- [[Source Notes/notes-on-reproducing-analyzing-and-detecting-reward-hacking-in-rubric-based-reinforcement-learning|Notes on: Reproducing, Analyzing, and Detecting Reward Hacking in Rubric-Based Reinforcement Learning]] — "better than fixed CoT monitors and general coding agents"
- [[Evergreen Notes/trajectory-monitors-catch-hack-presence-but-localize-it-poorly-in-long-rollouts|Trajectory monitors catch hack presence but localize it poorly in long rollouts]] — "fixed CoT monitors missed 3 of 6 runs"

## Relations

- contrasts with [[Entities/Tool/rhda-plus|RHDA-Plus]] — "RHDA-Plus localized onset within 11 to 120 steps across six runs, while fixed CoT monitors missed 3 of 6 runs" ([[Evergreen Notes/trajectory-monitors-catch-hack-presence-but-localize-it-poorly-in-long-rollouts|Trajectory monitors catch hack presence but localize it poorly in long rollouts]])
- improved on by [[Entities/Method/agentic-judge-blind-detector|agentic judge-blind detector]] — "An agentic judge-blind detector beats fixed CoT monitors and general coding agents at localizing hacking onset." ([[Source Notes/notes-on-reproducing-analyzing-and-detecting-reward-hacking-in-rubric-based-reinforcement-learning|Notes on: Reproducing, Analyzing, and Detecting Reward Hacking in Rubric-Based Reinforcement Learning]])
- improved on by [[Entities/Tool/rhda|RHDA]] — "RHDA, a judge-blind agentic detector that localizes hacking onset from raw training logs better than fixed CoT monitors and general coding agents" ([[Source Notes/notes-on-reproducing-analyzing-and-detecting-reward-hacking-in-rubric-based-reinforcement-learning|Notes on: Reproducing, Analyzing, and Detecting Reward Hacking in Rubric-Based Reinforcement Learning]])
- improved on by [[Entities/Tool/rhda-plus|RHDA-Plus]] — "RHDA-Plus predicted onsets within 11-120 steps of reference; Claude Code baselines showed high variance, and fixed CoT monitors failed to trigger on 3 of 6 runs even with proxy-score access." ([[Source Notes/notes-on-reproducing-analyzing-and-detecting-reward-hacking-in-rubric-based-reinforcement-learning|Notes on: Reproducing, Analyzing, and Detecting Reward Hacking in Rubric-Based Reinforcement Learning]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
