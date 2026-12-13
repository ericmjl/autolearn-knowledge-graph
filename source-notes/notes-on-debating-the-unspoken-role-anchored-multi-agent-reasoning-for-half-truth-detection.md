---
type: "source-note"
title: "Notes on: Debating the Unspoken: Role-Anchored Multi-Agent Reasoning for Half-Truth Detection"
raw: "debating-the-unspoken-role-anchored-multi-agent-reasoning-for-half-truth-detection"
url: "https://arxiv.org/html/2604.19005"
created_at: "2026-12-13T04:04:55Z"
updated_at: "2026-12-13T04:04:55Z"
---

# Notes on: Debating the Unspoken: Role-Anchored Multi-Agent Reasoning for Half-Truth Detection

- Source: [[debating-the-unspoken-role-anchored-multi-agent-reasoning-for-half-truth-detection]]
- Link: <https://arxiv.org/html/2604.19005>

## What it says

The authors introduce RADAR, a role-anchored multi-agent debate framework for omission-aware fact verification under realistic, noisy retrieval. A Politician agent and a Scientist agent debate adversarially over a shared retrieved evidence pool, moderated by a neutral Judge, with no predefined pro/con stances for the debaters. An adaptive dual-threshold early termination controller lets the debate stop once the stop margin and verdict confidence are both high enough. Across PolitiFact-Hidden and AVeriTeC, RADAR beats single-agent and multi-agent baselines, with the largest gains on half-true claims, and it adds roughly 19 accuracy points and 12 macro-F1 points over its single-agent twin under retrieved evidence.

## Claims drawn from this source

- **RADAR replaces position-based pro/con debate with complementary expert roles.** A Politician agent frames the claim through public-interest and policy-communication considerations while a Scientist agent probes for missing, weak, or selectively presented context; neither role carries a predefined stance, and expertise-based pairing beats position-based pairing under noisy retrieval (62.3 vs 56.4 macro-F1).
- **All debating agents reason over the same evidence pool.** The same incomplete evidence pool E is provided to all agents as a common factual basis, so differences in their conclusions arise from reasoning rather than information asymmetry; arguments must be justified with retrieved evidence.
- **A dual-threshold early stop controller balances depth against cost.** The Judge computes a stop margin and a verdict confidence after each round; debate terminates only when the stop margin reaches the stop threshold and the verdict confidence reaches the confidence threshold. On LLaMA3-8B-Instruct this cut average token usage by about 15% while roughly matching the fixed three-round variant (77.3 vs 77.2 accuracy, 63.2 vs 62.3 macro-F1).
- **Debate gains are largest under noisy retrieval.** Under retrieved evidence RADAR multi-agent reaches 77.7 accuracy and 63.3 macro-F1, a +19.3 accuracy and +12.3 macro-F1 gain over its single-agent twin, with half-true F1 up 15 and false F1 up 17.4; under gold evidence the gain is +14.9 accuracy and +8.4 macro-F1 (83.6 accuracy, 70.8 macro-F1).
- **The gains generalize across backbones and datasets.** GPT-4o-mini, LLaMA3-8B-Instruct, and Qwen2.5-7B-Instruct all show stable gains over baselines and over the single-agent variant; on AVeriTeC with only the output label set adapted, RADAR multi-agent reaches 77.8 accuracy and 57.7 macro-F1, beating FIRE and D2D on all four classes.
- **Two debaters beat more.** Across a 150-example sample with a fixed LLaMA3-8B-Instruct backbone, performance peaks with two debaters (64.0 accuracy, 62.8 macro-F1); adding a third drops true F1 to 30.0. Performance also improves from one to three rounds but declines at four.
- **Retrieval depth and gold-evidence recall are the binding constraint.** On a 100-sample test subset, Top-3 retrieval with 11.5% gold-evidence recall gives 54.0 macro-F1 (47.2 Half-True F1); Top-20 with 32.3% recall gives 67.1 macro-F1. Between Top-5 and Top-10, recall rises from 16.8% to 25.8% yet accuracy stays flat and macro-F1 dips slightly.
- **The dominant errors are constraint violations, framing instability, and causal attribution.** Manual review of 50 misclassified PolitiFact-Hidden cases found claim constraint violations in 56% (missed dates, percentage ranges, restricted populations), semantic framing instability in 30%, and causal attribution errors in 10%.
