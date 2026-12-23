---
type: "evergreen"
title: "Drift monitoring cannot stand in for a fresh golden set"
created_at: "2026-12-23T01:12:40Z"
updated_at: "2026-12-23T01:12:40Z"
inputs: ["notes-on-ai-quality-drift-fairness-continuous-evaluation", "small-tuned-evaluators-carry-the-per-call-layer-tolerance-is-a-recall-number"]
provenance_urls: ["https://www.dobryakov.net/blog/186/", "https://www.splunk.com/en_us/blog/artificial-intelligence/introducing-evaluation-engine.html", "https://galileo.ai/blog/llm-evaluation-step-by-step-guide", "https://hamel.dev/blog/posts/evals/", "https://arxiv.org/abs/2407.01502", "https://galileo.ai/blog/multi-agent-ai-system-failure-recovery", "https://en.wikipedia.org/wiki/Test", "https://blog.anthropic.com/building-effective-agents", "https://www.composo.ai/post/eval-drift/"]
refutation_status: "untested"
answers_questions: ["How often should a tuned evaluator's tolerance be re-measured, and can drift detection fully substitute for golden-set recalibration?"]
---

# Drift monitoring cannot stand in for a fresh golden set

Agent synthesis

Drift monitoring is a triage trigger, not a substitute for a fresh golden set. A monitor that sees only cached traffic has already lost the signal it was built for: in [[notes-on-ai-quality-drift-fairness-continuous-evaluation|the continuous-evaluation source]], semantic caching masks the query-embedding and answer-quality shifts that drift monitoring watches, so the metric must be measured on the uncached sample. The golden set stalls the same way: once it stops covering new incidents, metrics stay green while real degradation accumulates, which is why the fix is a dataset refreshed from incidents and production traffic, not a launch-time set.

Per [[small-tuned-evaluators-carry-the-per-call-layer-tolerance-is-a-recall-number|the tuned-evaluator note]], the tolerance to set on the evaluator is a recall number re-measured on a golden set after every model swap, not a number shipped once. In [[notes-on-ai-quality-drift-fairness-continuous-evaluation|the continuous-evaluation source]], the cadence and the counter-measurements are: judge-human agreement drifts as prompts, data, and model versions change, so recalibration runs as a recurring process, not a one-off; judges carry documented biases (verbosity, self-preference, position), so order must be randomized and the judge must be checked against human golden labels; and fairness is a hard gate, not a dashboard metric, measured by swapping protected attributes while holding everything else equal, with deployment blocked below thresholds such as faithfulness 0.92, answer relevance 0.85, and a fairness-delta max of 0.03.

Drift alerts should route the team back to the golden-set refresh, and the golden set should be re-scored after every model swap, product change, and incident batch, with judge recalibration on a recurring cadence. Semantic caching is the instrument to watch: the uncached sample is the only honest input to both the drift signal and the tolerance readout.

## Where it comes from

- [[notes-on-ai-quality-drift-fairness-continuous-evaluation|AI Quality, Drift & Fairness: continuous evaluation]]

## What this builds on

- [[small-tuned-evaluators-carry-the-per-call-layer-tolerance-is-a-recall-number|Small tuned evaluators carry the per-call layer; tolerance is a re-measured recall number]]
