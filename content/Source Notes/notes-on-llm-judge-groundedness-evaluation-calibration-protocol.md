---
type: "source-note"
title: "Notes on: LLM Judge Groundedness Evaluation Calibration Protocol"
raw: "llm-judge-groundedness-evaluation-calibration-protocol"
url: "https://reliablecontext.com/articles/llm-judge-groundedness-calibration-protocol"
created_at: "2026-12-04T04:01:47Z"
updated_at: "2026-12-04T04:01:47Z"
created: "2026-12-04T04:01:47Z"
date: "2026-12-04"
---
- Archived full text: [[llm-judge-groundedness-evaluation-calibration-protocol|Full archived text, with credits]]
- Link: <https://reliablecontext.com/articles/llm-judge-groundedness-calibration-protocol>

## What it says

The Reliable Context 2026 protocol makes an LLM groundedness judge a release instrument rather than a vibes-based score. It defines a four-class error taxonomy (supported, contradicted, insufficient, answerable-but-abstained), builds a local calibration set with controlled answer-causal contradictions, freezes and blinds everything, crosses every candidate judge with every frozen answer, and reports per-class error bounds, confidence calibration, and coverage-versus-human-review curves instead of one average. A judge that cannot meet the locally chosen bounds is unsuitable as a gate, and recalibration is mandatory after material judge, generator, population, label-policy, or drift changes.

## Claims drawn from this source

- **Calibrate on the organization's own costly errors before using a judge as a release gate.** An LLM groundedness judge is fit to block a retrieval-augmented generation release only after calibrated on the organization's own answers, evidence, policies, and costly errors. The release decision should be framed as a classifier with explicit false-negative, false-positive, and abstention costs, not as a single average score.
- **Use four operating labels that keep costly failure modes separate.** Supported (every material claim follows from evidence), contradicted (at least one material claim conflicts with evidence), insufficient (claims exceed evidence without a direct contradiction), and answerable-but-abstained (evidence supports an answer but the generator declines). Keeping abstention separate prevents a conservative generator from looking perfectly grounded by declining every question.
- **Intervene with one controlled answer-causal contradiction.** The calibration set should preserve naturally occurring cases and add one controlled answer-causal contradiction while retaining the original evidence. Useful perturbation strata include entity substitution, quantity substitution, relation reversal, negation, evidence removal, and distractor retention.
- **Cross every candidate judge with the same frozen answers.** Raw diagonal comparisons (each model judging its own answers) confound generator behavior with judge behavior. The calibration run must cross every judge with every frozen candidate answer, with comparisons paired by answer and uncertainty clustered by source case.
- **A release gate needs per-class metrics, intervals, calibration, and a human-review path.** The gate should require per-class precision, recall, and specificity, Wilson or cluster-bootstrap confidence intervals, a reliability diagram for any confidence score, and a coverage-versus-human-review curve. Low-confidence or out-of-scope cases go to people.
- **Hold out a final set and fix thresholds before final evaluation.** The labeling workflow freezes evidence, segments material claims, blinds two labelers, requires rationales, adjudicates disagreements, locks the reference set, and holds out a final set. Do not tune the judge prompt or threshold on the release-test partition.
- **Recalibrate after material changes.** Recalibration is required after a judge change (new model, prompt, rubric, decoding setting), a generator change, a population change, a label-policy change, or observed drift (confidence distribution, abstention rate, disagreement rate, or audited error moves past a control limit). A scheduled frozen-set replay detects degradation even without a declared change.
- **Public benchmarks are challenge sets, not substitutes for local calibration.** Public groundedness benchmarks (GroUSE with 144 unit tests across seven failure modes, FaithEval with 4,900 problems, GaRAGe with more than 35,000 passages) help reveal missing strata, but they cannot encode local evidence permissions, source forms, generator behavior, or false-negative cost. The July 2026 Eval-Pair Matrix study used 300 records, 897 labeled outputs, 2,683 verdicts, and 275 fully validated records, and its paired same-model recall effect was -0.5 percentage points with a 95% cluster-bootstrap CI from -2.7 to +1.7 points.

## Entities mentioned

- [[Entities/Concept/llm-groundedness-judge|LLM groundedness judge]] (Concept)
- [[Entities/Concept/release-gate|Release gate]] (Concept)
- [[Entities/Concept/vibes-based-score|vibes-based score]] (Concept)
- [[Entities/Method/cluster-bootstrap|cluster-bootstrap]] (Method)
- [[Entities/Method/controlled-answer-causal-contradiction|controlled answer-causal contradiction]] (Method)
- [[Entities/Method/wilson|Wilson]] (Method)
- [[Entities/Dataset/calibration-set|calibration set]] (Dataset)
- [[Entities/Dataset/grouse|GroUSE]] (Dataset)
- [[Entities/Dataset/public-groundedness-benchmarks|public groundedness benchmarks]] (Dataset)
- [[Entities/Metric/per-class-metrics|per-class metrics]] (Metric)
- [[Entities/Metric/recall|recall]] (Metric)
- [[Entities/Paper/eval-pair-matrix|Eval-Pair Matrix]] (Paper)
