---
type: "source-note"
title: "Notes on: Models Recall What They Violate: Constraint Adherence in Multi-Turn LLM Ideation"
raw: "models-recall-what-they-violate-constraint-adherence-in-multi-turn-llm-ideation"
url: "https://arxiv.org/html/2604.28031v1"
created_at: "2026-12-24T04:03:25Z"
updated_at: "2026-12-24T04:03:25Z"
---

# Notes on: Models Recall What They Violate: Constraint Adherence in Multi-Turn LLM Ideation

- Source: [[models-recall-what-they-violate-constraint-adherence-in-multi-turn-llm-ideation]]
- Link: <https://arxiv.org/html/2604.28031v1>

## What it says

DriftBench measures constraint adherence in multi-turn LLM-assisted scientific ideation across 2,146 scored runs on seven models from five providers, 38 research briefs in 24 scientific domains. Iterative pressure inflates complexity in all seven models while adherence drops, and models can restate constraints they simultaneously violate. Neither checkpoints nor automated monitoring close the recall-adherence dissociation, and the LLM judge under-detects violations relative to human raters.

## Claims drawn from this source

- **Models restate constraints they violate.** A restatement probe shows six of seven models at 100% recall and Gemini Pro at 81% (97.3% across all models), yet Sonnet 4.6 hits 99% knows-but-violates, Llama-3.3-70B 93%, Gemini Flash 76%, Qwen3-235B 55%. Five of seven models exceed 50% KBV; GPT-5.4 stays at 8%.
- **Complexity inflation appears in every benchmarked model.** Pressure prompts grow proposals from a mean of 9.7 structural elements (single-shot) to 14.6 (pressure), a 50% increase. Length alone explains 37% of complexity variance (R2=0.366); adding condition adds 27 points (R2=0.636) and model identity a further 21 (R2=0.842).
- **Drift emerges early and checkpoints barely close it.** 74% of drift cases show first violations by turn 2. Checkpointing reduces KBV for Qwen (55% to 36%) and Sonnet (99% to 87%) but barely moves Llama (93% to 92%); complexity persists across all models.
- **Automated constraint monitoring does not close the dissociation.** A two-model setup (GPT-5.4-mini checking each constraint after every turn) leaves Sonnet at 97% KBV and Llama at 89%, with only marginal adherence gains and persisting complexity inflation.
- **The LLM judge under-detects violations.** Human raters (3 per set, blind) identified 34 constraint violations where the judge found only 7: specificity 97% but sensitivity 15%, so reported adherence scores are conservative. Constraint adherence drops from 3.70 (single-shot) to 2.59 (pressure) under human scoring, nearly three times the judge's -0.40 delta.
- **Findings are robust to temperature and pressure type.** Gemini Flash KBV rises from 76% at temperature 1.0 to 83% at 0.7. Under rigor pressure, Sonnet 4.6 shows 95% KBV (vs 99% novelty), Gemini Flash 50% (vs 76%), GPT-5.4 18% (vs 8%).
- **Surface fidelity gap widens with drift.** Llama-3.3-70B has the largest gap (+0.80), sounding on-task while failing constraints; Sonnet 4.6 shows +0.18, and after checkpointing its gap widens to +0.51 as fidelity recovers more than adherence.
