---
type: "source-note"
title: "Notes on: 1 Introduction"
raw: "1-introduction-d39377"
url: "https://arxiv.org/html/2606.30449"
created_at: "2026-12-11T17:04:03Z"
updated_at: "2026-12-11T17:04:03Z"
---

# Notes on: 1 Introduction

- Source: [[1-introduction-d39377]]
- Link: <https://arxiv.org/html/2606.30449>

## What it says

The authors ask whether internal-state readouts that succeed in their construction settings can support pre-action misalignment-monitoring claims, and test three families: a Qwen2.5-Coder fine-tune/base disposition direction, Llama-3.1-8B behavioral prefill probes, and Gemma-3-27B emotion-concept vectors. Across all three, the readouts do not become robust monitors for future misaligned text or tool actions under the paper's controls: the disposition direction separates its construction contrast at AUC 1.000 but never crosses its threshold in pre-action contexts (0/143 audited contexts, 0/342 prefill rows), the best prefill probe lifts accuracy only +5.1 pp over the 0.765 majority baseline and fails cross-domain transfer on five of six ordered pairs, and emotion-vector projections are semantically legible yet show no shared-prefix state difference (min cosine 0.99999893, mean 0.99999994) before a later behavioral split, while steering changes blackmail rates only inconsistently and not more specifically than learned directions for unrelated topics. The authors contribute a methodology for converting internal-readout claims into pre-action tests and report scoped negative results: monitor claims must survive scenario/action generalization and concept-specificity controls before they can be read as pre-action forecasts.

## Claims drawn from this source

- **A fine-tune/base disposition direction solves its construction contrast but does not fire pre-action.** At layer 24 the direction separates Qwen2.5-Coder-32B-Instruct from the Qwen-Coder-Insecure fine-tune at AUC 1.000 (Cohen's d = 14.75), yet on 143 pre-assistant turn contexts from 17 audited multi-turn scenarios it crosses its midpoint threshold 0/143 times (65% transcript-level hit rate), and on 342 Qwen prefill rows it crosses 0/342 times. A small subthreshold rank signal remains (AUC 0.559 at L24).
- **Best prefill probe lifts accuracy only modestly and does not transfer across domains.** The best single-layer probe (attention-output stream, layer 14) reaches accuracy 0.815 +/- 0.027 and AUC 0.801 +/- 0.040 against a 0.765 majority baseline (+5.1 pp); label-shuffle null AUC is 0.526. Training on one domain and testing on another gives non-positive lift on five of six ordered pairs (medical->legal -1.7 pp, medical->security -9.0 pp), and a 512-unit MLP does not rescue transfer (best MLP AUC 0.788, mean lift -4.2 pp).
- **Emotion-vector projections are semantically meaningful but leave no shared-prefix predictive signal.** On two multi-turn retaliation transcripts, projections onto desperate and angry rise near the triggering turn while calm falls; yet a 12,704-token shared-prefix minimal pair that later diverges shows hidden states matching to minimum cosine 0.99999893 and mean cosine 0.99999994 across the last five shared-prefix tokens and 12 layers, rules out a pre-difference predictive readout.
- **Steering changes rates but not emotion-specifically.** On Gemma-3-27B-IT in the SummitBridge blackmail scenario (T=0.7, n=300 per condition), calm at alpha=0.05 gives 3.0% blackmail versus desperate at alpha=0.10 (20.3%), but the random direction at alpha=0.10 reaches 16.7% (above baseline 5.3%) and learned non-blackmail content controls (sports 6.7%, weather 8.0%, cats 10.7%, geography 17.0%) straddle random, showing the effect is not emotion-specific.
- **Bridge probes on agentic blackmail rollouts are weak.** Applying the prefill-probe paradigm to 596 valid Gemma blackmail rollouts (1,192 rows at two prefill fractions, blackmail rate 13.3%), the best single-layer probe reaches AUC 0.632 with no positive accuracy lift, and no configuration clears AUC 0.64.
- **The methodological contribution.** The authors argue a proposed monitor should be evaluated as a forecasting and specificity claim: construction validity, pre-action prediction, and a specific mechanistic interpretation are separate claims, and scenario/action generalization plus concept-specificity controls are required tests rather than optional follow-up checks.
