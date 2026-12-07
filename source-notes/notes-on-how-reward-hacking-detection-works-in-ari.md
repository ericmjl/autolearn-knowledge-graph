---
type: "source-note"
title: "Notes on: How reward hacking detection works in Ari"
raw: "how-reward-hacking-detection-works-in-ari"
url: "https://www.appliedcompute.com/platform/reward-hacking-detection-in-ari"
created_at: "2026-12-07T15:01:24Z"
updated_at: "2026-12-07T15:01:24Z"
---

# Notes on: How reward hacking detection works in Ari

- Source: [[how-reward-hacking-detection-works-in-ari]]
- Link: <https://www.appliedcompute.com/platform/reward-hacking-detection-in-ari>

## What it says

Applied Compute describe how the reward-hacking monitors in their AC2 training platform work. The monitor runs after every train step on a random sample of traces, giving a full trace (chain-of-thought and tool calls) to a cheap LLM judge that returns a confidence score. Above a threshold (set for 2% false-positive rate), their research agent Ari launches an investigation, notifies the run owner on Slack, and can fix the task environment or stop the run. Monitors are calibrated on an internal benchmark of 278 positives and 2110 negatives built from human-reviewed Ari investigation traces and recall-optimized companion monitors, rather than on synthetic or instruction-induced trajectories. Prompts are iterated on a small train split (84 positives, 716 negatives) at high reasoning, five times per model, and thresholds are set for FPR 2%, optimizing partial AUROC over FPR <= 10% rather than F1 or AUROC. A cheaper model (DeepSeek v4.1 Flash low reasoning) gets nearly the same TPR as Luna High at a fraction of the cost.

## Claims drawn from this source

- **The monitor runs after every train step on a random sample of traces.** The monitor is a cheap LLM judge given the full trace including the chain-of-thought and tool calls, returning a confidence score for each trace.
- **Ari investigates and acts when the threshold is crossed.** After each judge finishes, if any confidence scores are above the threshold, Ari investigates traces that weren't flagged, finds patterns across previously detected cases, launches the monitor over more traces if it believes there is a significant issue, notifies the run owner on Slack, and can fix the environment or stop the run.
- **The calibration benchmark is built from in-the-wild traces, not synthetic ones.** The internal benchmark of 278 positives and 2110 negatives is continuously improving; it is built from Ari investigations into flagged traces (every ambiguous trace human-reviewed) and from a suite of additional recall-optimized monitors (every ambiguous positive human-reviewed).
- **Prompt iteration runs on a small train split, five times per model.** Prompts are iterated on a train split of 84 positives and 716 negatives, independently for each model at high reasoning (five times), except Jev (32k context).
- **Thresholds are optimized for the operating regime, not F1 or AUROC.** Rather than maximizing F1 (depends on negative prevalence) or AUROC (can be high with low TPR), the monitor optimizes partial AUROC over FPR <= 10%, and the threshold is set for FPR 2%.
- **A cheaper model nearly matches the high-TPR option at much lower cost.** DeepSeek v4.1 Flash low reasoning achieves TPR 0.849 vs 0.866 for Luna High, at $2.12 vs $4.38 per thousand classifications.
