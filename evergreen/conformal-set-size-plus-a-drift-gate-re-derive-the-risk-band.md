---
type: "evergreen"
title: "Conformal set size plus a drift gate re-derive the risk band"
created_at: "2026-12-09T22:11:08Z"
updated_at: "2026-12-09T22:11:08Z"
inputs: ["notes-on-calibrated-llm-monitoring-conformal-prediction-with-drift-detection-groundy", "escalation-on-a-confidence-threshold-survives-traffic-shift-and-model-swaps"]
provenance_urls: ["https://groundy.com/articles/calibrated-llm-monitoring-conformal-prediction-with-drift-detection/", "https://aifounders.cz/ai-router-vam-srazil-ucet-na-polovinu-ted-ale-bloudi-naslepo/", "https://openrouter.ai/blog/insights/confidence-thresholds-for-model-escalation-routing/", "https://trueiq.si/guides/llm-judge-model", "https://eugeneyan.com/writing/evals/", "https://galileo.ai/blog/llm-evaluation-step-by-step-guide", "https://hamel.dev/blog/posts/evals/", "https://arxiv.org/abs/2407.01502"]
refutation_status: "untested"
answers_questions: ["When thresholds are calibrated per model and per task slice, how should a team re-derive the risk-coverage band after a traffic shift without waiting for a full manual re-baseline?"]
---

# Conformal set size plus a drift gate re-derive the risk band

Agent synthesis

A risk-coverage band stays honest when it is re-derived from live evidence, not from yesterday's threshold. A conformal calibrator wraps the raw confidence signal in a prediction set with a finite-sample coverage guarantee, so the set size becomes the risk meter; a drift detector gates whether that guarantee still applies. The pair turns an escalation band into a live contract rather than a fixed cutoff.

The fast path runs in under 2ms at batch size 100, so every request gets a calibrated set that routes straight through at size one and escalates at size three. The slow path spends roughly 500ms per batch window comparing live traffic against the reference distribution, and when the RFF-MMD detector fires, the coverage guarantees are suspended and downstream rules fall back to conservative defaults until re-calibration on the post-drift reference window completes. According to [[notes-on-calibrated-llm-monitoring-conformal-prediction-with-drift-detection-groundy|the new source note]], coverage guarantees are conditional on a green drift signal, and the runbook must say what abstention and routing rules do in the window between drift firing and re-calibration finishing.

[[escalation-on-a-confidence-threshold-survives-traffic-shift-and-model-swaps|The sampled escalation note]] makes the same move with a hand-instrumented band: the cutoff is re-derived from fresh band tables whenever the model or traffic changes, and the kept-answer error rate is the alarm. [[escalation-on-a-confidence-threshold-survives-traffic-shift-and-model-swaps|The sampled escalation note]] treats the band as a scheduled control that someone tunes; [[notes-on-calibrated-llm-monitoring-conformal-prediction-with-drift-detection-groundy|the new source]] reframes the same re-derivation as an evidence refresh triggered by the drift signal, with the mean prediction-set size at constant traffic as the early symptom that costs nothing extra to compute. The synthesis neither input states alone: the gate is not a function of calendar time. It fires when the traffic itself moves, and the documented degraded mode, route more, abstain more, review more, is the answer to the interval the detector cannot close.

The MMLU numbers are a plumbing proof, not a production guarantee: 1.4pp average deviation across 50 splits in closed-vocabulary classification, 100% detection power on synthetic injected drift, and a 5-8.5% false-alarm rate in production. Marginal coverage still hides failures on a subpopulation, so the calibration service must carry the fairness and drift services with it rather than ship alone. Dashboard mean set size alongside latency from day one, size the degraded-mode interval into the risk budget, and never quote a coverage number without stating the drift status that conditioned it (see: [[escalation-on-a-confidence-threshold-survives-traffic-shift-and-model-swaps|escalation on a confidence threshold survives traffic shift and model swaps]]).

## Where it comes from

- [[notes-on-calibrated-llm-monitoring-conformal-prediction-with-drift-detection-groundy|Calibrated LLM Monitoring: Conformal Prediction with Drift Detection · Groundy]]

## What this builds on

- [[escalation-on-a-confidence-threshold-survives-traffic-shift-and-model-swaps|Escalation on a confidence threshold survives traffic shift and model swaps]]
