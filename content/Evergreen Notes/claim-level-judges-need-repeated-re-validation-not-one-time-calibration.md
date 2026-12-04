---
type: "evergreen"
title: "Claim-level judges need repeated re-validation, not one-time calibration"
created_at: "2026-11-25T04:02:34Z"
updated_at: "2026-11-25T04:02:34Z"
inputs: ["notes-on-reliability-without-validity-a-systematic-large-scale-evaluation-of-llm-as-a-judge-models", "claim-level-faithfulness-is-the-actionable-check-that-a-grounded-model-used-its-context"]
provenance_urls: ["https://arxiv.org/html/2606.19544v1", "https://langfuse.com/resources/engineering/rag-faithfulness-evaluation", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model"]
refutation_status: "untested"
answers_questions: ["How should the claim-level faithfulness judge be kept calibrated as the model, prompt, or retrieved-document distribution drifts over time?"]
links: [{"to": "claim-level-faithfulness-is-the-actionable-check-that-a-grounded-model-used-its-context", "rel": "extends", "why": "Note A builds on Note B's claim-level faithfulness/calibration idea and adds a new condition: repeated re-validation and release gating on validation evidence rather than one-time calibration."}]
created: "2026-11-25T04:02:34Z"
date: "2026-11-25"
---
Agent synthesis

Calibrating a faithfulness judge once and treating it as durable instrumentation is the failure this pair of sources closes. Grounding never removes hallucination, and the claim-level check that measures it inherits the judge's own limits: exact-match agreement overstates chance-corrected agreement by 33-41 percentage points, judge rankings shift by up to 14 positions across benchmarks, and test-retest reliability above 0.95 can coexist with severe position bias. A judge tuned on 20-50 human-labeled answers and reused next quarter is measuring a changed instrument. The fix is a standing validation loop, not a one-time calibration: chance-correct with Cohen's kappa, run paired AB+BA position swaps, replicate at temperature 0 with caching disabled, cross-validate on at least two benchmarks of contrasting label structure, and audit the consistency-bias paradox when test-retest tops 0.95. (see: claim-level faithfulness is the actionable check that a grounded model used its context) Run those checks whenever the model, prompt, or retrieved-document distribution changes, and gate releases on both the faithfulness score and the validation evidence, not on the score alone.

## Where it comes from

- [[notes-on-reliability-without-validity-a-systematic-large-scale-evaluation-of-llm-as-a-judge-models|Reliability without Validity: A Systematic, Large-Scale Evaluation of LLM-as-a-Judge Models Across Agreement, Consistency, and Bias]]

## What this builds on

- [[claim-level-faithfulness-is-the-actionable-check-that-a-grounded-model-used-its-context|Claim-level faithfulness is the actionable check that a grounded model used its context]]

## How it relates

- Extends [[claim-level-faithfulness-is-the-actionable-check-that-a-grounded-model-used-its-context|Claim-level faithfulness is the actionable check that a grounded model used its context]]: Note A builds on Note B's claim-level faithfulness/calibration idea and adds a new condition: repeated re-validation and release gating on validation evidence rather than one-time calibration.

## Referenced by

- Contradicted by [[monthly-calibration-cadence-with-a-quarterly-refreshed-gold-set-keeps-llm-judges-honest|Calibration cadence and snapshot pinning keep LLM judges honest over time]]: A explicitly rejects Cohen's kappa for agreement, while B prescribes Cohen's kappa for chance-correction.
- Extended by [[judge-validation-is-a-recurring-per-change-gate-not-a-launch-check|Judge validation is a recurring per-change gate plus a drift loop, not a launch check]]: Note A builds on Note B's claim that judges need repeated re-validation and adds a concrete per-change/drift-loop mechanism, acceptance band, and release-gating scope.

## Entities mentioned

- [[Entities/Concept/claim-level-judges|claim-level judges]] (Concept)
- [[Entities/Concept/consistency-bias-paradox|consistency-bias paradox]] (Concept)
- [[Entities/Concept/one-time-calibration|one-time calibration]] (Concept)
- [[Entities/Concept/standing-validation-loop|standing validation loop]] (Concept)
- [[Entities/Concept/validation-evidence|validation evidence]] (Concept)
- [[Entities/Method/paired-ab+ba-position-swaps|paired AB+BA position swaps]] (Method)
- [[Entities/Metric/cohen-s-kappa|Cohen's kappa]] (Metric)
- [[Entities/Metric/faithfulness-score|faithfulness score]] (Metric)
- [[Entities/Paper/reliability-without-validity-a-systematic-large-scale-evaluation-of-llm-as-a-judge-models-across-agreement-consistency-and-bias|Reliability without Validity: A Systematic, Large-Scale Evaluation of LLM-as-a-Judge Models Across Agreement, Consistency, and Bias]] (Paper)
