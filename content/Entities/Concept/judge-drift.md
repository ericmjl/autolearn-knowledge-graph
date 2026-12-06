---
title: "judge drift"
---

Judge drift is a directional shift in an LLM judge's scoring behavior after provider updates or prompt changes, moving scores while application behavior stays constant and imitating product drift.

**Type:** Concept  
**Mentioned in:** 9 notes

## Notes that mention it

- [[Evergreen Notes/monthly-calibration-cadence-with-a-quarterly-refreshed-gold-set-keeps-llm-judges-honest|Calibration cadence and snapshot pinning keep LLM judges honest over time]] — "judge drift is directional rather than zero-mean noise"
- [[Evergreen Notes/frozen-replay-and-falling-human-agreement-catch-judge-drift-the-score-cannot-see|Frozen replay and falling human agreement catch judge drift the score cannot see]] — "Frozen replay and falling human agreement are the two signals that catch judge drift the headline score cannot see."
- [[Evergreen Notes/judge-drift-is-caught-by-strategic-sampling-over-component-level-traces|Judge drift is caught by strategic sampling over component-level traces]] — "Judge drift is caught by strategic manual sampling of judged outputs plus component-level trace visibility, not by aggregate quality scores or a launch-time calibration check."
- [[Source Notes/notes-on-ai-evaluation-drift|Notes on: AI Evaluation Drift]] — "Judge drift imitates product drift and needs paired replay."
- [[Source Notes/notes-on-evaluating-llms-in-production-from-drift-detection-to-continuous-monitoring|Notes on: Evaluating LLMs in production: From drift detection to continuous monitoring]] — "Judge drift is caught by strategic manual sampling."
- [[Source Notes/notes-on-llm-as-judge-drift-when-your-evaluator-upgrades-and-all-your-numbers-move-tianpan-co|Notes on: LLM-as-Judge Drift: When Your Evaluator Upgrades and All Your Numbers Move - TianPan.co]] — "Judge drift is directional, not Gaussian noise."
- [[Source Notes/notes-on-monitoring-judge-drift|Notes on: Monitoring Judge Drift]] — "Notes on: Monitoring Judge Drift"
- [[Source Notes/notes-on-performance-drift-in-agent-systems|Notes on: Performance Drift in Agent Systems]] — "sample 5-10% per cycle for human spot-checks to detect systematic judge drift"
- [[Source Notes/notes-on-the-lifecycle-of-llm-as-a-judge-for-large-scale-recommendation-explanations|Notes on: The Lifecycle of LLM-as-a-Judge for Large-Scale Recommendation Explanations]] — "A sustained drop in the k=0 pass rate signals a generator-side regression rather than judge drift."

## Relations

- contrasts with [[Entities/Concept/aggregate-quality-scores|aggregate quality scores]] — "Judge drift is caught by strategic manual sampling of judged outputs plus component-level trace visibility, not by aggregate quality scores or a launch-time calibration check." ([[Evergreen Notes/judge-drift-is-caught-by-strategic-sampling-over-component-level-traces|Judge drift is caught by strategic sampling over component-level traces]])
- depends on [[Entities/Method/paired-replay|paired replay]] — "Judge drift imitates product drift and needs paired replay." ([[Source Notes/notes-on-ai-evaluation-drift|Notes on: AI Evaluation Drift]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
