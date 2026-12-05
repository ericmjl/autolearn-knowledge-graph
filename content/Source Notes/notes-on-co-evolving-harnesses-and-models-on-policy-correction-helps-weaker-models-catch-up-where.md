---
type: "source-note"
title: "Notes on: Co-Evolving Harnesses and Models: On-Policy Correction Helps Weaker Models Catch Up Where Imitation Fails"
raw: "co-evolving-harnesses-and-models-on-policy-correction-helps-weaker-models-catch-up-where"
url: "https://arxiv.org/html/2609.09134v1"
created_at: "2026-11-28T17:02:04Z"
updated_at: "2026-11-28T17:02:04Z"
created: "2026-11-28T17:02:04Z"
date: "2026-11-28"
---
- Archived full text: [[co-evolving-harnesses-and-models-on-policy-correction-helps-weaker-models-catch-up-where|Full archived text, with credits]]
- Link: <https://arxiv.org/html/2609.09134v1>

## What it says

The paper asks how harness evolution and lightweight model fine-tuning should combine for domain-specific adaptation. Evolved harnesses transfer upward: a stronger expert placed in a harness evolved for a weaker model uses it well. But fine-tuning the weaker model on the expert's full trajectories regresses it on all seven tasks (down 4 to 30 points), because imitation transfers the expert's planning style without the competence to execute it, breaking the fit with a harness tuned to the model's native cadence. On-policy expert correction, where a self-directed MLE agent localizes the failing turn in the weaker model's own rollouts and the expert rewrites only that turn, preserves the planning fit and adds further gains (+1.7 points mean), and stacks safely into an iterative harness-model co-evolution loop.

## Claims drawn from this source

- **Harness evolution lifts the weaker model from 29.2% to 78.0% mean test success.** Evolving the harness with the weaker Qwen model raises mean test success across seven enterprise tasks from 29.2% under the base harness to 78.0% under the evolved harness, a gain of 48.8 points.
- **An evolved harness transfers upward to a stronger expert.** Gemini-3.1-pro-preview, evolved for the weak Qwen, improves under the evolved harness from 84.4% to 93.6% (+9.2), triggering 93.6 to 100% of the evolved edits, including the domain-computation recipe at 94.2%.
- **Imitating the expert's full trajectories regresses the weaker model on every task.** LoRA-SFT on the expert's successful trajectories under the evolved harness lowers Qwen's mean test success from 78.0% to 63.1%, a regression of 4.2 to 29.9 points across the seven tasks; the same recipe helps under the baseline harness (+6.3), isolating the interaction to the evolved harness.
- **The regression is planning-style drift, not lost knowledge or lost scaffold usage.** After imitation, the fine-tuned model triggers almost every harness edit and raises its use of the domain-computation recipe from 30.8% to 76.1%, yet planning failures jump from 1.1% to 14.6% of failures while implicit-knowledge failures stay flat (46.2% to 44.5%).
- **The regression persists for a second model family.** Gemma-4-26b-a4b-it rises from 46.7% to 55.6% on the evolved Webarena harness and transfers upward to the expert (71.1% to 81.1%), yet imitating the expert regresses it to 41.1%, 14.5 points below its evolved-harness baseline.
- **On-policy expert correction preserves the planning fit and adds further gains.** An MLE agent localizes the failing turn in each weaker-model rollout and the expert rewrites only that turn; LoRA-SFT on these minimally edited trajectories raises mean test success from 78.0% to 79.7% (+1.7), planning failures stay at the 1.1% floor (1.8%), and the knowledge bucket falls from 46.2% to 43.2%.
- **The planning-collapse failure is concrete and visible in rollouts.** On the payroll-audit task, the fine-tuned model produces the correct department aggregates but re-issues the verify step 29 times, re-reads the prompt about 20 times, accumulates tool errors, and never emits a finish across 78 steps, scoring 0.

## Entities mentioned

- [[Entities/Concept/harness-evolution|harness evolution]] (Concept)
- [[Entities/Concept/imitation|Imitation]] (Concept)
- [[Entities/Concept/on-policy-expert-correction|on-policy expert correction]] (Concept)
- [[Entities/Concept/planning-style-drift|planning-style drift]] (Concept)
- [[Entities/Method/lora-sft|LoRA-SFT]] (Method)
- [[Entities/Method/mle-agent|MLE agent]] (Method)
- [[Entities/Tool/gemini-3-pro-preview|Gemini-3-Pro-Preview]] (Tool)
- [[Entities/Tool/gemma-4-26b-a4b-it|Gemma-4-26b-a4b-it]] (Tool)
- [[Entities/Tool/qwen|Qwen]] (Tool)
- [[Entities/Dataset/webarena|Webarena]] (Dataset)
- [[Entities/Metric/mean-test-success|mean test success]] (Metric)
- [[Entities/Paper/co-evolving-harnesses-and-models|Co-Evolving Harnesses and Models]] (Paper)
