---
type: "evergreen"
title: "An unattributed judge score change stays out of the release decision"
created_at: "2026-12-11T23:16:30Z"
updated_at: "2026-12-11T23:16:30Z"
inputs: ["notes-on-llm-as-a-judge-drift-how-to-tell-it-from-a-real-regression", "high-abstention-means-the-holdout-is-not-certifying-the-judge"]
provenance_urls: ["https://www.aifreeapi.com/en/posts/llm-judge-drift-calibration", "https://arxiv.org/html/2609.12191v1", "https://arxiv.org/html/2611.09291v1", "https://mlflow.org/articles/llm-judge-calibration/", "https://hamel.dev/blog/posts/decision-model-evals/", "https://hamel.dev/blog/posts/evals/", "https://arxiv.org/abs/2407.01502"]
refutation_status: "untested"
answers_questions: ["What triggers should fire a judge re-audit, and how do teams operationalize them?"]
---

# An unattributed judge score change stays out of the release decision

Agent synthesis

An unattributed judge score change stays out of the release decision: five named causes move the number, and until the replays say otherwise, it is a measurement defect, not a product verdict.

The mechanism pairs a frozen replay with a fixed-order gate. Five things can move a judge score while the product is untouched: the product output itself changing, judge sampling noise, a judge model or serving-stack change, a rubric, examples, parser or aggregation change, and a shift in the production traffic mix. According to [[notes-on-llm-as-a-judge-drift-how-to-tell-it-from-a-real-regression|the new source]], the sequence runs in order: diff the metadata, re-score the saved outputs from the last good run with today's judge setup, re-score a fixed human-labeled anchor set, then read production and anchors together. Unchanged outputs whose scores move mean the measurement moved; anchors that hold steady while production scores fall mean the product or the traffic moved. The gate then asks its questions in a fixed order: deterministic checks, anchor agreement inside the calibrated range, frozen-output repeatability, the policy boundary, and a human-review branch for the rest.

The arithmetic is blunt. In the worked example, a judge reaching 93% raw agreement on 200 anchors (20 human FAILs) still caught only 60% of real failures, with kappa 0.59 and fail precision 67%; a judge that passes everything scores 95% raw with kappa exactly 0. Raw agreement is not certification. In [[high-abstention-means-the-holdout-is-not-certifying-the-judge|the abstention note]], recalibration can lift the in-sample score while the region it certifies stays narrower than the decision it feeds, with persona reweighting lifting in-sample rho from 0.71 to 0.80 only for it to fall to rho=0.68 under leave-one-stratum-out. Together, recalibration and replay are two different instruments with two different jobs: replay asks whether the measurement moved, and the holdout asks whether the construct holds, so a score can clear one and fail the other.

Re-score the frozen last-good outputs and the anchor set before treating a score change as product news, gate on a fixed order, and route everything unattributed to human review.

## Where it comes from

- [[notes-on-llm-as-a-judge-drift-how-to-tell-it-from-a-real-regression|LLM-as-a-Judge Drift: How to Tell It From a Real Regression]]

## What this builds on

- [[high-abstention-means-the-holdout-is-not-certifying-the-judge|High abstention means the holdout is not certifying the judge]]
