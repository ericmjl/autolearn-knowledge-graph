---
type: "evergreen"
title: "DeepMind's probe cascade routes ~8% of traffic to the LLM judge"
created_at: "2026-12-25T20:09:47Z"
updated_at: "2026-12-25T20:09:47Z"
inputs: ["notes-on-interpretability-probes", "high-recall-probes-justify-20-40-false-alarm-rates-as-filters-not-pause-triggers"]
provenance_urls: ["https://menuagentic.com/concepts/interpretability-and-probes/", "https://arxiv.org/html/2506.10805v1", "https://openai.com/index/how-we-detect-frontier-model-misalignment/", "https://arxiv.org/html/2609.19101v2", "https://lilianweng.github.io/posts/2024-11-28-reward-hacking/", "https://addyo.substack.com/p/agentic-verification", "https://hamel.dev/blog/posts/evals/", "https://arxiv.org/abs/2407.01502", "https://arxiv.org/abs/2401.07339", "https://www.goodfire.com/research/reward-hacking-activation-monitors"]
refutation_status: "untested"
answers_questions: ["What is the optimal k% of uncertain samples that the first-stage activation-probe cascade should route to a costlier classifier, and how is that band set?"]
---

# DeepMind's probe cascade routes ~8% of traffic to the LLM judge

Agent synthesis

Probes beat LLM classifiers on accuracy when they route only the uncertain band of traffic to the judge, and that band is roughly 8%. The mechanism is cheap: a logistic regression on residual-stream activations costs a dot product per token, runs on 100% of traffic, and trips mid-generation; the probe's own uncertainty, measured by proximity to the median probe score, is the tripwire that decides what earns the expensive classifier. In [[notes-on-interpretability-probes|the new probes source]], the shipped DeepMind design routes about 8% of traffic, the probe's uncertain band, to a full LLM classifier and lands better accuracy than the LLM alone at about 1/50th of its inference cost, with deception probes generalizing to multi-turn settings at AU-ROC 0.96-0.999 on held-out evaluation sets. The fragility gap is the number that decides deployment: probes trained on short-context examples degrade on long-context traffic, every traffic shift moves the distribution, and a model update invalidates the probe outright, so a re-fit belongs on the checklist every time the weights change. Read against [[high-recall-probes-justify-20-40-false-alarm-rates-as-filters-not-pause-triggers|the filter-stage note]], the division of labor widens: the filter view puts probes at 20-40% false-alarm rates as an 80-90%-of-traffic screen, while the DeepMind shape runs the probe on 100% of traffic and layers the ~8% band on top, and both treat the probe as the decider of what earns the classifier rather than the verdict itself. Size the uncertain band deliberately rather than copying a number: put the probe on 100% of traffic, route the samples closest to the median probe score to the LLM judge, re-fit the probe on every model change, and never gate a workload on a probe flag alone.

## Where it comes from

- [[notes-on-interpretability-probes|Interpretability & Probes]]

## What this builds on

- [[high-recall-probes-justify-20-40-false-alarm-rates-as-filters-not-pause-triggers|High-recall probes justify 20-40% false-alarm rates as filters, not pause triggers]]
