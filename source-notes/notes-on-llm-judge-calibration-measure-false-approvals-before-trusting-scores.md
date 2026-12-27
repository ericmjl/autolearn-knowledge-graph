---
type: "source-note"
title: "Notes on: LLM Judge Calibration: Measure False Approvals Before Trusting Scores"
raw: "llm-judge-calibration-measure-false-approvals-before-trusting-scores"
url: "https://thomasthelliez.com/blog/llm-judge-calibration-false-approvals/"
created_at: "2026-12-27T07:03:14Z"
updated_at: "2026-12-27T07:03:14Z"
---

# Notes on: LLM Judge Calibration: Measure False Approvals Before Trusting Scores

- Source: [[llm-judge-calibration-measure-false-approvals-before-trusting-scores]]
- Link: <https://thomasthelliez.com/blog/llm-judge-calibration-false-approvals/>

## What it says

The source argues that an LLM judge's headline agreement rate answers the wrong operational question, and that qualification must measure what the judge does with unacceptable outputs: false approvals, contamination of the accepted set, and abstention coverage. The author walks through a synthetic example (950 of 1000 drafts acceptable, 20/50 unacceptable false approvals, 2.11% unacceptable share of passes, 98% decision coverage), shows that a high agreement score coexists with 40% false approvals, and lays out coverage, sampling, and confidence-bound requirements before a release decision.

## Claims drawn from this source

- **A judge can agree with reviewers on ~97% of decided cases while approving 40% of outputs they judge unacceptable.** The synthetic example counts 950 of 1000 drafts as acceptable; the judge decides on 980 cases and agrees 950 times (96.94% agreement), yet passes 20 of the 50 unacceptable drafts (40% false approvals conditional on an unacceptable output), while a judge that always passed would already achieve 95% agreement on that imbalanced sample.
- **Reporting total coverage hides where manual work accumulates.** The judge decides on 98% of all cases but abstains on 20% of unacceptable ones; reporting only total coverage hides whether apparent improvement came from recognizing errors or from declining difficult cases, and hides where manual work accumulates.
- **Keep the false-approval quantities separate.** The conditional rate (false approvals given unacceptable), the contamination rate (unacceptable given pass, 20/950 = 2.11%) are different questions; the contamination rate depends on the prevalence and composition of failures in the evaluated population, so a challenge set cannot directly estimate production rates.
- **Abstention must be a designed outcome, not a silent failure.** Three outcomes are defined: pass, fail, abstain. Missing policy context must not default to pass; invalid JSON, timeouts and exceptions produce an unresolved evaluation with the cause recorded separately from semantic abstention; every attempted case is counted so a dashboard cannot silently drop parser failures.
- **Zero observed false approvals still needs a sample size.** With zero observed false approvals in 20 unacceptable cases, the exact one-sided 95% upper confidence limit is ~13.91%; 60 cases give ~4.87%; 299 cases give 0.997%, and that is the denominator, not 299 total drafts.
- **Abstention must preserve the hold or route to a qualified reviewer.** Abstention is an unresolved case, not successful review; for a draft that requires the check before release, abstention must preserve the hold or route to a qualified reviewer, and a separate mandatory business review remains mandatory regardless of the judge's result.
- **Qualification expires when the measurement changes.** Changes to the judge model, rubric, input evidence, parser, retry rule, or the scored application are reasons to assess and rerun the affected qualification slices; production sampling must cover passes, failures and abstentions independently so reviewing only flagged cases never reveals the violations the judge approves.
- **Release decisions must be narrowly scoped.** The release decision should be written in one sentence: this frozen judge is qualified to evaluate this criterion on this evidence and population with these measured errors and unresolved cases; a high agreement score is not yet a reason to trust the passes.
