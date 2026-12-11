---
type: "source-note"
title: "Notes on: LLM-as-a-Judge Calibration: Stopping Self-Bias, Verdict Flips & Silent Truncations · Josh Durey"
raw: "llm-as-a-judge-calibration-stopping-self-bias-verdict-flips-silent-truncations-josh-durey"
url: "https://jdurey.github.io/guides/llm-judge-calibration-and-qc/"
created_at: "2026-12-11T03:02:32Z"
updated_at: "2026-12-11T03:02:32Z"
---

# Notes on: LLM-as-a-Judge Calibration: Stopping Self-Bias, Verdict Flips & Silent Truncations · Josh Durey

- Source: [[llm-as-a-judge-calibration-stopping-self-bias-verdict-flips-silent-truncations-josh-durey]]
- Link: <https://jdurey.github.io/guides/llm-judge-calibration-and-qc/>

## What it says

Josh Durey lays out four habits for making an LLM-as-a-judge trustworthy: decompose vague star ratings into binary yes/no facts, split the writer model from a cross-vendor judge panel, check API cutoffs before grading text, and lock a 30-50 item human-labeled golden set that is re-run on every rubric edit. The argument is that an uncalibrated judge is worse than no metric at all, because it gives broken releases a green badge.

## Claims drawn from this source

- **An uncalibrated judge is worse than having no metric at all.** The dashboard shows a 4.7 average on Monday and customers still complain on Wednesday; the uncalibrated judge gives broken releases a green badge.
- **1-to-5 star ratings cluster around 4 and flip with prompt formatting.** Asking a model to rate clarity from 1 to 5 makes it pick 4 almost every time, and swapping the order of two bullets in the prompt flips the score.
- **Binary yes/no facts match human experts far more often.** Decompose rubrics into specific checks, such as did the reply cite the policy number, was any refund tier invented outside the source table, and does the hint give away the answer.
- **Cross-vendor judge panels cut false passes.** Pairing separate model vendors cut false passes from 5% down to 0.0% on seeded bugs; asking the same model five times only proves it agrees with its own blindspots.
- **Silent truncation hides partial replies behind HTTP 200 OK.** Across 88,000 API calls audited across twelve models, 324 replies hit finish_reason = length or returned empty thinking blocks while reporting HTTP 200 OK; check stop reasons in Python first.
- **Lock a 30-50 item human golden set before trusting any automated rubric.** Grade 30 to 50 real items by a domain expert across clean passes, borderline calls, and realistic defects, track exact pass/fail match and false-pass rate, and re-run those items first every time the rubric prompt is edited.
- **False-pass rate matters more than raw average score.** False-pass rate is the share of defective outputs the automated judge mistakenly marks as acceptable; in customer-facing or instructional systems, minimizing false passes matters more than the raw average score.
