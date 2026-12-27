---
type: "evergreen"
title: "False approvals and abstention coverage gate a judge's release"
created_at: "2026-12-27T07:10:03Z"
updated_at: "2026-12-27T07:10:03Z"
inputs: ["notes-on-llm-judge-calibration-measure-false-approvals-before-trusting-scores", "abstention-drift-is-the-leading-canary-for-judge-reliability-at-scale"]
provenance_urls: ["https://thomasthelliez.com/blog/llm-judge-calibration-false-approvals/", "https://arxiv.org/html/2606.00093", "https://arxiv.org/html/2611.09291v1", "https://mlflow.org/articles/llm-judge-calibration/", "https://hamel.dev/blog/posts/decision-model-evals/", "https://hamel.dev/blog/posts/evals/", "https://arxiv.org/abs/2407.01502"]
refutation_status: "untested"
answers_questions: ["How do judges abstain in production, and what does abstention coverage cost in quality and latency?"]
---

# False approvals and abstention coverage gate a judge's release

Agent synthesis

Judge qualification fails when it measures agreement alone: an instrument can match human reviewers on ~97% of decided cases while approving 40% of the outputs those reviewers call unacceptable. A passing release gate must cover the failure mode it exists to catch, so qualification measures conditional false approvals, the unacceptable share of passes, and abstention coverage, each against a frozen, independently labeled sample.

In [[notes-on-llm-judge-calibration-measure-false-approvals-before-trusting-scores|the new source]], a synthetic 1,000-draft set makes the error visible. 950 drafts satisfy the criterion and 50 violate it; the judge decides on 980 cases, agrees 950 times (96.94%), and passes 20 of the 50 unacceptable drafts (40% false approvals conditional on an unacceptable output). The same table gives the contamination rate: 20 of 950 accepted drafts are unacceptable, 2.11%. Coverage reads 98% of all cases, yet the judge abstains on 20% of unacceptable ones, so total coverage hides where the manual work accumulates.

The zero-error bound shows what counts as evidence. With zero false approvals observed in 20 unacceptable cases, the exact one-sided 95% upper confidence limit is ~13.91%; 60 cases give 4.87% and 299 give 0.997%, and the denominator is unacceptable cases, never total drafts. Abstention is an unresolved case, not successful review: for a draft that requires the check before release, abstention preserves the hold or routes to a qualified reviewer, and an all-abstaining judge has no decision coverage at all.

The [[abstention-drift-is-the-leading-canary-for-judge-reliability-at-scale|abstention-drift note]] treats a rising abstention share as the canary for judge reliability at scale: coverage at gamma pins full-set accuracy only to an interval as wide as 1 - gamma, so a judge answering 60% of cases at 0.90 covered accuracy certifies only 0.54 on the full set. Qualifying on a frozen reference set with abstention coverage reported beside the error rate gives that canary a release-time counterpart: the gate can fail, and the queue that routes to it is a budgeted capacity, not an incident queue. Routing every difficult case to an overloaded queue merely relocates the failure, which is why the human-review capacity model belongs in the qualification record rather than in the dashboard.

Start qualification with the criterion fixed and the evidence frozen, report conditional false approvals, contamination, and abstention coverage as separate numbers, set the zero-error bound against the actual consequence of a miss, and budget human-review capacity before admitting more work to the judge.

## Where it comes from

- [[notes-on-llm-judge-calibration-measure-false-approvals-before-trusting-scores|LLM Judge Calibration: Measure False Approvals Before Trusting Scores]]

## What this builds on

- [[abstention-drift-is-the-leading-canary-for-judge-reliability-at-scale|Abstention drift is the leading canary for judge reliability at scale]]
