---
type: "evergreen"
title: "Rolling judge samples catch user drift before scores drop"
created_at: "2026-12-28T10:04:41Z"
updated_at: "2026-12-28T10:04:41Z"
inputs: ["notes-on-drift-detection-in-production", "a-weekly-online-eval-refresh-turns-user-drift-into-a-pageable-alert", "user-drift-not-system-drift-ages-the-eval-set"]
provenance_urls: ["https://llmbook.icsgen-ai.org/part-9-llm-evaluation-observability/module-44-online-eval-observability/section-44.5.html", "https://learnaiengineering.dev/series/llm-evaluation/chapter/online-eval-and-regression", "https://tianpan.co/blog/2026-07-02-your-users-drift-while-your-model-stands-still", "https://oneuptime.com/blog/post/2026-08-31-maintain-stale-llm-golden-dataset/view", "https://builder.aws.com/content/3H8qTeKHyPXyLX8Nf8HTElUBZJR/a-practitioners-guide-to-llm-as-a-judge-calibration-on-amazon-bedrock", "https://arxiv.org/html/2605.29442v1", "https://arxiv.org/abs/2401.07339", "https://addyosmani.com/blog/ai-coding-workflow/", "https://alignment.anthropic.com/2026/agentic-misalignment-summer-2026/", "https://www.ratkonikolic.com/p/evaluation-how-do-you-know-any-of", "https://arxiv.org/html/2604.22891v4", "https://langfuse.com/resources/engineering/rag-faithfulness-evaluation", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model", "https://www.shiftquality.com/post/tutorial-6-monitor-for-prompt-drift"]
refutation_status: "untested"
answers_questions: ["How can teams detect user-drift that doesn't surface as a score drop?"]
---

# Rolling judge samples catch user drift before scores drop

Agent synthesis

Rolling LLM-as-judge samples and output-distribution stats catch input and model drift before any golden-set score moves. In [[notes-on-drift-detection-in-production|the drift-detection source]], drift arrives as five flavors (input, model, context, performance, cost), and three cheap layers catch most of it in 24-72 hours: rolling eval samples of 50-200 production interactions scored by an LLM judge, output-distribution stats (average length, refusal rate, format-conformance, top-N phrases) that shift beyond two standard deviations, and a pinned-vs-current shadow comparison of 5-10% of traffic. The silent provider update is the motivating case: thumbs-down creep from 4% to 11% over eight months while a static eval suite still scored 91%, with a weekly shadow diff against the pinned version as the day-one signal.

[[a-weekly-online-eval-refresh-turns-user-drift-into-a-pageable-alert|The weekly-refresh note]] keeps the calendar floor: a five-point pass-rate drop, a three-sigma anomaly, a language-mix shift, or a five-percent feedback loss fires a re-anchor set and a prompt patch. The new detection layers move the trigger earlier, from the dropped score to the moving distribution, and the golden-set re-anchor still follows, since the benchmark ages away from the live traffic (see: [[user-drift-not-system-drift-ages-the-eval-set|user drift, not system drift, ages the eval set]]). Five flavor-tagged alerts beat one coarse 'quality dropped' alert because input drift foreshadows the rest. Cost drift hides inside agentic workflows, so per-task call counts, not per-call cost, catch the five-to-eight-loop growth. Refresh on distribution evidence, not the calendar alone; the weekly replay is the floor.

## Where it comes from

- [[notes-on-drift-detection-in-production|Drift Detection in Production]]

## What this builds on

- [[a-weekly-online-eval-refresh-turns-user-drift-into-a-pageable-alert|A weekly online-eval refresh turns user drift into a pageable alert]]
- [[user-drift-not-system-drift-ages-the-eval-set|User drift, not system drift, ages the eval set]]
