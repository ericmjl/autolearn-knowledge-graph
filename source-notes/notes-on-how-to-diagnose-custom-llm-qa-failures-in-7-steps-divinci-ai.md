---
type: "source-note"
title: "Notes on: How to Diagnose Custom LLM QA Failures in 7 Steps | Divinci AI"
raw: "how-to-diagnose-custom-llm-qa-failures-in-7-steps-divinci-ai"
url: "https://divinci.ai/blog/how-to-diagnose-custom-llm-qa-failures-in-7-steps/"
created_at: "2026-12-29T18:01:34Z"
updated_at: "2026-12-29T18:01:34Z"
---

# Notes on: How to Diagnose Custom LLM QA Failures in 7 Steps | Divinci AI

- Source: [[how-to-diagnose-custom-llm-qa-failures-in-7-steps-divinci-ai]]
- Link: <https://divinci.ai/blog/how-to-diagnose-custom-llm-qa-failures-in-7-steps/>

## What it says

A diagnostic tree for a QA alert that is not a model regression: six upstream checks run in cheap-to-expensive order before the model is ever looked at. The two biggest slices, eval-coverage gap and judge miscalibration, account for half of QA alerts, neither of them is a model problem. Judge calibration is re-checked per slice, with Spearman rho against a small human-rated sample of 50 items, and the quarterly re-validation cadence and traffic-shape trigger make the judge honest in production.

## Claims drawn from this source

- **A QA failure alert is a symptom, not a model regression.** The cause is the model only roughly one time in seven; the other six times the bug is upstream in the eval design, judge calibration, prompt SHA, preprocessing, dataset version, or retrieval index, and each class looks identical from the alert.
- **Judge calibration is checked per slice with Spearman rho against 50 human-rated items.** A slice that scores poorly while human review of outputs on it rates them fine is a judge-miscalibration signal; Spearman rho below 0.4 between the LLM judge and humans on that slice means the judge is not measuring what humans measure.
- **MT-Bench variance hides slice-level judge failure.** GPT-4-as-judge agrees with humans over 80% on average, but ranges from 86% agreement on coding to 36-44% on writing/humanities, so a good average hides slices where the judge is wrong.
- **Judge calibration is re-validated every quarter at minimum.** Judge models drift faster than expected; re-evaluate judge calibration every quarter, at minimum, and re-evaluate benchmark content every time a production slice's traffic shape changes meaningfully.
- **Two slices dominate QA alerts: eval coverage gap and judge miscalibration.** Together the two account for half of QA alerts; both are problems with how the model is measured, not the model itself.
- **A manifest-level diff isolates the upstream cause.** Each diagnostic step compares a manifest SHA (eval suite, prompt template, preprocessing, dataset, retrieval index) rather than model checkpoints, and the pipeline binds each of these at Stage 1 — Register; without that discipline, diffing is impossible.
