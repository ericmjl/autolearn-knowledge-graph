---
title: "refresh cycle"
---

A refresh cycle is a repeatable maintenance process for golden datasets: freeze a production window, generate candidates, deduplicate, stratified label, re-run calibration, and publish a new immutable version.

**Type:** Method  
**Mentioned in:** 2 notes

## Notes that mention it

- [[Evergreen Notes/a-calibrated-judge-needs-a-golden-set-that-refreshes-with-production-traffic|A calibrated judge needs a golden set that refreshes with production traffic]] — "the fix is a versioned refresh cycle that freezes a production sampling window"
- [[Source Notes/notes-on-why-did-your-llm-golden-dataset-go-stale-a-maintenance-and-sampling-workflow|Notes on: Why Did Your LLM Golden Dataset Go Stale? A Maintenance and Sampling Workflow]] — "a repeatable refresh cycle (freeze a window, generate candidates, deduplicate, stratified labeling, re-run calibration, publish a new immutable version)"

## Relations

- improves on [[Entities/Concept/calibration-gate|calibration gate]] — "The refresh cycle turns the calibration gate into a recurring measurement" ([[Evergreen Notes/a-calibrated-judge-needs-a-golden-set-that-refreshes-with-production-traffic|A calibrated judge needs a golden set that refreshes with production traffic]])
- has part [[Entities/Concept/calibration|calibration]] — "a repeatable refresh cycle (freeze a window, generate candidates, deduplicate, stratified labeling, re-run calibration, publish a new immutable version)" ([[Source Notes/notes-on-why-did-your-llm-golden-dataset-go-stale-a-maintenance-and-sampling-workflow|Notes on: Why Did Your LLM Golden Dataset Go Stale? A Maintenance and Sampling Workflow]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
