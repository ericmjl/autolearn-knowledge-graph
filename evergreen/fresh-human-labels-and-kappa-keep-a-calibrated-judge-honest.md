---
type: "evergreen"
title: "Fresh human labels and kappa keep a calibrated judge honest"
created_at: "2026-12-10T09:15:37Z"
updated_at: "2026-12-10T09:15:37Z"
inputs: ["notes-on-llm-as-a-judge-fails-when-the-rubric-can-drift-selfship", "judge-bias-audits-convert-a-biased-oracle-into-a-calibrated-instrument"]
provenance_urls: ["https://selfship.ai/blog/llm-as-a-judge/", "https://tianpan.co/blog/2026/04/27/llm-judge-bias-audit-length-position-format", "https://arxiv.org/html/2604.22891v4", "https://langfuse.com/resources/engineering/rag-faithfulness-evaluation", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model"]
refutation_status: "untested"
answers_questions: ["How do you audit judge bias when the eval task itself drifts over time, and what keeps the bias floor from silently rising?"]
---

# Fresh human labels and kappa keep a calibrated judge honest

Agent synthesis

A calibrated judge stays calibrated only when someone re-measures it against fresh human labels with chance-corrected agreement, not the exact-match headline, and the audit keeps running as the eval task drifts.

The mechanism comes from [[notes-on-llm-as-a-judge-fails-when-the-rubric-can-drift-selfship|the calibration source note]]: the same criteria handed back with different boundaries is execution drift, a fluent rationale is not a span in the input, and a model's notion of a 3 is not a rater's notion of a 3. On the 21-judge cohort, exact match overstates Cohen's kappa by 33.8 to 41.2 points on MT-Bench, and the best chance-corrected judge (0.849 exact match) still sat at 0.511 kappa, so a headline that reads 85% agreement is a kappa near 0.5. The consistency-bias paradox shows reproducibility is the wrong check: Qwen 3 8B reached 0.992 test-retest reliability with 0.192 position bias, and Gemini 2.5 Flash reached 0.988 with 0.125. Stability passes. Swapping the order of the two answers is the check that catches the failure.

The gate built by [[judge-bias-audits-convert-a-biased-oracle-into-a-calibrated-instrument|the sampled audit note]] enforces the same shape at design time: length-controlled pairs, position-swapped controls, and format-stripped comparisons, with discriminability and self-preference thresholds. According to [[notes-on-llm-as-a-judge-fails-when-the-rubric-can-drift-selfship|the calibration source note]], the gate decays: calibration on last quarter's scores goes stale silently when the product changes, and percent agreement hides the gap between the judge's notion of good and the outcome the business counts, so a judge can match a human on "was this answer good" while missing whether the user got the job done.

The synthesis is that the audit must move with the task. Keep the rubric versioned like a schema, force every verdict to cite a span, report kappa next to exact match, run pairwise comparisons in both orders, and let the audit hold fresh human labels of the outcome the team actually regresses. (see: [[judge-bias-audits-convert-a-biased-oracle-into-a-calibrated-instrument|judge bias audits convert a biased oracle into a calibrated instrument]])

## Where it comes from

- [[notes-on-llm-as-a-judge-fails-when-the-rubric-can-drift-selfship|LLM as a Judge Fails When the Rubric Can Drift · Selfship]]

## What this builds on

- [[judge-bias-audits-convert-a-biased-oracle-into-a-calibrated-instrument|Judge bias audits convert a biased oracle into a calibrated instrument]]
