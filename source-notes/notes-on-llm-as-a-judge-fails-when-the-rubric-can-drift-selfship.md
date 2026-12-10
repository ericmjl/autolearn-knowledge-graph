---
type: "source-note"
title: "Notes on: LLM as a Judge Fails When the Rubric Can Drift · Selfship"
raw: "llm-as-a-judge-fails-when-the-rubric-can-drift-selfship"
url: "https://selfship.ai/blog/llm-as-a-judge/"
created_at: "2026-12-10T09:03:32Z"
updated_at: "2026-12-10T09:03:32Z"
---

# Notes on: LLM as a Judge Fails When the Rubric Can Drift · Selfship

- Source: [[llm-as-a-judge-fails-when-the-rubric-can-drift-selfship]]
- Link: <https://selfship.ai/blog/llm-as-a-judge/>

## What it says

Selfship argues that an LLM judge is a measurement only when the rubric is locked, every verdict cites evidence from the input, and the scale has been calibrated against human ratings; raw percent agreement hides the gap. The article lays out the three ways criteria transfer fails (execution drift, unverifiable score attribution, human-scale misalignment), reports a 2026 cohort of 21 judges showing exact match overstated Cohen's kappa by 33.8 to 41.2 points on MT-Bench, exposes the consistency-bias paradox (the most reproducible judges carry position bias), and gives a calibration order: freeze criteria, force span quotations, fit raw scores to human boundaries on a held-out set. Calibration on last quarter's scores goes stale silently, and a judge that scores the message, not the session outcome, misaligns with what the business counts.

## Claims drawn from this source

- **A judge is measurable only with a locked rubric, evidence-cited verdicts, and human-calibrated scale.** Treat an LLM judge score as a measurement only when the rubric is fixed, each verdict cites evidence from the input, and the scale has been calibrated against human ratings; percent agreement alone does not establish that.
- **Criteria transfer fails three ways.** Rubric execution drift (the same criteria come back with different boundaries when the prompt, order, format, or model changes); unverifiable score attribution (a fluent rationale not required to be a span in the input); human-scale misalignment (a model's 3 and a rater's 3 are different distributions).
- **Exact match overstates chance-corrected agreement by 33.8 to 41.2 points on MT-Bench.** A 2026 evaluation of 21 judges on MT-Bench, JudgeBench, and RewardBench measured the gap: on MT-Bench exact match overstated Cohen's kappa by between 33.8 and 41.2 percentage points for every judge; Gemini 3.1 Pro, the best chance-corrected judge, sat at 0.849 exact match but 0.511 kappa.
- **The consistency-bias paradox: the most reproducible judges carry position bias and bad kappa.** Test-retest reliability above 0.95 sitting together with position bias above 0.10 defines the paradox; Qwen 3 8B had reliability 0.992 and position bias 0.192 with some of the worst JudgeBench kappa, Gemini 2.5 Flash had 0.988 and 0.125. Stability passes without the order-swap check.
- **Verbosity is small in this cohort; position bias is the bias worth auditing.** Verbosity was under 0.011 for all 21 judges, and same-verdict rates fall from above 95% at temperature 0 toward 70% at temperature 1, so a temperature-0 consistency number does not travel to a hot judge.
- **Calibration order: freeze criteria, force span quotes, fit held-out human labels.** Freeze the criteria, force every point to cite a span and reject quotes absent from the input, and fit the raw scores to human boundaries on a set held out from the judge's instructions; calibrating a drifting rubric produces a stable map of an unstable rule. Keep the rubric versioned like a schema: a one-line edit to a score boundary is a new judge.
- **Judge the outcome the business counts, not the polish of the prose.** A fluent reply that never called the tool can be marked helpful while the job failed; the fix is to judge resolved, partially resolved, failed, abandoned, or escalated with boundaries a second person can apply without asking the model, and re-count the outcome on new traffic.
- **Calibration goes stale silently; only fresh human labels describe this month.** A locked rubric can still ask the wrong question very consistently; calibration on last quarter's scores goes stale when the product changes and the judge will not announce it, so a sample of human labels must stay current and the kappa gap measured on the production label distribution, not a balanced benchmark.
