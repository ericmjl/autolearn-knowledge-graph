---
type: "source-note"
title: "Notes on: LLM-as-Judge Drift: When Your Evaluator Upgrades and All Your Numbers Move - TianPan.co"
raw: "llm-as-judge-drift-when-your-evaluator-upgrades-and-all-your-numbers-move-tianpan-co"
url: "https://tianpan.co/blog/2026/04/23/llm-judge-drift-evaluator-upgrade-phantom-regression"
created_at: "2026-12-02T00:02:05Z"
updated_at: "2026-12-02T00:02:05Z"
created: "2026-12-02T00:02:05Z"
date: "2026-12-02"
---
- Archived full text: [[llm-as-judge-drift-when-your-evaluator-upgrades-and-all-your-numbers-move-tianpan-co|Full archived text, with credits]]
- Link: <https://tianpan.co/blog/2026/04/23/llm-judge-drift-evaluator-upgrade-phantom-regression>

## What it says

An LLM-as-judge pipeline runs two clocks, not one: the candidate clock ticks on prompt edits, rebuilds, and pin rotations, and the judge clock ticks on vendor behavioral refreshes that ship without a version bump. Score deltas across either clock stop measuring the same thing, so a dashboard flattens two different measurements into one line. According to the article, drift is directional (self-preference, family bias, positional/length bias all shift at once on an upgrade), phantom wins are worse than phantom regressions, and the fix is boring discipline: pin judges by snapshot ID, version judge metadata as a first-class column, and re-check judge-vs-judge on a weekly stratified sample with threshold-based alerting.

## Claims drawn from this source

- **Two clocks, not one.** The candidate clock ticks on prompt edits, index rebuilds, and model pin rotations; the judge clock ticks on vendor behavioral refreshes that increasingly ship without a version bump, because providers treat quality improvements to production aliases as non-breaking. A 4.2 in January and 4.4 in March describe two differently trained judges about two differently iterated candidates, not a real improvement.
- **Judge drift is directional, not Gaussian noise.** Self-preference bias makes judges score familiar-looking (low-perplexity) text higher regardless of who wrote it, so a judge upgrade re-weights what counts as familiar and scores climb. Family bias (scoring own-family outputs higher) and positional/length biases (primacy, recency, length preference) also re-weight on every upgrade, with no vendor changelog describing what moved.
- **Phantom wins are worse than phantom regressions.** A judge upgrade that raises scores gets treated as confirmation of a shipped prompt change; the team ships, and two months later user complaints spike on the behavior the judge stopped penalizing. Uncorrelated judge-update-plus-score-movement should trigger a calibration rerun, not shipment either way.
- **Pin the baseline judge by snapshot ID, not alias.** Every eval run records the judge's model ID, temperature, system prompt hash, and rubric version alongside the candidate's identifiers; score comparisons across time must match on judge identity or the delta is unspecified, not zero. When re-pinning, run old and new judges on the same data in parallel, measure per-category agreement, rebase on high-agreement categories, and freeze low-agreement ones as drift zones.
- **Calibrate judge-vs-judge weekly on a stratified sample.** Run an independent judge (ideally a different model family and provider) on a sampled slice of the traces the primary judge scores. A reasonable cadence is weekly on a fixed stratified sample with threshold-based alerting: agreement above the pre-registered floor keeps shipping, agreement below the floor freezes eval-driven decisions until triage completes.
- **Read every disagreement, never average it away.** Every primary-vs-calibration-judge disagreement is a trace. Usually one of three things is true: the rubric is ambiguous (fix the rubric), one judge carries a bias the other lacks (document it), or the traces sit on a genuine boundary (mark the category high-variance and require human review). None of them is 'upgrade the judge.'
- **Judge metadata must be a first-class eval column.** The eval runner refuses to write a score row without a fully-qualified judge record: model ID with snapshot date, temperature, decoding parameters, rubric version hash, and the few-shot examples active at judgment time. Dashboards filter by judge identity and refuse to draw lines through judge discontinuities.
- **Kappa and alpha mislead; use AC2 or rank correlations.** Cohen's Kappa and Krippendorff's Alpha misbehave in the skewed score distributions typical of production evals; Gwet's AC2 is more robust to that skew. Spearman and Kendall rank correlations sidestep the rubric-boundary problem by answering whether two judges order traces the same way.

## Entities mentioned

- [[Entities/Concept/judge-drift|judge drift]] (Concept)
- [[Entities/Concept/judge-metadata|Judge metadata]] (Concept)
- [[Entities/Concept/phantom-regressions|phantom regressions]] (Concept)
- [[Entities/Concept/phantom-win|phantom win]] (Concept)
- [[Entities/Method/calibrate-judge-vs-judge-weekly|Calibrate judge-vs-judge weekly]] (Method)
- [[Entities/Method/llm-as-a-judge|LLM-as-a-judge]] (Method)
- [[Entities/Method/pin-the-baseline-judge-by-snapshot-id|Pin the baseline judge by snapshot ID]] (Method)
- [[Entities/Metric/cohen-s-kappa|Cohen's kappa]] (Metric)
- [[Entities/Metric/gwet-s-ac2|Gwet's AC2]] (Metric)
- [[Entities/Metric/kendall|Kendall]] (Metric)
- [[Entities/Metric/krippendorff-s-alpha|Krippendorff's alpha]] (Metric)
- [[Entities/Metric/spearman|Spearman]] (Metric)
