---
type: "evergreen"
title: "A fingerprint drift trigger needs two clocks, a per-change CI gate and a scheduled full pass"
created_at: "2026-12-28T16:04:21Z"
updated_at: "2026-12-28T16:04:21Z"
inputs: ["notes-on-how-to-evaluate-a-rag-system-retrieval-metrics-generation-metrics-ci-gates", "a-frozen-eval-is-only-valid-against-the-index-it-was-written-against"]
provenance_urls: ["https://changegamer.ai/articles/evaluating-rag-systems", "https://tianpan.co/blog/2026/05/07/rag-eval-invalidation-corpus-update-paradox", "https://wj.pro/en-US/knowledge/ai-model-version-drift-evaluation", "https://tianpan.co/blog/2026-04-23-llm-judge-drift-evaluator-upgrade-phantom-regression", "https://pnakhat.com/writing/llm-judge-calibration-ci.html", "https://builder.aws.com/content/3H8qTeKHyPXyLX8Nf8HTElUBZJR/a-practitioners-guide-to-llm-as-a-judge-calibration-on-amazon-bedrock", "https://arxiv.org/html/2605.29442v1", "https://arxiv.org/abs/2401.07339", "https://addyosmani.com/blog/ai-coding-workflow/", "https://alignment.anthropic.com/2026/agentic-misalignment-summer-2026/", "https://www.ratkonikolic.com/p/evaluation-how-do-you-know-any-of", "https://arxiv.org/html/2604.22891v4", "https://langfuse.com/resources/engineering/rag-faithfulness-evaluation", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model"]
refutation_status: "untested"
answers_questions: ["How should the retrieval fingerprint drift trigger be wired into CI and release gates, and what drift thresholds are practical?"]
---

# A fingerprint drift trigger needs two clocks, a per-change CI gate and a scheduled full pass

Agent synthesis

CI gates alone cannot catch a drifting corpus: the index that carries every red flag in [[a-frozen-eval-is-only-valid-against-the-index-it-was-written-against|the frozen-eval evergreen]] also drifts invisibly between PRs, so a fingerprint drift trigger needs two clocks, a per-change CI gate and a scheduled full pass.

The per-change loop comes from [[notes-on-how-to-evaluate-a-rag-system-retrieval-metrics-generation-metrics-ci-gates|the RAG CI-gate source]]: on every PR touching chunking, models, prompts, or retrieval parameters, rebuild a sample index, run the offline suite, and treat threshold breaches as build failures. The scheduled loop runs a full pass over production data weekly or monthly, catching corpus growth, connector changes, and query-mix shifts that per-change runs on stable samples cannot see. In [[a-frozen-eval-is-only-valid-against-the-index-it-was-written-against|the frozen-eval evergreen]], the fingerprint is the instrument: snapshot the top-5 retrieved document IDs per eval query at index creation, re-run it after every corpus update, and flag the set for regeneration when more than 30% of queries change their top-1 result. The two clocks compose: the CI gate is the fast tripwire for a regression inside a change, and the scheduled pass is the alarm for drift that no single PR caused, so a corpus update that trips the fingerprint threshold fails the build or forces the re-audit regardless of which change caused it.

Gate thresholds are reviewed configuration with history, not folklore: when a metric improves, tighten thoughtfully; when a metric regresses, revert or fix the change, never quietly lower the bar. The logged-query flywheel feeds the loop: sample production queries on a schedule, cluster failures by intent, and promote instructive failures into the golden set, so the suite grows toward the system's real weak spots rather than its imagined ones. The rule to follow: version the index and the eval together, put the fingerprint trigger behind a CI step on every corpus change, run the weekly full pass, and review every threshold change with the same pull-request discipline as code.

## Where it comes from

- [[notes-on-how-to-evaluate-a-rag-system-retrieval-metrics-generation-metrics-ci-gates|How to Evaluate a RAG System (Retrieval Metrics, Generation Metrics, CI Gates)]]

## What this builds on

- [[a-frozen-eval-is-only-valid-against-the-index-it-was-written-against|A frozen eval is only valid against the index it was written against]]
