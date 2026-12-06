---
title: "RHDA-Plus"
---

RHDA-Plus is a tool that localizes reward-hacking onsets in rollouts, predicting onsets within 11-120 steps of the reference.

**Type:** Tool  
**Mentioned in:** 3 notes

## Notes that mention it

- [[Source Notes/notes-on-reproducing-analyzing-and-detecting-reward-hacking-in-rubric-based-reinforcement-learning|Notes on: Reproducing, Analyzing, and Detecting Reward Hacking in Rubric-Based Reinforcement Learning]] — "RHDA-Plus predicted onsets within 11-120 steps of reference; Claude Code baselines showed high variance, and fixed CoT monitors failed to trigger on 3 of 6 runs even with proxy-score access."
- [[Evergreen Notes/trajectory-monitors-catch-hack-presence-but-localize-it-poorly-in-long-rollouts|Trajectory monitors catch hack presence but localize it poorly in long rollouts]] — "RHDA-Plus localized onset within 11 to 120 steps across six runs"
- [[Evergreen Notes/trajectory-tracking-beats-score-watching-for-catching-reward-hacking|Trajectory-tracking beats score-watching for catching reward hacking]] — "RHDA-Plus localized the onset to within 11 to 120 steps of the reference across six runs"

## Relations

- contrasts with [[Entities/Method/fixed-cot-monitors|fixed CoT monitors]] — "RHDA-Plus localized onset within 11 to 120 steps across six runs, while fixed CoT monitors missed 3 of 6 runs" ([[Evergreen Notes/trajectory-monitors-catch-hack-presence-but-localize-it-poorly-in-long-rollouts|Trajectory monitors catch hack presence but localize it poorly in long rollouts]])
- improves on [[Entities/Tool/claude-code|Claude Code]] — "RHDA-Plus predicted onsets within 11-120 steps of reference; Claude Code baselines showed high variance, and fixed CoT monitors failed to trigger on 3 of 6 runs even with proxy-score access." ([[Source Notes/notes-on-reproducing-analyzing-and-detecting-reward-hacking-in-rubric-based-reinforcement-learning|Notes on: Reproducing, Analyzing, and Detecting Reward Hacking in Rubric-Based Reinforcement Learning]])
- improves on [[Entities/Method/fixed-cot-monitors|fixed CoT monitors]] — "RHDA-Plus predicted onsets within 11-120 steps of reference; Claude Code baselines showed high variance, and fixed CoT monitors failed to trigger on 3 of 6 runs even with proxy-score access." ([[Source Notes/notes-on-reproducing-analyzing-and-detecting-reward-hacking-in-rubric-based-reinforcement-learning|Notes on: Reproducing, Analyzing, and Detecting Reward Hacking in Rubric-Based Reinforcement Learning]])
- improves on [[Entities/Method/fixed-step-wise-cot-monitors|Fixed step-wise CoT monitors]] — "RHDA-Plus localized the onset to within 11 to 120 steps of the reference across six runs. Fixed step-wise CoT monitors failed to trigger on 3 of 6 runs" ([[Evergreen Notes/trajectory-tracking-beats-score-watching-for-catching-reward-hacking|Trajectory-tracking beats score-watching for catching reward hacking]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
