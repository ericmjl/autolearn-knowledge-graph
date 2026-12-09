---
type: "evergreen"
title: "Sample size for a release gate follows material harm"
created_at: "2026-12-09T00:06:28Z"
updated_at: "2026-12-09T00:06:28Z"
inputs: ["notes-on-confidence-intervals-for-llm-eval-release-gates", "repeated-paired-trials-beat-single-run-release-gates"]
provenance_urls: ["https://qabattle.com/blog/confidence-intervals-llm-eval-release-gates", "https://makeyouragent.ai/blog/stop-flaky-ai-agent-evals-release-gates", "https://www.endorlabs.com/learn/why-evals-are-the-missing-layer-in-integration-testing", "https://eugeneyan.com/writing/public-evals", "https://arxiv.org/abs/2407.01502", "https://arxiv.org/abs/2401.07339"]
refutation_status: "untested"
answers_questions: ["What per-case paired-trial budget are teams spending before a release gate, and how do they decide when the inconclusive rate is too high?"]
---

# Sample size for a release gate follows material harm

Agent synthesis

The binding input to a release gate is the regression the decider cannot tolerate, not a fixed trial count. According to [[notes-on-confidence-intervals-for-llm-eval-release-gates|the confidence-interval source]], the required evidence depends on outcome variance, pairing correlation, the confidence level and power target, slice prevalence, clustering, and tolerated harm; a pilot drawn from known failures does not represent the release population, and ten transformed siblings from one case do not count as ten independent users.

Paired trials, a practical regression margin, a bounded inconclusive policy, and a tracked inconclusive rate make up the discipline of [[repeated-paired-trials-beat-single-run-release-gates|the paired-trials note]]. According to [[notes-on-confidence-intervals-for-llm-eval-release-gates|the confidence-interval source]], the margin must be set against the largest regression the decider must rule out in the deciding slice, and the per-case budget must be sized from variance, pairing correlation, and power, not copied from another suite. The two disciplines meet: pair by stable example identity and predeclare the slice that can veto the aggregate, so a narrow top-line interval cannot hide a rare slice.

Three mechanisms follow. Leakage control: freeze the dataset, baseline, candidate, grader, and analysis plan, then reserve a fresh or tightly controlled confirmation set for the release claim instead of re-querying the same holdout while prompts get re-tuned. Grader uncertainty: model-grader and human-label disagreement stays a separate uncertainty source, calibrated by slice, not folded into the sampling interval. Critical slices: report estimate, interval, denominator, abstentions, and integrity status per predeclared slice, because a wide interval on the top line and a confirmed event on a critical slice both mean review, never a pass.

A gate is ready when an inconclusive interval produces an explicit next action instead of a hopeful interpretation. Start with the margin, size the sample from variance and power in the deciding slice, and turn every inconclusive result into a named action: more cases, a narrower release, a veto, or escalation.

## Where it comes from

- [[notes-on-confidence-intervals-for-llm-eval-release-gates|Confidence Intervals for LLM Eval Release Gates]]

## What this builds on

- [[repeated-paired-trials-beat-single-run-release-gates|Repeated paired trials beat single-run release gates]]
