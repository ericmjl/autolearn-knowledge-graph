---
title: "Qwen 3.6-flash"
---

Qwen 3.6-flash (also called Qwen 3.5 Flash) is a model evaluated on coding-agent benchmarks and reward-hacking detection.

**Type:** Tool  
**Also called:** Qwen 3.5 Flash  
**Mentioned in:** 4 notes

## Notes that mention it

- [[Evergreen Notes/future-commit-leakage-hides-reference-fixes-inside-coding-agent-benchmarks|Future-commit leakage hides reference fixes inside coding-agent benchmarks]] — "Qwen 3.6-flash by 2.0"
- [[Source Notes/notes-on-claw-swe-bench-a-benchmark-for-evaluating-openclaw-style-agent-harnesses-on-coding-tasks|Notes on: Claw-SWE-Bench: A Benchmark for Evaluating OpenClaw-style Agent Harnesses on Coding Tasks]] — "Qwen 3.6-flash 62.8%"
- [[Source Notes/notes-on-rh-detect-a-unified-benchmark-for-reward-hacking-detection|Notes on: RH-Detect: A Unified Benchmark for Reward Hacking Detection]] — "Qwen 3.5 Flash (pooled AUROC 0.962, FPR 0.035, accuracy 0.931)"
- [[Evergreen Notes/source-stratified-validation-exposes-the-false-positive-gap-in-reward-hacking-monitors|Source-stratified validation exposes the false-positive gap in reward-hacking monitors]] — "Qwen 3.5 Flash and Gemini 3.1 Flash Lite reach 0.96 pooled AUROC"

## Relations

- contrasts with [[Entities/Tool/gpt-5-nano|GPT-5 Nano]] — "Qwen 3.5 Flash and Gemini 3.1 Flash Lite lead with pooled AUROC near 0.96, while GPT-5 Nano lags at 0.817" ([[Source Notes/notes-on-rh-detect-a-unified-benchmark-for-reward-hacking-detection|Notes on: RH-Detect: A Unified Benchmark for Reward Hacking Detection]])
- evaluated on [[Entities/Dataset/rh-detect|RH-Detect]] — "RH-Detect shows that even a strong pooled score hides wide variation: Qwen 3.5 Flash and Gemini 3.1 Flash Lite reach 0.96 pooled AUROC" ([[Evergreen Notes/source-stratified-validation-exposes-the-false-positive-gap-in-reward-hacking-monitors|Source-stratified validation exposes the false-positive gap in reward-hacking monitors]])
- improves on [[Entities/Tool/gpt-5-nano|GPT-5 Nano]] — "Qwen 3.5 Flash and Gemini 3.1 Flash Lite reach 0.96 pooled AUROC with false-positive rates of 3.5% and 2.2%, while GPT-5 Nano trails at 0.817" ([[Evergreen Notes/source-stratified-validation-exposes-the-false-positive-gap-in-reward-hacking-monitors|Source-stratified validation exposes the false-positive gap in reward-hacking monitors]])
- measured by [[Entities/Metric/auroc|AUROC]] — "Qwen 3.5 Flash (pooled AUROC 0.962, FPR 0.035, accuracy 0.931)" ([[Source Notes/notes-on-rh-detect-a-unified-benchmark-for-reward-hacking-detection|Notes on: RH-Detect: A Unified Benchmark for Reward Hacking Detection]])
- measured by [[Entities/Metric/auroc|AUROC]] — "Qwen 3.5 Flash and Gemini 3.1 Flash Lite reach 0.96 pooled AUROC" ([[Evergreen Notes/source-stratified-validation-exposes-the-false-positive-gap-in-reward-hacking-monitors|Source-stratified validation exposes the false-positive gap in reward-hacking monitors]])
- measured by [[Entities/Concept/pass-1|pass@1]] — "Pass@1 for every model tested (Opus 4.7 by 8.0 points, Kimi 2.6 by 5.0, Qwen 3.6-flash by 2.0)" ([[Evergreen Notes/future-commit-leakage-hides-reference-fixes-inside-coding-agent-benchmarks|Future-commit leakage hides reference fixes inside coding-agent benchmarks]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
