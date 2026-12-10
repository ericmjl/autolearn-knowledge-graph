---
type: "evergreen"
title: "Abstention drift is the leading canary for judge reliability at scale"
created_at: "2026-12-10T00:13:16Z"
updated_at: "2026-12-10T00:13:16Z"
inputs: ["notes-on-agreement-measurement-for-rubric-based-llm-judges-what-to-report-and-why", "recalibrated-judges-hold-on-current-traffic-the-holdout-cannot-certify-hidden-failures"]
provenance_urls: ["https://arxiv.org/html/2606.00093", "https://arxiv.org/html/2611.09291v1", "https://mlflow.org/articles/llm-judge-calibration/", "https://hamel.dev/blog/posts/decision-model-evals/", "https://hamel.dev/blog/posts/evals/", "https://arxiv.org/abs/2407.01502"]
refutation_status: "untested"
answers_questions: ["How does abstention share scale as a canary when a judge runs on much larger, live traffic than the 13-hidden-failure case?"]
---

# Abstention drift is the leading canary for judge reliability at scale

Agent synthesis

Abstention drift is the leading canary for a judge at scale: tracked over time, the abstention share is often the first observable symptom of prompt instability or distribution shift, and it answers a different question than a held-out score. According to [[notes-on-agreement-measurement-for-rubric-based-llm-judges-what-to-report-and-why|the agreement-measurement source]], a reported agreement number is a measurement protocol, not a statistic: the judgment scale, the retained cases, the handling rule for abstentions, and the aggregation rule jointly decide what the number estimates. On the same 2,007 rubric verdicts, those four choices moved reported accuracy from 0.551 to 0.899, with no single verdict changed, and on the judge cascade, exclusion versus recoding versus three-class handling alone moved one number by 34 points.

In [[recalibrated-judges-hold-on-current-traffic-the-holdout-cannot-certify-hidden-failures|the sampled recalibrated-judges note]], abstention at scale means the judge needs better inputs rather than a better prompt. The [[notes-on-agreement-measurement-for-rubric-based-llm-judges-what-to-report-and-why|agreement-measurement source]] gives that canary its semantics at scale: coverage at gamma pins full-set accuracy only to an interval as wide as 1 - gamma, so a judge answering 60% of cases at 0.90 covered accuracy guarantees only 0.54 on the full set. The holdout certifies a reliability question, not whether the judge's inputs carry the evidence, and the abstention share is the falsifier of the holdout's claim.

The practical discipline stays simple: track abstention separately from covered accuracy, report joint coverage with any exclusion-based number, examine whether abstention correlates with difficulty, criterion type, prompt, or judge model, and treat a rising abstention share as the first signal to investigate, not the last.

## Where it comes from

- [[notes-on-agreement-measurement-for-rubric-based-llm-judges-what-to-report-and-why|Agreement Measurement for Rubric-based LLM Judges: What to Report and Why]]

## What this builds on

- [[recalibrated-judges-hold-on-current-traffic-the-holdout-cannot-certify-hidden-failures|Recalibrated judges hold on current traffic; the holdout cannot certify hidden failures]]
