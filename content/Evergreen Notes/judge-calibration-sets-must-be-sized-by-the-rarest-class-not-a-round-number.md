---
type: "evergreen"
title: "Judge calibration sets must be sized by the rarest class, not a round number"
created_at: "2026-12-01T23:01:50Z"
updated_at: "2026-12-01T23:01:50Z"
inputs: ["notes-on-calibration-set-size-for-llm-as-judge-when-50-traces-is-enough-and-when-200-is-mandatory", "frozen-reference-sets-and-scheduled-re-checks-keep-drifting-judges-honest"]
provenance_urls: ["https://dev.to/maya_andersson_dev/calibration-set-size-for-llm-as-judge-when-50-traces-is-enough-and-when-200-is-mandatory-d1d", "https://www.tekstream.com/blog/llm-as-a-judge-calibration-ai-quality/", "https://builder.aws.com/content/3H8qTeKHyPXyLX8Nf8HTElUBZJR/a-practitioners-guide-to-llm-as-a-judge-calibration-on-amazon-bedrock", "https://arxiv.org/html/2605.29442v1", "https://arxiv.org/abs/2401.07339", "https://addyosmani.com/blog/ai-coding-workflow/", "https://alignment.anthropic.com/2026/agentic-misalignment-summer-2026/"]
refutation_status: "untested"
answers_questions: ["What does a cheap frozen-reference drift cadence actually look like, and how many labeled examples per cycle are enough?"]
created: "2026-12-01T23:01:50Z"
date: "2026-12-01"
---
Agent synthesis

Judge calibration sets must be sized by the rarest class, not a round number. A 5-class Likert scale spreads marginals thin across cells and gives kappa 0.47 with an interval too wide to ship on, while decomposing the same traces into three balanced binary criteria gives kappa 0.78 on 50 examples. Roughly balanced binary criteria with no heavy tail need about 50 stratified traces, but a rare-but-expensive class at 6 percent base rate needs 200 or more, because 50 traces contains only three minority examples in expectation and kappa's denominator collapses as chance agreement approaches 1. Stratify across weekly time windows, oversample rare classes, and treat any kappa outside last week's interval as a drift signal, not sampling noise.

The mechanism is the chance-correction denominator. Cohen's kappa is (p_o - p_e)/(1 - p_e), and p_e is a function of the label marginals. When one class is rare, p_e pushes close to 1, the denominator collapses toward zero, and kappa becomes a ratio of two small numbers. Small per-class counts also make the reported precision untrustworthy, since the normal approximation fails exactly when n is small or the proportion near 0 or 1; a Wilson interval stays inside [0, 1]. The sizing question is therefore not how many traces to label but how many minority-class examples to estimate this class well enough to act on.

This sharpens the frozen-reference drift note: according to that evergreen, the judge must be re-checked on a schedule and agreement decays through five drift modes; according to this source, the arithmetic behind that cadence is 50 stratified traces for balanced binary criteria, 200 to 400 for a 6 percent minority class, interval width instead of the kappa point estimate as the number to watch, and weekly stratified sampling with rare-class oversampling over any fixed round size. A green quality SLO on an uncalibrated judge is a convincing simulation of a quality program (see: frozen reference sets and scheduled re-checks keep drifting judges honest).

Split ordinal judge scales into balanced binary criteria, size the set by the rarest class you care about (roughly 20 minority examples divided by the base rate), report Wilson intervals and bootstrap kappa bands, stratify weekly with rare-class oversampling, and alert on movement outside last week's interval.

## Where it comes from

- [[notes-on-calibration-set-size-for-llm-as-judge-when-50-traces-is-enough-and-when-200-is-mandatory|Calibration set size for LLM-as-judge: when 50 traces is enough and when 200 is mandatory]]

## What this builds on

- [[frozen-reference-sets-and-scheduled-re-checks-keep-drifting-judges-honest|Frozen reference sets and scheduled re-checks keep drifting judges honest]]

## Entities mentioned

- [[Entities/Concept/5-class-likert-scale|5-class Likert scale]] (Concept)
- [[Entities/Concept/6-percent-minority-class|6 percent minority class]] (Concept)
- [[Entities/Concept/chance-correction-denominator|chance-correction denominator]] (Concept)
- [[Entities/Concept/fixed-round-size|fixed round size]] (Concept)
- [[Entities/Concept/normal-approximation|normal approximation]] (Concept)
- [[Entities/Concept/quality-slo|quality SLO]] (Concept)
- [[Entities/Method/balanced-binary-criteria|balanced binary criteria]] (Method)
- [[Entities/Method/kappa|kappa]] (Method)
- [[Entities/Method/rare-class-oversampling|rare-class oversampling]] (Method)
- [[Entities/Method/weekly-stratified-sampling|weekly stratified sampling]] (Method)
- [[Entities/Method/wilson-interval|Wilson interval]] (Method)
- [[Entities/Metric/interval-width|interval width]] (Metric)
