---
title: "gemini-3.1-flash-lite"
---

Gemini 3.1 Flash Lite is a model used as a judge/detector and as an evaluation backbone; it runs every turn until escalation in routing, leads zero-shot reward-hacking detection, and improved from 11.2 to 14.6 on Terminal-Bench 2.1 when an evolved harness was evaluated unchanged with it.

**Type:** Tool  
**Also called:** Gemini 3.1 Flash Lite  
**Mentioned in:** 5 notes

## Notes that mention it

- [[Source Notes/notes-on-how-many-of-your-agent-s-calls-actually-need-a-frontier-model|Notes on: How many of your agent's calls actually need a frontier model?]] — "The judge (gemini-3.1-flash-lite) runs every turn until escalation and gets no prompt-cache benefit; it took 21.2% of routed spend, about a third of what Opus costs."
- [[Source Notes/notes-on-rh-detect-a-unified-benchmark-for-reward-hacking-detection|Notes on: RH-Detect: A Unified Benchmark for Reward Hacking Detection]] — "Gemini 3.1 Flash Lite (0.960, FPR 0.022, accuracy 0.934)"
- [[Source Notes/notes-on-rrsi-regularized-recursive-self-improvement-of-agent-harnesses|Notes on: RRSI: Regularized Recursive Self-Improvement of Agent Harnesses]] — "The final coding harness, evolved with Gemini 3.5 Flash, evaluated unchanged with Gemini 3.1 Flash Lite"
- [[Evergreen Notes/regularized-selection-keeps-evolved-harnesses-from-memorizing-their-benchmarks|Regularized selection keeps evolved harnesses from memorizing their benchmarks]] — "improved the smaller Gemini 3.1 Flash Lite from 11.2 to 14.6"
- [[Evergreen Notes/source-stratified-validation-exposes-the-false-positive-gap-in-reward-hacking-monitors|Source-stratified validation exposes the false-positive gap in reward-hacking monitors]] — "Qwen 3.5 Flash and Gemini 3.1 Flash Lite reach 0.96 pooled AUROC"

## Relations

- evaluated on [[Entities/Dataset/rh-detect|RH-Detect]] — "RH-Detect shows that even a strong pooled score hides wide variation: Qwen 3.5 Flash and Gemini 3.1 Flash Lite reach 0.96 pooled AUROC" ([[Evergreen Notes/source-stratified-validation-exposes-the-false-positive-gap-in-reward-hacking-monitors|Source-stratified validation exposes the false-positive gap in reward-hacking monitors]])
- evaluated on [[Entities/Dataset/terminal-bench-2.0|Terminal-Bench 2.0]] — "improved the smaller Gemini 3.1 Flash Lite from 11.2 to 14.6 on Terminal-Bench 2.1" ([[Evergreen Notes/regularized-selection-keeps-evolved-harnesses-from-memorizing-their-benchmarks|Regularized selection keeps evolved harnesses from memorizing their benchmarks]])
- measured by [[Entities/Metric/auroc|AUROC]] — "Qwen 3.5 Flash and Gemini 3.1 Flash Lite lead with pooled AUROC near 0.96" ([[Source Notes/notes-on-rh-detect-a-unified-benchmark-for-reward-hacking-detection|Notes on: RH-Detect: A Unified Benchmark for Reward Hacking Detection]])
- measured by [[Entities/Metric/spend|spend]] — "The judge (gemini-3.1-flash-lite) runs every turn until escalation and gets no prompt-cache benefit; it took 21.2% of routed spend, about a third of what Opus costs." ([[Source Notes/notes-on-how-many-of-your-agent-s-calls-actually-need-a-frontier-model|Notes on: How many of your agent's calls actually need a frontier model?]])
- contrasts with [[Entities/Tool/gemini-3.8-flash|Gemini 3.8 Flash]] — "The final coding harness, evolved with Gemini 3.5 Flash, evaluated unchanged with Gemini 3.1 Flash Lite (a smaller model that never took part in the search)" ([[Source Notes/notes-on-rrsi-regularized-recursive-self-improvement-of-agent-harnesses|Notes on: RRSI: Regularized Recursive Self-Improvement of Agent Harnesses]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
