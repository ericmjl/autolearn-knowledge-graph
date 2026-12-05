---
title: "RET"
---

RET is a monitor method that trains a low-dimensional macrostate readout on synthetic off-policy text to detect, localize, explain, steer away from, and guide RL suppression of reward hacking in an updated model's generations.

**Type:** Method  
**Mentioned in:** 1 note

## Notes that mention it

- [[Source Notes/notes-on-proactive-monitoring-and-mitigation-of-reward-hacking-in-recursively-improving-ai-via|Notes on: Proactive Monitoring and Mitigation of Reward Hacking in Recursively Improving AI via Representational Effective Theory]] — "Ustaomeroglu and Qu prepare a Representational Effective Theory (RET) monitor before a model update changes it"

## Relations

- improves on [[Entities/Method/difference-of-means-baseline|difference-of-means baseline]] — "RET beats a linear probe and a difference-of-means baseline at token and response level." ([[Source Notes/notes-on-proactive-monitoring-and-mitigation-of-reward-hacking-in-recursively-improving-ai-via|Notes on: Proactive Monitoring and Mitigation of Reward Hacking in Recursively Improving AI via Representational Effective Theory]])
- improves on [[Entities/Method/linear-probe|linear probe]] — "RET beats a linear probe and a difference-of-means baseline at token and response level." ([[Source Notes/notes-on-proactive-monitoring-and-mitigation-of-reward-hacking-in-recursively-improving-ai-via|Notes on: Proactive Monitoring and Mitigation of Reward Hacking in Recursively Improving AI via Representational Effective Theory]])
- measured by [[Entities/Metric/auroc|AUROC]] — "The fixed RET monitor, trained on synthetic off-policy text processed by the base model, detects and localizes hacking tokens in the updated model's on-policy generations with an AUROC of 0.995." ([[Source Notes/notes-on-proactive-monitoring-and-mitigation-of-reward-hacking-in-recursively-improving-ai-via|Notes on: Proactive Monitoring and Mitigation of Reward Hacking in Recursively Improving AI via Representational Effective Theory]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
