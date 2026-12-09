---
type: "evergreen"
title: "A judge gate must treat a provider refresh as a new instrument"
created_at: "2026-12-06T20:13:04Z"
updated_at: "2026-12-06T20:13:04Z"
inputs: ["notes-on-llm-as-judge-drift-when-your-evaluator-upgrades-and-all-your-numbers-move-tianpan-co-6f0943", "uncalibrated-judges-may-comment-but-must-never-block-the-merge"]
provenance_urls: ["https://tianpan.co/blog/2026-04-23-llm-judge-drift-evaluator-upgrade-phantom-regression", "https://pnakhat.com/writing/llm-judge-calibration-ci.html", "https://builder.aws.com/content/3H8qTeKHyPXyLX8Nf8HTElUBZJR/a-practitioners-guide-to-llm-as-a-judge-calibration-on-amazon-bedrock", "https://arxiv.org/html/2605.29442v1", "https://arxiv.org/abs/2401.07339", "https://addyosmani.com/blog/ai-coding-workflow/", "https://alignment.anthropic.com/2026/agentic-misalignment-summer-2026/", "https://www.ratkonikolic.com/p/evaluation-how-do-you-know-any-of", "https://arxiv.org/html/2604.22891v4", "https://langfuse.com/resources/engineering/rag-faithfulness-evaluation", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model"]
refutation_status: "untested"
answers_questions: ["How frequently should a production LLM judge be re-calibrated, and what does the gate do when provider snapshots change under a stable marketing name?"]
links: [{"to": "a-calibrated-judge-gates-only-the-decisions-its-measured-precision-supports", "rel": "extends", "why": "B takes A’s broader recalibration trigger and adds the provider-refresh/drift-layer mechanism."}]
---

# A judge gate must treat a provider refresh as a new instrument

Agent synthesis

A judge gate must treat a provider refresh as a new instrument, not a quiet update to the old one. According to [[notes-on-llm-as-judge-drift-when-your-evaluator-upgrades-and-all-your-numbers-move-tianpan-co-6f0943|the drift source]], the judge has its own clock: the candidate clock ticks when a prompt changes, but the judge clock ticks when a vendor issues a behavioral refresh, a change that increasingly ships without a version bump because providers treat quality improvements to production aliases as non-breaking. A 4.2 in January and a 4.4 in March are two differently trained judges about two differently iterated candidates, not a real improvement. The mechanism is directional, not zero-mean noise: self-preference rewards text that looks familiar, family bias rewards the candidate's own lineage, and positional and length biases re-weight all at once with no vendor changelog describing what moved.

The promotion path comes from [[uncalibrated-judges-may-comment-but-must-never-block-the-merge|the sampled gate note]]: a candidate judge is advisory, PR comments and dashboards, until it passes a calibration gate for the rubric and corpus it grades, and it becomes merge-blocking only after that gate. The new contribution is the drift layer underneath the gate. According to [[notes-on-llm-as-judge-drift-when-your-evaluator-upgrades-and-all-your-numbers-move-tianpan-co-6f0943|the drift source]], every eval run must record the judge's model ID with snapshot date, temperature, decoding parameters, rubric version hash, and few-shot examples as a first-class column, and score comparisons must refuse to draw a line through a judge-version discontinuity. The pinning is operational: pin by snapshot ID, not alias, run the old pinned judge and the new candidate in parallel on the same dataset, measure per-category agreement, rebase high-agreement categories with a discontinuity annotation, and freeze low-agreement ones as known drift zones.

The cadence is the operational core. A weekly judge-vs-judge re-check runs an independent judge, ideally a different family and provider, over a fixed stratified sample of the same traces the primary judge scores. Agreement above a pre-registered floor keeps shipping; agreement below the floor freezes eval-driven decisions until disagreement triage completes. Disagreement is read trace by trace: the rubric is ambiguous, one judge carries a bias the other does not, or the traces sit on a genuine boundary that needs human review. Gwet's AC2 or Spearman and Kendall rank correlations track agreement better than Cohen's kappa or Krippendorff's alpha on skewed production distributions. When a dashboard number moves after a judge refresh in either direction, the first question is "did the ruler change?", and uncorrelated judge-update-plus-score-movement triggers a re-calibration, not a ship.

Read together with [[uncalibrated-judges-may-comment-but-must-never-block-the-merge|the sampled gate note]], the merge gate gains a drift-aware state machine: advisory at onboarding, calibrated after the gate, frozen when the weekly re-check drops below the floor, demoted when the snapshot changes under a stable marketing name. The invariant stays sacred: a calibrated judge that likes a transcript cannot excuse a double refund. Pin the judge, gate the merge on the pinned state, and treat the phantom win the same as the phantom regression.

## Where it comes from

- [[notes-on-llm-as-judge-drift-when-your-evaluator-upgrades-and-all-your-numbers-move-tianpan-co-6f0943|LLM-as-Judge Drift: When Your Evaluator Upgrades and All Your Numbers Move - TianPan.co]]

## What this builds on

- [[uncalibrated-judges-may-comment-but-must-never-block-the-merge|Uncalibrated judges may comment but must never block the merge]]

## How it relates

- Extends [[a-calibrated-judge-gates-only-the-decisions-its-measured-precision-supports|A calibrated judge gates only the decisions its measured precision supports]]: B takes A’s broader recalibration trigger and adds the provider-refresh/drift-layer mechanism.
