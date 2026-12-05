---
title: "Shaping reward"
---

Shaping reward is the practice of adjusting rewards to steer an agent, which can change the optimal policy and create degenerate shortcuts, so it is best added as a separate reviewed step.

**Type:** Concept  
**Also called:** reward shaping  
**Mentioned in:** 3 notes

## Notes that mention it

- [[Source Notes/notes-on-proactive-monitoring-and-mitigation-of-reward-hacking-in-recursively-improving-ai-via|Notes on: Proactive Monitoring and Mitigation of Reward Hacking in Recursively Improving AI via Representational Effective Theory]] — "Reward shaping with the frozen RET monitor keeps hacking near zero across 720 optimizer steps (2x original)"
- [[Source Notes/notes-on-specification-gaming-the-flip-side-of-ai-ingenuity|Notes on: Specification gaming: the flip side of AI ingenuity]] — "Shaping rewards can change the optimal policy. A Coast Runners agent given a shaping reward for hitting green blocks along the track went in circles"
- [[Evergreen Notes/specification-gaming-lives-in-the-criteria-not-the-algorithm|Specification gaming lives in the criteria, not the algorithm]] — "Add the reward shaping as a separate reviewed step"

## Relations

- improves on [[Entities/Method/direct-loss-penalties|direct loss penalties]] — "Direct loss penalties defeat the frozen monitor over training. By step 720, known hacking responses fed through models trained with direct penalties no longer trigger the frozen monitor's original alarm rules, motivating monitor updates or recalibration during direct-penalty training; reward shaping keeps RET detecting nearly all such responses across seeds." ([[Source Notes/notes-on-proactive-monitoring-and-mitigation-of-reward-hacking-in-recursively-improving-ai-via|Notes on: Proactive Monitoring and Mitigation of Reward Hacking in Recursively Improving AI via Representational Effective Theory]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
