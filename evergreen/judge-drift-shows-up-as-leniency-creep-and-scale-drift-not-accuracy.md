---
type: "evergreen"
title: "Judge drift shows up as leniency creep and scale drift, not accuracy"
created_at: "2026-12-31T15:06:50Z"
updated_at: "2026-12-31T15:06:50Z"
inputs: ["notes-on-llm-as-judge-evaluation-rubrics-calibration-and-production-pitfalls-matheus-palma", "evidence-cited-rubrics-turn-long-form-judges-into-auditable-trust-linked-scores"]
provenance_urls: ["https://matheuspalma.com/blog/llm-as-judge-evaluation-rubrics-calibration-production", "https://arxiv.org/html/2606.08625", "https://arxiv.org/html/2606.01629", "https://arxiv.org/html/2604.16790", "https://tianpan.co/blog/2026/04/27/llm-judge-bias-audit-length-position-format", "https://arxiv.org/html/2604.22891v4", "https://langfuse.com/resources/engineering/rag-faithfulness-evaluation", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model"]
refutation_status: "untested"
answers_questions: ["How should evidence-cited rubric calibration be maintained as judge models change over time?"]
---

# Judge drift shows up as leniency creep and scale drift, not accuracy

Agent synthesis

Judge drift shows up as leniency creep and scale drift, not low accuracy. In [[notes-on-llm-as-judge-evaluation-rubrics-calibration-and-production-pitfalls-matheus-palma|the Palma source]], a "4" this week may not mean the same as a "4" after a judge model or temperature change, and average scores inflate over time as prompts soften. Pairwise comparison lowers variance for subjective choices, but it carries no built-in re-anchoring cadence.

Calibration runs as a periodic stratified re-measurement. Teams sample N examples stratified by route, segment, or risk tier, have humans score the same rubric, and compute quadratic-weighted kappa (accuracy on pairwise direction for pairwise setups). Weak agreement means fix the rubric before swapping models. Judge prompts and model versions pin like application code, and outcome metrics (resolution rate, re-opened tickets, thumbs-down) sit alongside judge aggregates while teams iterate.

The audit and the cadence join at one gap: a green score says nothing about human quality unless re-measurement catches the drift. Re-anchor the golden set on a schedule, keep outcome metrics beside judge aggregates, and treat upward drift with flat human quality as a degraded pipeline, not a healthy trend. (see: [[evidence-cited-rubrics-turn-long-form-judges-into-auditable-trust-linked-scores|evidence-cited rubrics make long-form judges re-checkable]])

## Where it comes from

- [[notes-on-llm-as-judge-evaluation-rubrics-calibration-and-production-pitfalls-matheus-palma|LLM-as-judge evaluation: rubrics, calibration, and production pitfalls | Matheus Palma]]

## What this builds on

- [[evidence-cited-rubrics-turn-long-form-judges-into-auditable-trust-linked-scores|Evidence-cited rubrics turn long-form judges into auditable, trust-linked scores]]
