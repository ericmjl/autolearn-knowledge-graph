---
type: "source-note"
title: "Notes on: Harness-Delta Attribution: Dissecting Gains From Harness Evolution"
raw: "harness-delta-attribution-dissecting-gains-from-harness-evolution"
url: "https://www.alphaxiv.org/abs/2610.22466"
created_at: "2026-12-22T09:07:29Z"
updated_at: "2026-12-22T09:07:29Z"
---

# Notes on: Harness-Delta Attribution: Dissecting Gains From Harness Evolution

- Source: [[harness-delta-attribution-dissecting-gains-from-harness-evolution]]
- Link: <https://www.alphaxiv.org/abs/2610.22466>

## What it says

Harness evolution optimizes the prompts, tools, skills, memory, and orchestration code around a fixed-weight model against a search set, but the score gain it reports does not say why the harness improved. The authors introduce Harness-Delta Attribution (HDA), which decomposes the observed gain into artifact-driven overfitting, test-time scaling, and a residual that bounds generalizable improvement. Across 21 settings with statistically significant search-set gains, overfitting accounts for an average of 54% of the gain and test-time scaling for 14%, and the two combined exceed half the gain in 14 settings. Held-out gains are smaller than search-set gains in 13 of 15 settings excluding ALFWorld, and in 4 of 16 settings the evolved harness scores below baseline on the held-out set; validation-based selection helps in only 10 of 16 settings. Overfitting dominates ALFWorld and LiveMath, test-time scaling dominates CREATE, and SWE-bench Verified shows the largest residuals.

## Claims drawn from this source

- **HDA decomposes the gain into overfitting, test-time scaling, and a residual.** The procedure evaluates a compute-matched baseline that recovers the test-time-scaling share T and a neutralized evolved harness that removes detected benchmark-specific shortcuts, where the score drop is the overfitting share O, and the remaining gap between neutralized evolved and compute-matched baseline is the residual G.
- **Overfitting and test-time scaling explain most of the search-set gain.** Across 21 settings with statistically significant search-set gains, overfitting and test-time scaling account for 54% and 14% of the gain on average, and their combined share exceeds 50% in 14 settings.
- **The attribution varies by benchmark.** Overfitting dominates ALFWorld and LiveMath, test-time scaling dominates CREATE, and SWE-bench Verified shows the clearest residual gain.
- **Held-out gains are smaller than search-set gains.** Excluding ALFWorld, held-out gain was smaller than search-set gain in 13 of 15 settings and under half of it in eight; in four settings the evolved harness scored below baseline on the held-out set.
- **Validation-based selection is insufficient protection against overfitting.** Validation-based selection, tried in 16 Meta-Harness settings, raised held-out scores in 10 and lowered them in six, and in 14 of 16 the validation-selected harness's held-out gain stayed below the search-selected harness's search gain.
- **ALFWorld held-out success can mislead.** ALFWorld's held-out gains can sit close to its search gains, yet HDA attributes 89% of its average harness-evolution gain to overfitting; one Meta-Harness run on Qwen3.5-0.8B used object-location priors and fixed task recipes, made no LLM calls, and reached 100% search-set success.
- **HDA bounds are conservative by construction.** A paired bootstrap significance test excludes gains that are within noise, human reviewers approve the compute-matching and neutralization procedures, O is a lower bound on overfitting because hidden or entangled shortcuts may survive neutralization, and G is an upper bound on generalizable improvement, not evidence of transfer.
- **Attribution should pair with held-out evaluation.** The authors recommend pairing attribution with held-out evaluation and using benchmarks with fewer exploitable artifacts and meaningful distribution shifts.
