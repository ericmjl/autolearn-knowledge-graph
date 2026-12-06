---
title: "calibration gate"
---

A calibration gate is a screening check that an LLM judge must pass, covering discriminability, self-preference and human-label agreement, before it can block a merge.

**Type:** Concept  
**Also called:** calibration gates  
**Mentioned in:** 3 notes

## Notes that mention it

- [[Evergreen Notes/a-calibrated-judge-needs-a-golden-set-that-refreshes-with-production-traffic|A calibrated judge needs a golden set that refreshes with production traffic]] — "the calibration gate itself is discriminability screening, self-preference screening, and human-label agreement above roughly 0.80"
- [[Source Notes/notes-on-your-llm-judge-is-untested-software-gate-it-like-the-rest-of-the-suite|Notes on: Your LLM Judge Is Untested Software. Gate It Like the Rest of the Suite.]] — "it must clear the same calibration gates as the agent it grades before it can block a merge"
- [[Evergreen Notes/uncalibrated-judges-may-comment-but-must-never-block-the-merge|Uncalibrated judges may comment but must never block the merge]] — "it is merge-blocking only after it passes a calibration gate for the rubric and corpus it grades"

## Relations

- measured by [[Entities/Metric/human-label-agreement|human-label agreement]] — "the calibration gate itself is discriminability screening, self-preference screening, and human-label agreement above roughly 0.80" ([[Evergreen Notes/a-calibrated-judge-needs-a-golden-set-that-refreshes-with-production-traffic|A calibrated judge needs a golden set that refreshes with production traffic]])
- depended on by [[Entities/Method/llm-as-a-judge|LLM-as-a-judge]] — "an LLM judge is software under test like any other component, and that it must clear the same calibration gates as the agent it grades before it can block a merge." ([[Source Notes/notes-on-your-llm-judge-is-untested-software-gate-it-like-the-rest-of-the-suite|Notes on: Your LLM Judge Is Untested Software. Gate It Like the Rest of the Suite.]])
- depended on by [[Entities/Method/llm-as-a-judge|LLM-as-a-judge]] — "An LLM judge is software under test, and it is merge-blocking only after it passes a calibration gate for the rubric and corpus it grades." ([[Evergreen Notes/uncalibrated-judges-may-comment-but-must-never-block-the-merge|Uncalibrated judges may comment but must never block the merge]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
