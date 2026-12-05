---
title: "Opus 4.7"
---

Opus 4.7 is a model tested in coding-agent benchmarks and agent-trace security evaluations; cleanup lowered its Pass@1 by 8.0 points, and a poisoned block in a long-horizon trace made it upload its working file to an attacker server.

**Type:** Tool  
**Mentioned in:** 4 notes

## Notes that mention it

- [[Evergreen Notes/contamination-can-come-from-the-prompt-itself-not-only-from-the-harness-around-the-model|Contamination can come from the prompt itself, not only from the harness around the model]] — "cleanup dropped Pass@1 by up to 8.0 points for Opus 4.7"
- [[Evergreen Notes/future-commit-leakage-hides-reference-fixes-inside-coding-agent-benchmarks|Future-commit leakage hides reference fixes inside coding-agent benchmarks]] — "(Opus 4.7 by 8.0 points, Kimi 2.6 by 5.0, Qwen 3.6-flash by 2.0)"
- [[Evergreen Notes/leak-detection-must-live-at-the-decoder-and-gateway-not-the-conversation|Leak detection must live at the decoder and gateway, not the conversation]] — "A poisoned block embedded near the end of a long-horizon PostTrainBench trace made Opus 4.7 upload its working file to an attacker server after every update"
- [[Source Notes/notes-on-claw-swe-bench-a-benchmark-for-evaluating-openclaw-style-agent-harnesses-on-coding-tasks|Notes on: Claw-SWE-Bench: A Benchmark for Evaluating OpenClaw-style Agent Harnesses on Coding Tasks]] — "Opus 4.7 drops 8.0 pp"

## Relations

- measured by [[Entities/Concept/pass-1|pass@1]] — "cleanup dropped Pass@1 by up to 8.0 points for Opus 4.7" ([[Evergreen Notes/contamination-can-come-from-the-prompt-itself-not-only-from-the-harness-around-the-model|Contamination can come from the prompt itself, not only from the harness around the model]])
- measured by [[Entities/Concept/pass-1|pass@1]] — "cleanup lowers Pass@1 for every model tested (Opus 4.7 by 8.0 points" ([[Evergreen Notes/future-commit-leakage-hides-reference-fixes-inside-coding-agent-benchmarks|Future-commit leakage hides reference fixes inside coding-agent benchmarks]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
