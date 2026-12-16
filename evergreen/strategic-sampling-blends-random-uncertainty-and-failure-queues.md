---
type: "evergreen"
title: "Strategic sampling blends random, uncertainty, and failure queues"
created_at: "2026-12-16T06:08:46Z"
updated_at: "2026-12-16T06:08:46Z"
inputs: ["notes-on-llm-evals-course-lesson-7-interfaces-for-human-review", "judge-drift-is-caught-by-strategic-sampling-over-component-level-traces"]
provenance_urls: ["https://thingsithinkithink.blog/posts/2025/01-23-llm-evals-lesson-7-interfaces-for-human-review/", "https://wandb.ai/site/articles/evaluating-llms-in-production/", "https://mlflow.org/articles/judge-consistency-llm/", "https://arxiv.org/html/2606.19544v1", "https://langfuse.com/resources/engineering/rag-faithfulness-evaluation", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model", "https://mlflow.org/articles/continuous-llm-evaluation/", "https://arxiv.org/html/2608.18300v3", "https://builder.aws.com/content/3H8qTeKHyPXyLX8Nf8HTElUBZJR/a-practitioners-guide-to-llm-as-a-judge-calibration-on-amazon-bedrock", "https://arxiv.org/html/2605.29442v1", "https://arxiv.org/abs/2401.07339", "https://addyosmani.com/blog/ai-coding-workflow/", "https://alignment.anthropic.com/2026/agentic-misalignment-summer-2026/"]
refutation_status: "untested"
answers_questions: ["What sampling policy does strategic sampling over component-level traces use to pick which traces to re-judge, and what cadence does it run?"]
---

# Strategic sampling blends random, uncertainty, and failure queues

Agent synthesis

Human review of judged traces works when a blended queue spends a small weekly budget on the cases most likely to be wrong. [[notes-on-llm-evals-course-lesson-7-interfaces-for-human-review|The new source]] sets the target at roughly 100 traces per week, regenerated as a fresh batch daily, with the load split about 20% random (an unbiased health check of baseline quality), 50% uncertainty (traces where automated judges disagree or have low confidence), and 30% failure-driven (guardrail violations, exceptions, user-flagged bugs).

That cadence is the missing piece in [[judge-drift-is-caught-by-strategic-sampling-over-component-level-traces|the sampled judge-drift note]], which says traces plus strategic sampling are the detection and repair layer but leaves the queue policy open. The two halves separate cleanly: [[judge-drift-is-caught-by-strategic-sampling-over-component-level-traces|the sampled note]] tells you which signals to watch (per-query tokens, relevance per chunk, p95 latency, trace-level anomalies), while [[notes-on-llm-evals-course-lesson-7-interfaces-for-human-review|the new source]] says which traces actually reach the human - uncertainty-flagged plus failure-driven, with random kept for the unbiased baseline. The weekly ceiling turns the sampler from something done on the dashboard into a bounded review task with a known cost.

The mechanism is three-way: random sampling keeps the review honest about the average, uncertainty sampling surfaces edge cases automatically instead of waiting for them, and failure-driven sampling puts high-severity items at the front of the queue. Custom interfaces and a progress bar close the loop - reviewers complete more traces with visible progress, and batch-labeling similar traces after pattern understanding halves the per-trace cost once the failure modes are known.

Start with the blend, regenerate the batch daily, hold the weekly budget at about 100 traces, and field-verify every human-reviewed case before accepting the automated judge. The weekly budget is what makes drift detection a standing review instead of a one-off investigation.

## Where it comes from

- [[notes-on-llm-evals-course-lesson-7-interfaces-for-human-review|LLM Evals Course Lesson 7: Interfaces for Human Review]]

## What this builds on

- [[judge-drift-is-caught-by-strategic-sampling-over-component-level-traces|Judge drift is caught by strategic sampling over component-level traces]]
