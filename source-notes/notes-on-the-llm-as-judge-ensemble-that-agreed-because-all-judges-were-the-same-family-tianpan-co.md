---
type: "source-note"
title: "Notes on: The LLM-as-Judge Ensemble That Agreed Because All Judges Were the Same Family - TianPan.co"
raw: "the-llm-as-judge-ensemble-that-agreed-because-all-judges-were-the-same-family-tianpan-co"
url: "https://tianpan.co/blog/2026-06-03-the-llm-judge-ensemble-that-agreed-because-all-judges-were-the-same-family"
created_at: "2026-12-15T14:02:24Z"
updated_at: "2026-12-15T14:02:24Z"
---

# Notes on: The LLM-as-Judge Ensemble That Agreed Because All Judges Were the Same Family - TianPan.co

- Source: [[the-llm-as-judge-ensemble-that-agreed-because-all-judges-were-the-same-family-tianpan-co]]
- Link: <https://tianpan.co/blog/2026-06-03-the-llm-judge-ensemble-that-agreed-because-all-judges-were-the-same-family>

## What it says

The article argues that an LLM judge ensemble drawn from a single model family reports intra-family consistency, not inter-judge reliability: the same training corpora, post-training preferences, and stylistic priors make same-family judges agree at high rates even when the candidate model is over-rated. Self-preference adds roughly 10-25 percent uniform bias when the same model is judge and candidate, and family bias survives even when the specific checkpoint differs. The fix is cross-family sampling: one judge per family, a composition policy forbidding all-same-family ensembles, aggregation over families (weighted vote or strict unanimity with human review), position-swap discipline, and calibration of the aggregate against human gold sets with per-family bias reported as standing metadata.

## Claims drawn from this source

- **A three-judge ensemble of same-family judges is one judge with three prompts attached.** The authors write that an ensemble of three rubric variants of GPT-4 is not three samples from 'reasonable graders' but three samples from 'GPT-4 reading slightly different rubrics', so the 0.83 inter-judge alpha measures intra-family consistency, not inter-rater reliability.
- **Self-preference adds roughly 10 to 25 percent uniform bias.** The article cites multiple studies finding that using the same model as judge and candidate adds roughly 10 to 25 percent uniform bias, and that family bias, the same effect slightly weaker, survives even when the checkpoint differs but the lineage matches.
- **High agreement among same-family judges is bounded below by family coherence.** The authors argue that an all-same-family ensemble's agreement rate is bounded below by family coherence, so a high Krippendorff's alpha does not tell you the judgments are correct.
- **Cross-family sampling is the anchor, not optional.** The 2026 default ensemble looks like one judge from Anthropic, one from OpenAI and one from Google; one judge from a different family than the candidate is the minimum viable independence, and a composition policy should forbid all-one-family ensembles and majority-strength self-family ensembles.
- **Aggregation becomes load-bearing across families.** Majority vote across three same-family judges is a no-op, but across families majority vote lets a single family be overruled; weighted vote from per-family calibration against a human gold set or a strict-all-three-agree rule with human review on disagreement are both defensible.
- **Position-swap discipline composes with cross-family aggregation.** Running A-then-B and B-then-A orderings and counting the verdict only when both agree catches more positional bias than any other single fix.
- **Ensemble-vs-human agreement is the harder number.** The 0.6 'substantial agreement' threshold applies to the ensemble-versus-human comparison, not the inter-judge comparison, and per-family bias on the human-judged sample must be reported as standing metadata for the eval to be interpretable.
- **A written composition policy is the cheapest defensible discipline.** The policy forbids all-one-family ensembles, requires the candidate's family to be a minority, mandates inter-judge agreement alongside ensemble-vs-human agreement on a periodic gold set, and costs roughly a few thousand dollars per month in extra inference.
