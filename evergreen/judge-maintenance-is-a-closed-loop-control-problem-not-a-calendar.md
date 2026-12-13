---
type: "evergreen"
title: "Judge maintenance is a closed-loop control problem, not a calendar"
created_at: "2026-12-13T05:24:48Z"
updated_at: "2026-12-13T05:24:48Z"
inputs: ["notes-on-promptops-iterative-prompt-optimization-for-llm-as-a-judge-systems", "judge-calibration-re-baselines-on-judge-change-task-mix-shift-or-slice-failure"]
provenance_urls: ["https://arxiv.org/html/2611.07123", "https://www.opentrain.ai/blog/llm-judge-reliability/", "https://wandb.ai/site/articles/evaluating-llms-in-production/", "https://mlflow.org/articles/judge-consistency-llm/", "https://arxiv.org/html/2606.19544v1", "https://langfuse.com/resources/engineering/rag-faithfulness-evaluation", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model", "https://mlflow.org/articles/continuous-llm-evaluation/", "https://arxiv.org/html/2608.18300v3", "https://builder.aws.com/content/3H8qTeKHyPXyLX8Nf8HTElUBZJR/a-practitioners-guide-to-llm-as-a-judge-calibration-on-amazon-bedrock", "https://arxiv.org/html/2605.29442v1", "https://arxiv.org/abs/2401.07339", "https://addyosmani.com/blog/ai-coding-workflow/", "https://alignment.anthropic.com/2026/agentic-misalignment-summer-2026/", "https://scorable.ai/post/analyzing-ai-model-behavior-in-production"]
refutation_status: "untested"
answers_questions: ["How should a team schedule re-verification of a sentence-level grounding judge, and what triggers recalibration in practice?"]
---

# Judge maintenance is a closed-loop control problem, not a calendar

Agent synthesis

A judge stays calibrated by a closed-loop control system, not by a calendar re-check. In [[notes-on-promptops-iterative-prompt-optimization-for-llm-as-a-judge-systems|the PromptOps source]], a Controller opens an optimization pass when the error statistic over the most recent w feedback records crosses tau, resets the window, and waits for w new records before the next trigger. The Dispatcher chooses the procedure, the Sample Selector chooses the records, and the Optimizer proposes the new prompt. A High-Small sliding-window trigger cuts post-shift MAE below its periodic counterpart (0.49 vs 0.59 for GEPA, 0.47 vs 0.53 for Rubric Synthesis on the 500-turn FairBotBench streams). Recovery comes in stages: relative improvement dips for all twelve configurations right after an induced shift, then climbs back by the final interval.

In [[judge-calibration-re-baselines-on-judge-change-task-mix-shift-or-slice-failure|the re-baselines note]], the gate is event-driven: re-baseline on judge change, task-mix shift, or slice failure, with alerts tied to an owner. Together with the trigger loop, the gate says when a calibration is stale; the loop says how to repair it at bounded cost, and neither generalizes across backends: only Rubric(S) and Rubric(M) sit on the Pareto front under both GPT and Gemma. A sentence-level grounding judge is the same object: freeze the local calibration once, then live on the drift loop and the loop's own statistics, never on the release calendar.

Budget the optimization passes, keep w as both cooldown and fresh-feedback floor, and re-baseline on the same event that broke the prior calibration. Refresh the calibration set through the same loop, never a separate calendar.

## Where it comes from

- [[notes-on-promptops-iterative-prompt-optimization-for-llm-as-a-judge-systems|PromptOps: Iterative Prompt Optimization for LLM-as-a-Judge Systems]]

## What this builds on

- [[judge-calibration-re-baselines-on-judge-change-task-mix-shift-or-slice-failure|Judge calibration re-baselines on judge change, task-mix shift, or slice failure]]
