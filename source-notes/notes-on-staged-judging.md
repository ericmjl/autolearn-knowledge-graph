---
type: "source-note"
title: "Notes on: Staged Judging"
raw: "staged-judging"
url: "https://frutik.github.io/awesome-search/Concepts/Staged-Judging"
created_at: "2026-12-22T05:03:22Z"
updated_at: "2026-12-22T05:03:22Z"
---

# Notes on: Staged Judging

- Source: [[staged-judging]]
- Link: <https://frutik.github.io/awesome-search/Concepts/Staged-Judging>

## What it says

Staged judging applies cascade architecture to relevance evaluation rather than retrieval: behavioral signals prune the easy majority of pairs, cheap judges score the survivors, only disagreement or low confidence escalates to an expensive LLM judge, and LLM judgments are distilled back into the cheap stage. The page draws on Jaehun Jung, Faeze Brahman, and Yejin Choi's Trust or Escalate (ICLR 2025), which makes the escalation step a method with a stated guarantee: the user sets an allowed disagreement rate alpha, thresholds are chosen on a small human-labeled calibration set with exact binomial bounds, and covered cases agree with human majority at at least 1 - alpha. It also reports a Jev-to-domain study (GEPA) where the optimized prompt was better on F1 (69.1% to 79.7%) yet defers two more true positives, and caveats that cheap-stage agreement is not correctness, correlated errors pass through, and each stage needs its own calibration.

## Claims drawn from this source

- **Staged judging applies cascade architecture to relevance evaluation, not retrieval.** Cheap first-stage judges resolve the large, easy majority of query-document pairs; only pairs where the cheap judges disagree or express low confidence escalate to an expensive LLM as Judge. It is the same economic logic as Multi-Stage Ranking pointed at the evaluation pipeline.
- **Full-scale frontier judging does not scale, and sampling fails for coverage-needing tasks.** At web or large e-commerce volumes, running a frontier model over every pair is economically impossible. Sampling a few thousand pairs tracks aggregate quality but fails for full-catalogue hard-negative mining or per-query regression detection.
- **The cascade: prune first, judge cheap next, escalate disagreement, distill the result.** Behavioral signals remove the overwhelming majority of the problem space before any model runs; quantized bi-encoder models score the survivors at CPU speed; only split or uncertain pairs go to the LLM; LLM judgments become training data for a distilled student model. The headline pruning figures (~93% pruned, 75-85% auto-settled) come from a single deployment and are unreplicated.
- **Trust or Escalate turns escalation into a method with a provable guarantee.** Jaehun Jung, Faeze Brahman, and Yejin Choi (ICLR 2025): a judge gives a verdict only when confidence clears a threshold and abstains otherwise; the user sets the allowed disagreement rate alpha; thresholds are set on a small human-labelled calibration set by testing candidate cutoffs against an exact binomial bound, so covered cases agree with human majority at at least 1 - alpha with a chosen probability.
- **The cascade guarantee holds across the chain, and Simulated Annotators fix over-confidence.** Mistral-7B judges first, then GPT-3.5, then GPT-4, each with its own threshold; a case moves up only when the current judge is not confident. On ChatArena it guaranteed over 80% human agreement at 79.1% coverage, with 88.1% of covered cases settled by Mistral-7B or GPT-3.5. Simulated Annotators prompts the judge several times with examples from different real annotators and uses their agreement as confidence; for GPT-4 it halved expected calibration error and made weaker judges' confidence about as reliable as GPT-4's.
- **Escalation rate is no longer a free knob: the user fixes the quality level and the rate follows.** The ICLR 2025 method sharpens the caveat that each stage needs its own calibration, and the escalation rate is no longer a knob traded against quality. The user fixes the quality level, and the rate follows from it.
- **The Jev GEPA study shows the band table matters more than the F1 headline.** On literature screening, the optimized prompt improved F1 from 69.1% to 79.7% but deferred two more true positives; whether 28 fewer items to read is worth those two is a policy question the metric table cannot answer. With 21 validation positives, deferring one clears a 95% retention target and deferring two fails it; the optimized prompt retained 90.2% on the held-out split.
- **Cheap-stage agreement is not correctness and the cascade inherits judge bias.** Two weak judges can be confidently wrong together, especially when they share a base model or training corpus; correlated errors pass through the cascade unchallenged, and a distilled student can reproduce a teacher's systematic errors as faithfully as its correct calls. Each stage needs its own calibration: calibrate the expensive judge against people, then use that calibrated judge as the reference for the cheap one.
