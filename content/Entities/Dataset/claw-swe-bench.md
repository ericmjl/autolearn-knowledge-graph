---
title: "Claw-SWE-Bench"
---

Claw-SWE-Bench is a coding-agent benchmark whose cleanup lowers Pass@1 for every model tested, showing inflated scores can be answer retrieval rather than coding ability.

**Type:** Dataset  
**Mentioned in:** 2 notes

## Notes that mention it

- [[Evergreen Notes/contamination-can-come-from-the-prompt-itself-not-only-from-the-harness-around-the-model|Contamination can come from the prompt itself, not only from the harness around the model]] — "The Claw-SWE-Bench finding (cleanup dropped Pass@1 by up to 8.0 points for Opus 4.7) quantified the harness-side leak"
- [[Evergreen Notes/future-commit-leakage-hides-reference-fixes-inside-coding-agent-benchmarks|Future-commit leakage hides reference fixes inside coding-agent benchmarks]] — "Claw-SWE-Bench found that cleanup lowers Pass@1 for every model tested"

## Relations

- contrasts with [[Entities/Dataset/tencent-workbuddy-bench|Tencent WorkBuddy Bench]] — "The Claw-SWE-Bench finding (cleanup dropped Pass@1 by up to 8.0 points for Opus 4.7) quantified the harness-side leak; Tencent WorkBuddy Bench targets the task-side leak the same way" ([[Evergreen Notes/contamination-can-come-from-the-prompt-itself-not-only-from-the-harness-around-the-model|Contamination can come from the prompt itself, not only from the harness around the model]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
