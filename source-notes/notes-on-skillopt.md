---
type: "source-note"
title: "Notes on: SkillOpt"
raw: "skillopt"
url: "https://microsoft.github.io/SkillOpt/"
created_at: "2026-12-16T23:03:37Z"
updated_at: "2026-12-16T23:03:37Z"
---

# Notes on: SkillOpt

- Source: [[skillopt]]
- Link: <https://microsoft.github.io/SkillOpt/>

## What it says

SkillOpt treats a compact natural-language skill document as the trainable state of a frozen language agent. It rolls out the frozen target model on scored batches, asks an optimizer model to reflect on successes and failures, applies bounded add/delete/replace edits under a textual learning-rate budget, and accepts a candidate skill only when held-out selection improves. The result exports as a single best_skill.md file that transfers across models and harnesses, improving GPT and Qwen targets by 9 to 24 points on average across several benchmarks.

## Claims drawn from this source

- **The skill document is the trainable state, not the weights.** SkillOpt makes the skill document itself the optimization target: the target model, backend, and harness stay fixed while the procedure that guides evidence gathering, tool use, verification, and output formatting evolves.
- **Rollout, reflection, bounded edit, and held-out selection mirror a training loop.** Rollout batches act like a forward pass, reflection acts like a language-level backward pass, and a textual learning rate bounds how far the skill can move. Rejected edits become negative feedback, and slow update plus an optimizer-side meta skill give longer-horizon memory.
- **Held-out selection is a gate, not a post-hoc report.** A candidate skill is kept only if it improves held-out selection performance; this turns reflection into propose-and-test optimization rather than unconditional self-editing. In the ALFWorld run (frozen GPT-5.4-mini targeted, GPT-5.5 as optimizer), the edited skill improved the final ALFWorld test hard score from 70.9% to 85.8%.
- **Ablations show each guardrail component carries its weight.** Learning-rate gating alone moves SearchQA from 84.6 to 87.1; the rejected-edit buffer adds gains (85.5 to 87.1 SearchQA); update memory with meta skill and slow update matters most for spreadsheets (55.0 without vs 77.5 with).
- **The exported skill transfers as a single file.** The final artifact is one best_skill.md consumed by the target model with no optimizer memory. Cross-model transfer gave +15.2 (GPT-5.4 LiveMath skill on GPT-5.4-nano), cross-harness transfer gave +31.8 (Codex-trained SpreadsheetBench skill in Claude Code), and self-optimization gave +10.4.
- **GPT and Qwen targets average +9 to +24 points.** Reported held-out test gains over no-skill execution: GPT-5.5 direct chat +23.5 average (SearchQA +9.6, Sheet +38.9, Office +39.0, DocVQA +12.4, LiveMath +29.3, ALFWorld +11.9); GPT-5.4-mini +12.7; Qwen3.6-35B-A3B +9.1.
