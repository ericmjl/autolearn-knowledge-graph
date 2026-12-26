---
type: "evergreen"
title: "A weekly online-eval refresh turns user drift into a pageable alert"
created_at: "2026-12-26T15:08:45Z"
updated_at: "2026-12-26T15:08:45Z"
inputs: ["notes-on-online-eval-and-regression-llm-evaluation", "user-drift-not-system-drift-ages-the-eval-set"]
provenance_urls: ["https://learnaiengineering.dev/series/llm-evaluation/chapter/online-eval-and-regression", "https://tianpan.co/blog/2026-07-02-your-users-drift-while-your-model-stands-still", "https://oneuptime.com/blog/post/2026-08-31-maintain-stale-llm-golden-dataset/view", "https://builder.aws.com/content/3H8qTeKHyPXyLX8Nf8HTElUBZJR/a-practitioners-guide-to-llm-as-a-judge-calibration-on-amazon-bedrock", "https://arxiv.org/html/2605.29442v1", "https://arxiv.org/abs/2401.07339", "https://addyosmani.com/blog/ai-coding-workflow/", "https://alignment.anthropic.com/2026/agentic-misalignment-summer-2026/", "https://www.ratkonikolic.com/p/evaluation-how-do-you-know-any-of", "https://arxiv.org/html/2604.22891v4", "https://langfuse.com/resources/engineering/rag-faithfulness-evaluation", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model", "https://www.shiftquality.com/post/tutorial-6-monitor-for-prompt-drift"]
refutation_status: "untested"
answers_questions: ["When does a production-traffic golden-set refresh fire cheaply enough to catch user drift before it becomes metric decay?"]
---

# A weekly online-eval refresh turns user drift into a pageable alert

Agent synthesis

A production-traffic golden-set refresh fires cheaply when it rides the CI gate and the online sampler together: the CI gate blocks known regressions at merge time, the online loop samples 1% of traffic and alerts on a drop below baseline, and the weekly refresh re-anchors the golden set from live cases, so user drift surfaces as a measured score drop rather than a silent sag.

In [[notes-on-online-eval-and-regression-llm-evaluation|the online-eval source]], the deploy loop runs PR to CI eval to gate to deploy to a 1% online sample to score to alert to auto-rollback, with a weekly golden-set refresh from real traffic and a quarterly judge recalibration. A gate threshold of 0.05 blocks merge on regression; an 8% drop below a baseline of 0.82 fires the alert and the rollback. CI-only misses unknown regressions: new queries, provider silent changes, data drift. Online-only lets known regressions reach users.

[[user-drift-not-system-drift-ages-the-eval-set|The user-drift note]] says a pinned model can still sag because power users compress requests and skeptics probe guardrails, so the eval set ages against an evolving query distribution while every owned component stays identical. Quiet weeks need only the routine weekly replay; a five-point pass-rate drop, a three-sigma anomaly, a language-mix shift, or a five-percent feedback loss triggers a re-anchor set and prompt patch. The two notes bind tightly: the online-eval loop supplies the 1% sampling and the 8% alert threshold, and [[user-drift-not-system-drift-ages-the-eval-set|the user-drift note]] supplies the re-anchor cadence and the drift-trigger list. Refresh on evidence from the alert, not on the calendar alone; a weekly replay is the floor, a pageable drop is the trigger.

## Where it comes from

- [[notes-on-online-eval-and-regression-llm-evaluation|Online eval and regression · LLM evaluation]]

## What this builds on

- [[user-drift-not-system-drift-ages-the-eval-set|User drift, not system drift, ages the eval set]]
