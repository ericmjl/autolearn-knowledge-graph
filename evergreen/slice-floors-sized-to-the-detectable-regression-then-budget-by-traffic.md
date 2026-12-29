---
type: "evergreen"
title: "Slice floors sized to the detectable regression, then budget by traffic"
created_at: "2026-12-29T23:06:54Z"
updated_at: "2026-12-29T23:06:54Z"
inputs: ["notes-on-stratified-eval-sets-for-rare-high-risk-cases-sourcex", "recency-sliced-scores-expose-the-drift-the-aggregate-hides"]
provenance_urls: ["https://sourcex.si/ai-data/evaluation/stratified-eval-sets-rare-high-risk-cases", "https://tianpan.co/blog/2026-05-17-eval-set-staleness-frozen-photograph", "https://tianpan.co/blog/2026-07-02-your-users-drift-while-your-model-stands-still", "https://oneuptime.com/blog/post/2026-08-31-maintain-stale-llm-golden-dataset/view", "https://builder.aws.com/content/3H8qTeKHyPXyLX8Nf8HTElUBZJR/a-practitioners-guide-to-llm-as-a-judge-calibration-on-amazon-bedrock", "https://arxiv.org/html/2605.29442v1", "https://arxiv.org/abs/2401.07339", "https://addyosmani.com/blog/ai-coding-workflow/", "https://alignment.anthropic.com/2026/agentic-misalignment-summer-2026/", "https://www.ratkonikolic.com/p/evaluation-how-do-you-know-any-of", "https://arxiv.org/html/2604.22891v4", "https://langfuse.com/resources/engineering/rag-faithfulness-evaluation", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model", "https://www.shiftquality.com/post/tutorial-6-monitor-for-prompt-drift"]
refutation_status: "untested"
answers_questions: ["When recency-sliced eval scores reveal drift, what does the fix look like for rare guardrail failures, which skew and do not drift the same way quality scores do?"]
---

# Slice floors sized to the detectable regression, then budget by traffic

Agent synthesis

Rare high-risk slices hide in the aggregate, so the fix is a floor sized to the regression the gate must catch, not a round example count. According to [[notes-on-stratified-eval-sets-for-rare-high-risk-cases-sourcex|the stratified-set source]], a 0.4% high-risk slice yields about eight examples in a 2,000-example set, and eight examples cannot distinguish a 90% pass rate from a 70% one; near a 90% pass rate, the half-width of a 95% interval runs ±8 points at n=50, ±6 at n=100, ±4 at n=200 and ±3 at n=400, and detecting a change between two versions needs roughly 12 points at n=100 per slice. The allocation that works funds every gated slice to its floor first, then spreads the remainder roughly by traffic share; Neyman allocation still starves rare slices, so it fits the remainder, if at all.

Recency slicing and risk stratification answer different questions. In [[recency-sliced-scores-expose-the-drift-the-aggregate-hides|the recency-sliced evergreen]], drift becomes a visible number: 94% on examples added a year ago against 73% on last month's. Risk stratification answers how much of the set to protect before drift starts. Small slices break the usual interval math: CLT intervals run too narrow below a few hundred datapoints, so Wilson or Clopper-Pearson intervals or a Bayesian beta-binomial posterior belong on the rare slices, and zero failures in 60 examples still bounds the failure rate at only 5% by the rule of three. A slice with 40 examples can gate on catastrophic failure only, and the release criteria should say so explicitly.

Report three numbers and keep them apart. The traffic-weighted score estimates production quality; the unweighted pooled score describes the set and should not be compared across set versions; per-slice scores with intervals are what the release gate reads. The gate specification fixes the metric, threshold, interval method, baseline and the action on a miss before the candidate model runs. Rare-slice items get double-labeled with adjudication because Northcutt and colleagues estimate at least 3.3% average label error across widely used test sets, and two wrong gold labels in a 60-example slice move the pass rate by more than 3 points. Keep the slices current on a fixed cadence and whenever a new incident class appears, and let every new production failure enter as a regression fixture immediately (see: [[notes-on-stratified-eval-sets-for-rare-high-risk-cases-sourcex|the rare-slice floor arithmetic]]). Fund rare slices to a floor derived from the detectable regression, fix the gate in writing before the candidate run, and report per-slice scores with intervals instead of one blended number.

## Where it comes from

- [[notes-on-stratified-eval-sets-for-rare-high-risk-cases-sourcex|Stratified Eval Sets for Rare High-Risk Cases | SourceX]]

## What this builds on

- [[recency-sliced-scores-expose-the-drift-the-aggregate-hides|Recency-sliced scores expose the drift the aggregate hides]]
