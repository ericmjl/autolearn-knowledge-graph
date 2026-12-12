---
type: "evergreen"
title: "Scheduled re-calibration fixes error-rate bias, not authorship bias"
created_at: "2026-12-12T02:13:54Z"
updated_at: "2026-12-12T02:13:54Z"
inputs: ["notes-on-integrating-evaluation-into-ai-workflows-2026-guide-mlflow", "statistical-calibration-corrects-error-rate-bias-but-not-authorship-bias"]
provenance_urls: ["https://mlflow.org/articles/integrating-evaluation-into-ai-workflows-2026-guide/", "https://arxiv.org/html/2511.21140", "https://aclanthology.org/2026.findings-emnlp.1571/", "https://aws.amazon.com/blogs/machine-learning/detect-hallucinations-for-rag-based-systems/", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model"]
refutation_status: "untested"
answers_questions: ["Once a judge's sensitivity and specificity are calibrated against a human-labeled set, how often does the calibration need to be refreshed as the model drifts?"]
---

# Scheduled re-calibration fixes error-rate bias, not authorship bias

Agent synthesis

Scheduled re-calibration keeps the error-rate channel honest, but it does not touch the authorship channel. According to [[notes-on-integrating-evaluation-into-ai-workflows-2026-guide-mlflow|the 2026 MLflow guide]], judges need re-calibration against fresh human annotations every four to six weeks, with kappa below 0.75 firing immediate re-calibration, and the golden dataset decays: a weekly review of low-scoring production traces and at least five new examples per failure category per sprint keep the set honest.

According to [[statistical-calibration-corrects-error-rate-bias-but-not-authorship-bias|the sampled calibration note]], calibration corrects the average error rate of judging behavior by estimating sensitivity and specificity from a human-labeled calibration set, while the authorship cue survives the correction: a judge that marks its own output right still inflates those scores under matched quality and blind control. A scheduled refresh speaks only to the error-rate channel. It says nothing about the prompt-level signal that says this came from me. A team that refreshes the golden set on schedule and never strips authorship from the judging call is calibrated against a stale error-rate channel while the authorship channel stays wide open.

The practical rule is two schedules instead of one. The calendar, the kappa floor, and the weekly trace review keep the error-rate number current against the release; stripping authorship identity and separating the judge call close the second channel on the judging side. Report calibrated scores with intervals, and treat calibration as a recurring gate, not a one-time setup.

## Where it comes from

- [[notes-on-integrating-evaluation-into-ai-workflows-2026-guide-mlflow|Integrating Evaluation into AI Workflows: 2026 Guide | MLflow]]

## What this builds on

- [[statistical-calibration-corrects-error-rate-bias-but-not-authorship-bias|Statistical calibration corrects error-rate bias but not authorship bias]]
