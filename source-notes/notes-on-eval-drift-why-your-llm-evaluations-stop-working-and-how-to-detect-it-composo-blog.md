---
type: "source-note"
title: "Notes on: Eval Drift: Why Your LLM Evaluations Stop Working (And How to Detect It) | Composo Blog"
raw: "eval-drift-why-your-llm-evaluations-stop-working-and-how-to-detect-it-composo-blog"
url: "https://www.composo.ai/post/eval-drift/"
created_at: "2026-12-02T02:01:44Z"
updated_at: "2026-12-02T02:01:44Z"
---

# Notes on: Eval Drift: Why Your LLM Evaluations Stop Working (And How to Detect It) | Composo Blog

- Source: [[eval-drift-why-your-llm-evaluations-stop-working-and-how-to-detect-it-composo-blog]]
- Link: <https://www.composo.ai/post/eval-drift/>

## What it says

The post argues that production LLM evaluations silently drift out of sync with reality as generator models, product surface, and traffic distribution change, and that the fix is to track evaluator accuracy against a held-out golden set, monitor variance, absorb human corrections back into calibration, and re-run failure taxonomy quarterly.

## Claims drawn from this source

- **Evaluation drift is silent decoupling of the eval from reality.** The eval keeps running and emits scores, but the scores no longer track actual quality of the AI.
- **Three drift causes: generator, product surface, and distribution.** Generator model drift (failures manifest differently after a swap), product surface drift (new features and expanded use cases), and distribution drift (changed customer behavior and question types).
- **LLM evaluations drift more than traditional ML evaluations.** Natural-language criteria are interpretation-heavy and depend on which foundation model runs the evaluation, which model produced the output, the exact criterion wording, and the training distribution.
- **Five detection signals for drift.** Pass rate moving without product change, pass rate static despite product changes, production incidents the eval missed, evaluator variance increasing (same output scored 0.6, 0.8, 0.5), and the eval stopping firing entirely (a criterion catching 3% now catching 0.1%).
- **Re-calibrate on every model swap.** Re-run the evaluation against a golden set of domain-expert-labelled examples; if scores shift meaningfully, re-tune. A 30-minute recalibration run catches most drift introduced by model changes.
- **Keep a golden evaluation set that predates the current models.** Maintain hand-labelled examples covering important failure modes, run it through each new model and evaluation version, and track accuracy on it over time; a drop means drift regardless of the live pass rate.
- **Absorb corrections back into calibration.** Human reviewer corrections ('the eval said this was fine, it was not fine') go back into the calibration set so the evaluator learns from them; evaluation quality at month 18 should exceed month 3.
- **Re-run the failure taxonomy quarterly.** Pull a fresh sample of production traces every three months, re-surface the current failure taxonomy, and add new failure modes as evaluation criteria.
