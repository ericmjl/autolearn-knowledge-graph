---
title: "RET"
---

RET is a method that trains a frozen low-dimensional macrostate monitor on synthetic off-policy text from an earlier checkpoint, then uses it to detect, localize, steer away from, and guide RL against reward hacking in an updated model.

**Type:** Method  
**Mentioned in:** 2 notes

## Notes that mention it

- [[Source Notes/notes-on-proactive-monitoring-and-mitigation-of-reward-hacking-in-recursively-improving-ai-via|Notes on: Proactive Monitoring and Mitigation of Reward Hacking in Recursively Improving AI via Representational Effective Theory]] — "Ustaomeroglu and Qu prepare a Representational Effective Theory (RET) monitor before a model update changes it"
- [[Evergreen Notes/prepare-the-reward-hacking-monitor-before-the-update-not-after|Prepare the reward-hacking monitor before the update, not after]] — "RET shows a complementary path: train a monitor on synthetic off-policy text elicited by an earlier checkpoint, freeze it, and read it on the updated model's on-policy generations."

## Relations

- contrasts with [[Entities/Concept/stratified-validation|Stratified validation]] — "RET is a response-level detector in one reward-hacking environment, so it says nothing about false-positive rates on multi-turn tool-use traces with thin data. Stratified validation reports what the proactive monitor cannot: which slices are weak." ([[Evergreen Notes/prepare-the-reward-hacking-monitor-before-the-update-not-after|Prepare the reward-hacking monitor before the update, not after]])
- improves on [[Entities/Method/difference-of-means-baseline|difference-of-means baseline]] — "RET beats a linear probe and a difference-of-means baseline at token and response level." ([[Source Notes/notes-on-proactive-monitoring-and-mitigation-of-reward-hacking-in-recursively-improving-ai-via|Notes on: Proactive Monitoring and Mitigation of Reward Hacking in Recursively Improving AI via Representational Effective Theory]])
- improves on [[Entities/Method/linear-probe|linear probe]] — "RET beats a linear probe and a difference-of-means baseline at token and response level." ([[Source Notes/notes-on-proactive-monitoring-and-mitigation-of-reward-hacking-in-recursively-improving-ai-via|Notes on: Proactive Monitoring and Mitigation of Reward Hacking in Recursively Improving AI via Representational Effective Theory]])
- measured by [[Entities/Metric/auroc|AUROC]] — "The fixed RET monitor, trained on synthetic off-policy text processed by the base model, detects and localizes hacking tokens in the updated model's on-policy generations with an AUROC of 0.995." ([[Source Notes/notes-on-proactive-monitoring-and-mitigation-of-reward-hacking-in-recursively-improving-ai-via|Notes on: Proactive Monitoring and Mitigation of Reward Hacking in Recursively Improving AI via Representational Effective Theory]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
