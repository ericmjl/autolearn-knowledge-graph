---
type: "source-note"
title: "Notes on: TASR: Training-Free Adaptive Stopping for Iterative Retrieval"
raw: "tasr-training-free-adaptive-stopping-for-iterative-retrieval"
url: "https://arxiv.org/html/2606.13814"
created_at: "2026-12-05T23:02:00Z"
updated_at: "2026-12-05T23:02:00Z"
created: "2026-12-05T23:02:00Z"
date: "2026-12-05"
---
- Archived full text: [[tasr-training-free-adaptive-stopping-for-iterative-retrieval|Full archived text, with credits]]
- Link: <https://arxiv.org/html/2606.13814>

## What it says

TASR proposes a training-free stopping rule for iterative retrieval-augmented generation agents, which often keep retrieving after the model has converged and waste calls. The rule is a one-line predicate: stop at the first round where the model repeats its previous-round normalized answer and the isotonically calibrated logit margin exceeds 0.25. No learned classifier, value head, or policy is trained. The only fitted component is a per-round isotonic calibrator estimated once on a 100-question tune split and then frozen; the threshold is fixed across all 32 configurations evaluated.

## Claims drawn from this source

- **Two-term predicate stops the loop.** TASR (the rule AS_m25) fires at the first round where the round answer, normalized by the standard HotpotQA scoring procedure, equals the previous round's answer and the calibrated logit margin exceeds 0.25. It cannot fire at round 1, so the minimum cost is two LLM calls per question.
- **Verbalized confidence collapses on RLHF-tuned models.** Under the canonical prompt, 96.5% of verbalized 1-5 confidence values equal 5 (entropy 0.182 nats), while the continuous logit margin at the answer-commitment token achieves 2.75 nats of class-conditional separation, about 40x better than the 0.07 nats for self-reported confidence.
- **Calibration must be per-round.** P(EM=1 | conf=5) rises from 0.442 at round 1 to 0.643 at round 5 on the Qwen tune split, a 20-percentage-point swing from evidence growth, so a single global calibrator would average away round-dependent meaning.
- **TASR beats fixed budgets at matched cost.** On the distractor grid, TASR reaches 57.40 F1 at 3.13 calls, exceeding fixed-k=3 by +3.42 F1 at +0.13 calls and retaining 94.8% of fixed-k=5's macro F1 at 62.6% of its calls.
- **Tune-time signal selection is misleading.** Answer stability has the highest evaluation Cohen's d (0.481) and strengthens from tune to eval (+0.086), while a two-pass entailment judge that looks strong on tune (0.434) collapses on evaluation (0.183).
- **OR-combining signals fires too eagerly.** An OR of individually-tuned signals each firing on roughly 50% of rounds fires on ~75%, halting before evidence accumulates; conjoining further signals collapses to the single strongest constraint. Across 381 enumerated rules, no combination Pareto-dominates the two-term AND-gate.
- **Standard calibration metrics point at the wrong calibrator.** Global isotonic wins Brier (0.192 vs 0.195) but loses rule F1 by 1.1, while Platt scaling loses Brier (0.197) yet wins rule F1 by 0.41 on 12 of 18 cells; downstream rule metrics should select the calibrator, not Brier.

## Entities mentioned

- [[Entities/Concept/logit-margin|logit margin]] (Concept)
- [[Entities/Concept/verbalized-confidence|Verbalized confidence]] (Concept)
- [[Entities/Method/isotonic|isotonic]] (Method)
- [[Entities/Method/platt-scaling|Platt scaling]] (Method)
- [[Entities/Method/two-pass-entailment-judge|two-pass entailment judge]] (Method)
- [[Entities/Dataset/hotpotqa|HotpotQA]] (Dataset)
- [[Entities/Metric/brier|Brier]] (Metric)
- [[Entities/Metric/cohen-s-d|Cohen's d]] (Metric)
- [[Entities/Metric/f1|F1]] (Metric)
- [[Entities/Paper/tasr|TASR]] (Paper)
