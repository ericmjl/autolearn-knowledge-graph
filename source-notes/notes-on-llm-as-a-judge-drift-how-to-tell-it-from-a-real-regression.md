---
type: "source-note"
title: "Notes on: LLM-as-a-Judge Drift: How to Tell It From a Real Regression"
raw: "llm-as-a-judge-drift-how-to-tell-it-from-a-real-regression"
url: "https://www.aifreeapi.com/en/posts/llm-judge-drift-calibration"
created_at: "2026-12-11T23:05:50Z"
updated_at: "2026-12-11T23:05:50Z"
---

# Notes on: LLM-as-a-Judge Drift: How to Tell It From a Real Regression

- Source: [[llm-as-a-judge-drift-how-to-tell-it-from-a-real-regression]]
- Link: <https://www.aifreeapi.com/en/posts/llm-judge-drift-calibration>

## What it says

The article gives a procedure for telling LLM-as-a-judge drift from a real product regression and for keeping a judge calibrated over time. It starts from two cheap re-runs that involve no product change: re-scoring the saved outputs from the last good run with the current judge setup, and re-scoring a fixed human-labeled anchor set. It lists five things that can move a judge score (product output, judge sampling, judge model or serving stack, rubric/examples/parser/aggregation, and traffic mix), explains why pinning a judge model still leaves drift possible, lays out a side-by-side migration procedure for switching judges, and closes with calibration practice: stressed calibration sets, independent human labeling, chance-corrected agreement metrics, and a fixed-order release gate with a human-review branch.

## Claims drawn from this source

- **Two frozen re-runs separate judge drift from product regression.** Re-score the saved outputs from the last good run with the current judge setup: unchanged outputs whose scores move mean the measurement moved. Re-score a fixed set of human-labeled anchor outputs: if agreement with humans shifted, the judge drifted; if anchors hold steady while production scores fall, look at the product. Until one of those points somewhere, treat the score change as unattributed and keep it out of the release decision.
- **Five things can move a judge score while the product stays the same.** A product-side change, judge sampling noise, a judge model or serving-stack change, a rubric/examples/parser/aggregation change, and a shift in production traffic mix. The article says the retained record for each grade (case ID, dataset and product versions, stored output, generation and judge settings, rubric and parser versions, request ID) is what makes re-scoring possible after the fact.
- **Judge drift must be read against a frozen anchor set.** The anchor idea is formalized by the June 2026 arXiv preprint Who Drifted: the System or the Judge?, which re-scores a fixed human-labeled anchor set at a steady interleave and returns a verdict of none, system, or judge. In the author's setup, a silent version bump was flagged as judge drift in 60 of 60 runs and a stricter scoring prompt was attributed correctly in 110 of 120 runs, while a rolling z-test alarm false-alarmed on 75% of streams with no drift. Anchors must stay frozen; regenerating them with the current product destroys the separation.
- **Pinning a judge model does not freeze its behavior.** Anthropic says a pinned Claude model ID keeps the underlying weights constant but the request router, safety classifiers and sampling logic can change, occasionally producing minor behavior differences on an unchanged ID. OpenAI's snapshots lock a version while moving aliases such as chat-latest keep updating. Temperature 0 no longer works as determinism advice: Claude Opus 4.7 and later reject the parameter, and temperature never guaranteed identical outputs on earlier models either. The checks that remain: log the exact model ID and parameters sent, measure repeatability by re-grading frozen outputs, and keep the anchor set running on a schedule.
- **Switching judges is a migration with an acceptance test.** Freeze the inputs (production outputs, eval set, anchors), run the old and new judges on the same frozen outputs, and compare old-vs-new, old-vs-human and new-vs-human agreement per segment. Rebase scores where the judges agree and with humans; freeze categories where they disagree until re-calibrated; never draw a trend line across the switch, because a 4.2 from the old judge and a 4.4 from the new one come from two different instruments.
- **Raw agreement with human labels hides failure miss rates.** In the worked example, 200 anchors with 20 human FAIL labels give 93% raw agreement, kappa 0.59, 60% fail recall and 67% fail precision, so 40% of real failures pass the gate. A judge that passes everything on 5 human FAIL labels still shows 95% raw agreement with kappa of exactly 0. The article recommends chance-corrected metrics, fail recall and precision per segment, and independent two-expert labeling, treating human disagreement as information about rubric or policy.
- **The release gate asks questions in a fixed order.** Deterministic checks first, then anchor agreement outside the calibrated range, then frozen-output repeatability, then a policy-boundary decision, with everything else routed to human review. The metric leaves automatic gating when anchor agreement moves without a known cause, when clear passes and failures flip on re-grade, when the judge was switched and the category is not re-calibrated, or when human experts cannot agree with each other.
