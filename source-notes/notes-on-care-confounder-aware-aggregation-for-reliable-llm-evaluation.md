---
type: "source-note"
title: "Notes on: CARE: Confounder-Aware Aggregation for Reliable LLM Evaluation"
raw: "care-confounder-aware-aggregation-for-reliable-llm-evaluation"
url: "https://arxiv.org/abs/2603.00039"
created_at: "2026-12-27T23:02:18Z"
updated_at: "2026-12-27T23:02:18Z"
---

# Notes on: CARE: Confounder-Aware Aggregation for Reliable LLM Evaluation

- Source: [[care-confounder-aware-aggregation-for-reliable-llm-evaluation]]
- Link: <https://arxiv.org/abs/2603.00039>

## What it says

The arXiv abstract of the CARE paper (Zhao, Shin, Huang, Namburi, Sala, 2026) argues that LLM-as-a-judge ensembles assume independent judge errors, while in practice judges carry correlated errors from shared latent confounders such as verbosity, stylistic preferences, and training artifacts. CARE models judge scores as arising from a latent true-quality signal plus shared confounding factors, separating quality from confounders without ground-truth labels, and it quantifies the systematic bias from omitting confounding latent factors. Across 12 public benchmarks spanning continuous scoring, binary classification, and pairwise preference settings, it reduces aggregation error by up to 26.8%. The capture holds only the abstract page, not the full paper body.

## Claims drawn from this source

- **Standard ensemble aggregation assumes independent judge errors.** Majority vote and averaging implicitly treat judges as providing independent estimates of true quality, but in practice judges exhibit correlated errors.
- **Correlated errors come from shared latent confounders.** Shared latent confounders such as verbosity, stylistic preferences, and training artifacts cause standard aggregation rules to provide little gain or even amplify systematic mistakes.
- **CARE separates quality from confounders without labels.** CARE explicitly models judge scores as arising from both a latent true-quality signal and shared confounding factors, rather than heuristically re-weighting judges.
- **Confounder omission inflates systematic bias.** The framework quantifies the systematic bias incurred when aggregation models omit confounding latent factors, and provides theoretical guarantees for identifiability and finite-sample recovery under shared confounders.
- **CARE reduces aggregation error across 12 benchmarks.** Across 12 public benchmarks spanning continuous scoring, binary classification, and pairwise preference settings, CARE improves aggregation accuracy, reducing error by up to 26.8%.
