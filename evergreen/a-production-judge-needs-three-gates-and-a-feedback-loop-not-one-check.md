---
type: "evergreen"
title: "A production judge needs three gates and a feedback loop, not one check"
created_at: "2026-12-15T15:11:46Z"
updated_at: "2026-12-15T15:11:46Z"
inputs: ["notes-on-llm-as-a-judge-in-production-rubrics-biases-and-a-closed-loop-regression-testing-system", "judge-validation-is-a-recurring-per-change-gate-not-a-launch-check"]
provenance_urls: ["https://oh-bug.com/posts/llm-as-a-judge-production-rubric-bias-regression-testing/", "https://mlflow.org/articles/judge-consistency-llm/", "https://arxiv.org/html/2606.19544v1", "https://langfuse.com/resources/engineering/rag-faithfulness-evaluation", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model", "https://mlflow.org/articles/continuous-llm-evaluation/", "https://arxiv.org/html/2608.18300v3", "https://builder.aws.com/content/3H8qTeKHyPXyLX8Nf8HTElUBZJR/a-practitioners-guide-to-llm-as-a-judge-calibration-on-amazon-bedrock", "https://arxiv.org/html/2605.29442v1", "https://arxiv.org/abs/2401.07339", "https://addyosmani.com/blog/ai-coding-workflow/", "https://alignment.anthropic.com/2026/agentic-misalignment-summer-2026/"]
refutation_status: "untested"
answers_questions: ["What signals should trigger staging a new judge rubric for human review, and who owns the drift loop that feeds production failures back into the eval dataset?"]
---

# A production judge needs three gates and a feedback loop, not one check

Agent synthesis

A production judge holds a release together only when three gates and a feedback loop surround it, not one validation check. The judge needs the original question, system constraints, the candidate answer, retrieved evidence, and the tool trajectory to judge; it emits structured JSON so results flow into gates and dashboards instead of staying a hunch.

The mechanism is three gates: a pre-commit gate over a small golden set that blocks a merge when a critical sample fails, a pre-release gate that compares old and new versions and forbids P0 failures, and an asynchronous online observation loop over sampled traffic that never blocks the main request. The feedback channel is the human review queue: low-confidence scores in a band (about 0.75-0.85), high-risk traffic, and cases where multiple judges disagree feed results back into rubric revision and golden dataset growth, so the loop tightens instead of freezing. In [[notes-on-llm-as-a-judge-in-production-rubrics-biases-and-a-closed-loop-regression-testing-system|the closed-loop regression testing source]], that feedback is the difference between an evaluation suite that ages and one that stays honest.

Averages hide critical failures, so gates must watch the average, the percentiles, the pass rate on key scenarios, and the P0 failure count at the same time, and a judge that keeps getting optimized becomes a metric to game, one quality signal among several, never the sole objective function. The recurring per-change gate comes from [[judge-validation-is-a-recurring-per-change-gate-not-a-launch-check]]; the three-gate architecture and the review queues come from [[notes-on-llm-as-a-judge-in-production-rubrics-biases-and-a-closed-loop-regression-testing-system|the closed-loop regression testing source]]. Keep the gates, the queues, and the feedback loop named and owned, and let the production failures feed the next rubric.

## Where it comes from

- [[notes-on-llm-as-a-judge-in-production-rubrics-biases-and-a-closed-loop-regression-testing-system|LLM-as-a-Judge in Production: Rubrics, Biases, and a Closed-Loop Regression Testing System | LLM Pioneer Hub]]

## What this builds on

- [[judge-validation-is-a-recurring-per-change-gate-not-a-launch-check|Judge validation is a recurring per-change gate plus a drift loop, not a launch check]]
