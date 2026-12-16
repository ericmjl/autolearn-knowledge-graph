---
type: "evergreen"
title: "Sliced structural signals and canary replay catch drift before scores move"
created_at: "2026-12-16T17:09:24Z"
updated_at: "2026-12-16T17:09:24Z"
inputs: ["notes-on-drift-detection-patterns-for-production-agents-latentmesh", "judge-drift-is-caught-by-strategic-sampling-over-component-level-traces"]
provenance_urls: ["https://latentmesh.ai/blog/drift-detection-patterns-for-production-agents/", "https://wandb.ai/site/articles/evaluating-llms-in-production/", "https://mlflow.org/articles/judge-consistency-llm/", "https://arxiv.org/html/2606.19544v1", "https://langfuse.com/resources/engineering/rag-faithfulness-evaluation", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model", "https://mlflow.org/articles/continuous-llm-evaluation/", "https://arxiv.org/html/2608.18300v3", "https://builder.aws.com/content/3H8qTeKHyPXyLX8Nf8HTElUBZJR/a-practitioners-guide-to-llm-as-a-judge-calibration-on-amazon-bedrock", "https://arxiv.org/html/2605.29442v1", "https://arxiv.org/abs/2401.07339", "https://addyosmani.com/blog/ai-coding-workflow/", "https://alignment.anthropic.com/2026/agentic-misalignment-summer-2026/"]
refutation_status: "untested"
answers_questions: ["How does a team decide when a judge drift has become a silent quality failure, and at what cadence should trace-level sampling catch it?"]
---

# Sliced structural signals and canary replay catch drift before scores move

Agent synthesis

Canary replay and sliced structural signals catch judge drift before aggregate outcome metrics move, because both watch the path, not the final score.

In [[notes-on-drift-detection-patterns-for-production-agents-latentmesh|the new source note]], drift arrives through five classes: input, context, decision, execution, and outcome. The recommended stack runs detectors at three levels, distribution, trace, and outcome, because each catches a different class and no single level is sufficient. The canary set is a small versioned collection of high-value tasks replayed daily against the live system or a shadow copy, with the same rubric every time, so any output change is attributable to the system rather than the traffic. The structural monitor tracks tool-selection rates, route distributions, retrieval-source distributions, and step-count distributions, sliced by model version, prompt version, retriever version, tool version, customer segment, task type, language, and channel. A planner that routes 40% of requests through a fallback path when the baseline is 5% signals something even when the fallback answers stay decent.

According to [[judge-drift-is-caught-by-strategic-sampling-over-component-level-traces|the sampled judge-drift note]], a provider update or a new prompt shifts the judge's scoring behavior while the aggregate quality score holds flat, and traces plus strategic sampling are the detection layer that gates the fix. [[notes-on-drift-detection-patterns-for-production-agents-latentmesh|The new source note]] adds a response path [[judge-drift-is-caught-by-strategic-sampling-over-component-level-traces|the sampled note]] does not: an alert pre-bound to a rollback, a prompt patch, retriever reindex, tool contract update, evaluator recalibration, a temporary routing restriction, or a human-only fallback, documented before the drift arrives. Strategic trace sampling decides where to look; sliced structural signals and canary replay decide when to look, and the playbook turns the signal into an action. (see: [[judge-validation-is-a-recurring-per-change-gate-not-a-launch-check|judge validation is a recurring per-change gate, not a launch check]])

Human review follows judge disagreement, variance, and newly appearing slices, not random sampling everywhere, and it recalibrates the automated evaluator that drifts with the system. Replay a small canary set daily against a fixed rubric, never read one aggregate score, and keep every alert attached to a documented response path.

## Where it comes from

- [[notes-on-drift-detection-patterns-for-production-agents-latentmesh|Drift Detection Patterns for Production Agents | LatentMesh]]

## What this builds on

- [[judge-drift-is-caught-by-strategic-sampling-over-component-level-traces|Judge drift is caught by strategic sampling over component-level traces]]
