---
type: "evergreen"
title: "Fixed model defaults accrue a tax as the frontier commoditizes"
created_at: "2026-12-24T03:08:39Z"
updated_at: "2026-12-24T03:08:39Z"
inputs: ["notes-on-cursor-trained-a-classifier-on-600-000-requests-it-beats-manual-model-picking-by-60", "cost-per-accepted-unit-not-per-token-is-the-number-to-manage"]
provenance_urls: ["https://getmegabrain.com/blog/cursor-router-cost-per-task-2026", "https://www.paterhn.ai/impact-and-insights/a-token-is-not-a-unit-of-work", "https://managed-code.com/blog-post/are-ai-agents-more-expensive-than-humans", "https://larsfaye.com/articles/agentic-coding-is-a-trap", "https://blog.anthropic.com/building-effective-agents"]
refutation_status: "untested"
answers_questions: ["When does router cost savings from the crossover arithmetic break down?"]
---

# Fixed model defaults accrue a tax as the frontier commoditizes

Agent synthesis

A fixed model default accumulates a tax as the frontier commoditizes: in the July 8-16, 2026 window, four frontier models launched in eight days and near-frontier intelligence got 2-3x cheaper in that week, so whichever model counted as the smart default on July 7 was already overpriced by July 16. The fix is routing measured against kept output, not sticker price.

In [[notes-on-cursor-trained-a-classifier-on-600-000-requests-it-beats-manual-model-picking-by-60|the Cursor Router source]], a classifier trained on 600,000 live requests reads query, context, task complexity, and domain per request and routes simple work to cost-efficient models, UI work to taste-oriented models, and hard reasoning to frontier models. Cost per accepted commit: Claude Fable 5 $12.69, Claude Opus 4.8 $7.34, Router Intelligence mode $6.76, Router Balance mode $4.63, a 63% spread. Savings grew instead of shrinking: 30-50% versus defaulting to Opus 4.8 in early access, climbing to 60% across the millions-of-requests production A/B test. In the same window, Artificial Analysis Intelligence Index v4.1 re-graded the board on Cost per Task, Time per Task, and Tokens per Task, retiring IFBench as saturated, and showed Fable 5 at 60 points for $3.25 per task against DeepSeek V4 Pro at 44 for $0.04, an 81x price gap for 16 points.

That evidence sharpens [[cost-per-accepted-unit-not-per-token-is-the-number-to-manage|the cost-per-accepted-unit note]], which names the crossover arithmetic but leaves the target still. The Cursor Router data shows the price gap itself is the moving piece: every launch re-prices the default, so the crossover audit is a recurring job, not a quarterly photograph. Savings do not break down at scale, but a stale fixed-model policy breaks down silently, one model launch at a time, as the default's share of requests drifts toward work that a cheaper model now handles.

Write the fixed-model monthly spend and the routed-policy monthly spend from measured cost-per-accepted-unit figures, re-run it after every model launch or rate-card move, and let the default's ratio to the routed policy decide the alarm (see: [[cost-per-accepted-unit-not-per-token-is-the-number-to-manage|cost per accepted unit, not per token, is the number to manage]]).

## Where it comes from

- [[notes-on-cursor-trained-a-classifier-on-600-000-requests-it-beats-manual-model-picking-by-60|Cursor Trained a Classifier on 600,000 Requests. It Beats Manual Model-Picking by 60%.]]

## What this builds on

- [[cost-per-accepted-unit-not-per-token-is-the-number-to-manage|Cost per accepted unit, not per token, is the number to manage]]
