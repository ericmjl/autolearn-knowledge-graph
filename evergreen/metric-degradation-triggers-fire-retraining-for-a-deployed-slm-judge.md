---
type: "evergreen"
title: "Metric-degradation triggers fire retraining for a deployed SLM judge"
created_at: "2027-01-01T11:07:24Z"
updated_at: "2027-01-01T11:07:24Z"
inputs: ["notes-on-chapter-4-scaling-evals-with-slms", "shadow-mode-disagreements-and-f1-gaps-catch-slm-judge-drift"]
provenance_urls: ["https://permi.tech/eval-engineering-book/scaling-evals-with-slms/", "https://www.splunk.com/en_us/blog/learn/build-slm-judge.html", "https://www.splunk.com/en_us/blog/learn/llm-judges-vs-slm-judges.html", "https://galileo.ai/blog/llm-evaluation-step-by-step-guide", "https://hamel.dev/blog/posts/evals/", "https://arxiv.org/abs/2407.01502", "https://galileo.ai/blog/multi-agent-ai-system-failure-recovery", "https://en.wikipedia.org/wiki/Test", "https://blog.anthropic.com/building-effective-agents"]
refutation_status: "untested"
answers_questions: ["What fires the shadow-mode disagreement audit for a deployed SLM judge — a fixed cadence, a drift metric, or a traffic-volume trigger — and what triggers retraining?"]
---

# Metric-degradation triggers fire retraining for a deployed SLM judge

Agent synthesis

A deployed SLM judge stays honest when a metric-degradation trigger fires retraining, not a calendar. Continuous monitoring for distribution shift is the gate: a production F1 gap above 3-5% on held-out SME-labeled samples (500+) means the training data no longer represents production.

Shadow mode runs all traffic through the new SLM while the incumbent stays authoritative, every disagreement gets investigated, and calibration is checked on the 80% line, where a prediction at 80% confidence should be correct 80% of the time. According to [[notes-on-chapter-4-scaling-evals-with-slms|the Chapter 4 source]], the switch prices at $30,000/day for a 94%-accurate LLM judge versus $600/day for an SLM at 15-150ms, and training accuracy does not predict future accuracy once production evolves around new products, behavior shifts, and edge cases.

Automated pipelines monitor performance and fire retraining when metrics degrade, then validate the new model and deploy it safely; manual retraining is error-prone and often neglected. Retraining on new data regresses previously working cases, so comprehensive regression tests keep old cases alive. Unknown languages route to a multilingual LLM, over-window contexts (2,048-4,096 tokens) route to truncation or escalation, format mismatches get template validation, and novel failures get confidence thresholding that escalates low-confidence cases to the LLM.

According to [[shadow-mode-disagreements-and-f1-gaps-catch-slm-judge-drift|the shadow-mode evergreen]], the decision rule never says what fires the check and what keeps the judge honest after launch is never specified. A drift metric, a calibration line, and an automated trigger with regression tests close that gap.

Run shadow mode before anything goes authoritative, hold out 500+ SME-labeled production examples, and let the pipeline retrain on degraded metrics rather than a calendar.

## Where it comes from

- [[notes-on-chapter-4-scaling-evals-with-slms|Chapter 4: Scaling Evals with SLMs]]

## What this builds on

- [[shadow-mode-disagreements-and-f1-gaps-catch-slm-judge-drift|Shadow-mode disagreements and F1 gaps catch SLM judge drift]]
