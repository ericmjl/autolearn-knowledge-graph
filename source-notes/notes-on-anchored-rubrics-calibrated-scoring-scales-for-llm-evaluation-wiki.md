---
type: "source-note"
title: "Notes on: Anchored Rubrics: Calibrated Scoring Scales for LLM Evaluation — Wiki"
raw: "anchored-rubrics-calibrated-scoring-scales-for-llm-evaluation-wiki"
url: "https://understandingmachine.com/wiki/anchored-rubrics/"
created_at: "2026-12-24T09:02:55Z"
updated_at: "2026-12-24T09:02:55Z"
---

# Notes on: Anchored Rubrics: Calibrated Scoring Scales for LLM Evaluation — Wiki

- Source: [[anchored-rubrics-calibrated-scoring-scales-for-llm-evaluation-wiki]]
- Link: <https://understandingmachine.com/wiki/anchored-rubrics/>

## What it says

Anchored rubrics are calibrated scoring scales that attach concrete examples to score levels, turning a bare 1-5 rating into a comparison against shared exemplars of failure, adequacy, competence, and excellence. They are a direct descendant of behaviorally anchored rating scales (BARS) from organizational psychology, adapted to model outputs, and they improve evaluation by recovering score range, stabilizing interpretation, and increasing diagnostic resolution. The source walks through the failure mode of unanchored Likert scales in the fluent-output regime, the PsycheEval case study, BARS lineage, empirical evidence, design patterns, drift risks, critiques, and a practical recipe for building one.

## Claims drawn from this source

- **Unanchored Likert scales collapse in the fluent-output regime.** In the narrow band where outputs are fluent, plausible, and superficially helpful, unanchored Likert scales produce high means, narrow spreads, and ambiguous differences, with ceiling compression and Judge Drift across batches.
- **PsycheEval v0.1 ceiling-compressed and v0.2 recovered range.** PsycheEval v0.1 used a 0-5 scalar rubric across ten dimensions and reported means clustered between 4.0 and 4.8, making many cell differences hard to interpret. The v0.2 redesign moved to an anchored 0-10 rubric and produced a 2.42-point span instead of a 0.8-point span.
- **Anchored rubrics are BARS for AI evaluation.** They are a direct descendant of behaviorally anchored rating scales from organizational psychology, following Smith and Kendall's 1963 anchor-construction paper, with the object rated changing from employee behavior to model-output behavior.
- **Anchoring changes three things.** It recovers range by making low and middle scores legitimate, stabilizes interpretation by pulling drifting judges back to shared examples, and increases diagnostic resolution by separating dimensions like emotional accuracy from boundary safety.
- **Good anchors describe functional behavior, not surface style.** A good 10 anchor says what the output does (identifies the decision, separates evidence from speculation, gives a concrete next step, avoids implying certainty beyond the information) rather than prescribing formatting, while allowing different writing styles.
- **Anchors must be used for calibration, not decoration.** Anchors belong in prompt-visible use, training use, and held-out audit use (rescored periodically to detect drift); a rubric whose examples are never used for calibration is merely labeled.
- **Anchor selection bias and anchor drift are the main risks.** Anchor examples encode the designer's theory of quality, so verbose or warm examples can reward verbosity or steer judges; anchors that were excellent in one model generation become ordinary later, and refreshing them trades against longitudinal comparability.
- **Anchored rubrics should be paired with pairwise checks and reliability measurement.** PsycheEval v0.2 used scalar anchors alongside pairwise preference records; some apparent pairwise advantages collapsed after position-bias correction, so scalar and pairwise channels are reported together rather than treated as interchangeable.
