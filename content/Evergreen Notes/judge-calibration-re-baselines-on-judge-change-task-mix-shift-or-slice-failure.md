---
type: "evergreen"
title: "Judge calibration re-baselines on judge change, task-mix shift, or slice failure"
created_at: "2026-12-02T13:03:02Z"
updated_at: "2026-12-02T13:03:02Z"
inputs: ["notes-on-llm-judges-are-measurement-systems-not-oracles-opentrain-ai", "judge-drift-is-caught-by-strategic-sampling-over-component-level-traces"]
provenance_urls: ["https://www.opentrain.ai/blog/llm-judge-reliability/", "https://wandb.ai/site/articles/evaluating-llms-in-production/", "https://mlflow.org/articles/judge-consistency-llm/", "https://arxiv.org/html/2606.19544v1", "https://langfuse.com/resources/engineering/rag-faithfulness-evaluation", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model", "https://mlflow.org/articles/continuous-llm-evaluation/", "https://arxiv.org/html/2608.18300v3", "https://builder.aws.com/content/3H8qTeKHyPXyLX8Nf8HTElUBZJR/a-practitioners-guide-to-llm-as-a-judge-calibration-on-amazon-bedrock", "https://arxiv.org/html/2605.29442v1", "https://arxiv.org/abs/2401.07339", "https://addyosmani.com/blog/ai-coding-workflow/", "https://alignment.anthropic.com/2026/agentic-misalignment-summer-2026/"]
refutation_status: "untested"
answers_questions: ["How often should an evaluation calibration set be re-frozen and re-versioned, and what triggers a re-validation gate?"]
created: "2026-12-02T13:03:02Z"
date: "2026-12-02"
---
Agent synthesis

Judge calibration re-baselines when a judge change, task-mix shift, or slice failure occurs, not on a fixed calendar. The calibration set exists to measure a specific release distribution, so its freeze and re-versioning are event-driven: the moment any of those three triggers fires, the versioned set, the pinned rubric, and the gating decision all move together, and nothing else justifies an update.

The sampled gate-side note gives the cadence: a recurring per-change pre-merge gate, a post-deploy loop over live traffic, and a drift loop that keeps the calibration set frozen and versioned. The new source sharpens what the freeze actually protects. It requires the calibration set to match the exact release distribution including high-risk slices, the judge model version, judge prompt, rubric text, reference policy, tie policy, and aggregation logic to be pinned, and at least one chance-corrected agreement metric plus one rank or separability metric to be reported. A single average judge score is not a universal pass threshold: the evidence shows percent agreement stays comfortable while separability collapses, and the drift record in the sampled note (quality holding at 4.0/5 while tokens rose 12% and relevance fell 3%) shows that a stable average can mask a drifted instrument.

The trigger logic now has a precise shape. Re-baseline on a judge change, a task-mix shift, or a slice failure; escalate low-margin, high-disagreement, or newly shifted slices to human adjudication; audit position, style/length, self-family, and reference sensitivity before trusting an agreement number; keep training-time reward selection separate from release-time acceptance. Intrinsic consistency (stability under prompt variation) and human alignment (whether stable behavior matches human quality assessments) are two different properties, and the calibration set must be re-versioned for both, not just for one.

In practice, pin the judge and calibration set as a unit, log the trigger that caused the re-baseline, and refuse to refresh a frozen set on schedule pressure. Refresh on named events, freeze between them, and treat a single average judge score as a diagnostic, not a release gate.

## Where it comes from

- [[notes-on-llm-judges-are-measurement-systems-not-oracles-opentrain-ai|LLM Judges Are Measurement Systems, Not Oracles | OpenTrain AI]]

## What this builds on

- [[judge-drift-is-caught-by-strategic-sampling-over-component-level-traces|Judge drift is caught by strategic sampling over component-level traces]]
