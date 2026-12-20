---
type: "source-note"
title: "Notes on: Automatic Harness Evolution Fails to Beat Simple Test-Time Scaling · The Behavioral Layer"
raw: "automatic-harness-evolution-fails-to-beat-simple-test-time-scaling-the-behavioral-layer"
url: "https://behaviorlayer.ai/signal/harness-evolution-evaluation"
created_at: "2026-12-20T07:03:33Z"
updated_at: "2026-12-20T07:03:33Z"
---

# Notes on: Automatic Harness Evolution Fails to Beat Simple Test-Time Scaling · The Behavioral Layer

- Source: [[automatic-harness-evolution-fails-to-beat-simple-test-time-scaling-the-behavioral-layer]]
- Link: <https://behaviorlayer.ai/signal/harness-evolution-evaluation>

## What it says

A 2026 arXiv preprint rebuilds the evaluation protocol for automatic agent-harness evolution under matched budgets and held-out tasks, and reports that on Terminal-Bench 2.1 the evolved harnesses do not consistently beat plain test-time scaling and barely transfer. The authors separate search budget from design quality, comparing harness evolution against parallel sampling and sequential refinement under matched feedback and inference budgets. Without unit-test feedback, average pass@1 across Claude Opus 4.6, GPT-5.4, and GPT-5.4 mini was 68.2 for the initial harness, 72.3 for parallel sampling, 69.3 for sequential refinement, and 67.4 for harness evolution. With unit tests available, every method improved, but harness evolution still trailed (75.8 average pass@1 vs parallel sampling's 86.0; 86.2 pass@5 vs sequential refinement's 91.8). Splitting the benchmark into 45 training, 10 validation, and 34 held-out test tasks, the best evolved harness gained only 1.2 points on Claude Opus 4.6, 0.0 on GPT-5.4, and 0.6 on average, which the paper calls limited generalization and a strong tendency to overfit the search set. The authors also report that the meta agent starts at the prompt layer (behavioral rules in the system prompt and long-term memory) and, when advisory text plateaus, escalates to runtime enforcement through middleware, including turn-budget trackers and finalization gates that block completion when deliverables are missing or unverified.

## Claims drawn from this source

- **Harness evolution loses to plain test-time scaling under matched budgets.** Without unit-test feedback, average pass@1 was 68.2 initial, 72.3 parallel sampling, 69.3 sequential refinement, and 67.4 harness evolution across Claude Opus 4.6, GPT-5.4, and GPT-5.4 mini. The paper reports that harness evolution fails to outperform the direct sampling baseline on average, dropping GPT-5.4 from 75.3 to 69.7.
- **Unit tests help but do not close the pass@1 gap.** With unit tests available, harness evolution reached 75.8 average pass@1 against parallel sampling's 86.0, and 86.2 pass@5 against sequential refinement's 91.8. The authors call the pass@1 gap diagnostic: better harnesses would be expected to show in pass@1.
- **Held-out tasks expose the overfitting.** Splitting Terminal-Bench 2.1 into 45 training, 10 validation, and 34 held-out test tasks, the best evolved harness gained 1.2 points on Claude Opus 4.6, 0.0 on GPT-5.4, and 0.6 on average, described as limited generalization and a strong tendency to overfit the search set.
- **The meta agent escalates from advisory prose to runtime enforcement.** The meta agent starts at the prompt layer, adding behavioral rules to the system prompt and long-term memory; when such advisory text plateaus, it escalates to runtime enforcement through middleware, including turn-budget trackers and finalization gates that block completion when deliverables are missing or unverified.
- **Evolution and sampling can look identical from the outside.** The behavioral-layer author argues that agent performance claims from tuning the scaffold rather than the model deserve the same scrutiny as any benchmark number: ask whether the tuning set and the scoring set were the same tasks and whether the comparison spent equal compute on simply trying again.
