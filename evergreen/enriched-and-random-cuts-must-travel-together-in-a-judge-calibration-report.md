---
type: "evergreen"
title: "Enriched and random cuts must travel together in a judge calibration report"
created_at: "2026-12-08T08:08:07Z"
updated_at: "2026-12-08T08:08:07Z"
inputs: ["notes-on-auditing-and-repairing-llm-as-judge-failures-in-a-production-text-to-sql-pipeline", "recalibrated-judges-hold-on-current-traffic-the-holdout-cannot-certify-hidden-failures"]
provenance_urls: ["https://arxiv.org/html/2609.30290", "https://arxiv.org/html/2611.09291v1", "https://mlflow.org/articles/llm-judge-calibration/", "https://hamel.dev/blog/posts/decision-model-evals/", "https://hamel.dev/blog/posts/evals/", "https://arxiv.org/abs/2407.01502"]
refutation_status: "untested"
answers_questions: ["How should a strategic sampling plan for LLM-as-a-judge calibration sets be built from production traces?"]
---

# Enriched and random cuts must travel together in a judge calibration report

Agent synthesis

A judge calibration report is only as honest as the two slices it ships. The disagreement-enriched cut concentrates labels where the failure mode lives, and the uniform random spot-check measures the judge on typical traffic; the same deployed gpt-4o-mini judge reads kappa 0.04 on the 234-case enriched set and 0.42 on the 200-question random spot-check, per [[notes-on-auditing-and-repairing-llm-as-judge-failures-in-a-production-text-to-sql-pipeline|the auditing source]], and each number is conditional on its slice.

The enriched cut answers a diagnostic question: it places labels exactly where the pipeline could be contested, which is where the deployed judge's Grade-Hallucination mechanism over-flags 77.1% of human-faithful cases. The random cut answers a shipping question: it carries the population estimate, reweighting the Qwen-raw 84.3% faithful rate to 90.6% and spot-checking that the audit transfers. A third slice, the 382-question active-sampled adjudication, answers the head-to-head question; it resolved Qwen-versus-Opus inconclusively (n=96, 57:39 Qwen), which is exactly why the two cuts must not be collapsed into one headline.

In [[recalibrated-judges-hold-on-current-traffic-the-holdout-cannot-certify-hidden-failures|the holdout note]], the adjacent point is that a held-out slice certifies only the current distribution and misses failures the judge's view cannot reach. The two points combine: a calibration report must cover the full sampling loop, enriched for diagnosis, random for the population estimate, active for adjudication, and a separate validation split for selection, because the natural-distribution holdout cannot certify what it cannot see, and abstention share stays the canary for that gap.

Sample the calibration set where the failure mode concentrates, report the enriched and random cuts side by side with their conditioning, and send the residual disagreements to a separate active sample rather than trusting one held-out number.

## Where it comes from

- [[notes-on-auditing-and-repairing-llm-as-judge-failures-in-a-production-text-to-sql-pipeline|Auditing and Repairing LLM-as-Judge Failures in a Production Text-to-SQL Pipeline]]

## What this builds on

- [[recalibrated-judges-hold-on-current-traffic-the-holdout-cannot-certify-hidden-failures|Recalibrated judges hold on current traffic; the holdout cannot certify hidden failures]]
