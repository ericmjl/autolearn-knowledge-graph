---
type: "evergreen"
title: "Per-slice calibration and quarterly re-validation keep the escalation band honest"
created_at: "2026-12-29T18:05:12Z"
updated_at: "2026-12-29T18:05:12Z"
inputs: ["notes-on-how-to-diagnose-custom-llm-qa-failures-in-7-steps-divinci-ai", "costly-per-call-judges-should-escalate-only-miscalibrated-cases"]
provenance_urls: ["https://divinci.ai/blog/how-to-diagnose-custom-llm-qa-failures-in-7-steps/", "https://trueiq.si/guides/llm-judge-model", "https://eugeneyan.com/writing/evals/", "https://galileo.ai/blog/llm-evaluation-step-by-step-guide", "https://hamel.dev/blog/posts/evals/", "https://arxiv.org/abs/2407.01502"]
refutation_status: "untested"
answers_questions: ["How do you detect miscalibration drift in a production cheap judge, and what triggers a re-validation of the escalation band?"]
---

# Per-slice calibration and quarterly re-validation keep the escalation band honest

Agent synthesis

Per-slice judge calibration and quarterly re-validation keep the escalation band honest. A QA alert is a symptom, not a model regression: in the diagnostic tree, the cause is the model roughly one time in seven, and the two largest upstream slices, eval coverage gap and judge miscalibration, account for half of all QA alerts. Judge calibration is measured per slice, not in aggregate: Spearman rho against 50 human-rated items on the failing slice, with a re-check when the rho drops below 0.4. The MT-Bench variance is the operating evidence: GPT-4-as-judge agrees with humans over 80% on average but ranges from 86% on coding to 36-44% on writing and humanities, so a good average hides slices where the judge is wrong. Re-validation runs at minimum every quarter, and the trigger is not the calendar alone: any meaningful traffic-shape change on a slice forces a benchmark re-check too.

In [[costly-per-call-judges-should-escalate-only-miscalibrated-cases|the per-call judge note]], the cheap judge is a filter: it grades every output and forwards only the miscalibrated band to a frontier model, so the escalation band, not the judge's average accuracy, decides what reaches the frontier. In [[notes-on-how-to-diagnose-custom-llm-qa-failures-in-7-steps-divinci-ai|the diagnostic tree]], the band is a calibration object with the same failure modes: eval coverage, prompt SHA, preprocessing, dataset, and retrieval index shift silently, and each moves the band. Together, the cascade caps cost on the cheap judge while the per-slice rho check tells the team when the band is protecting the wrong slice. (see: [[costly-per-call-judges-should-escalate-only-miscalibrated-cases|costly per-call judges should escalate only miscalibrated cases]])

Quarterly checks plus a traffic-shape trigger, a per-slice Spearman rho below 0.4 that forces a re-baseline, and manifest-sha diffs for eval suite, prompt, preprocessing, dataset, and retrieval index before the model is ever touched.

## Where it comes from

- [[notes-on-how-to-diagnose-custom-llm-qa-failures-in-7-steps-divinci-ai|How to Diagnose Custom LLM QA Failures in 7 Steps | Divinci AI]]

## What this builds on

- [[costly-per-call-judges-should-escalate-only-miscalibrated-cases|Costly per-call judges should escalate only miscalibrated cases]]
