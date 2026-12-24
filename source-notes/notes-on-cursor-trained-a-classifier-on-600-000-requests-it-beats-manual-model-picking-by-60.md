---
type: "source-note"
title: "Notes on: Cursor Trained a Classifier on 600,000 Requests. It Beats Manual Model-Picking by 60%."
raw: "cursor-trained-a-classifier-on-600-000-requests-it-beats-manual-model-picking-by-60"
url: "https://getmegabrain.com/blog/cursor-router-cost-per-task-2026"
created_at: "2026-12-24T03:02:25Z"
updated_at: "2026-12-24T03:02:25Z"
---

# Notes on: Cursor Trained a Classifier on 600,000 Requests. It Beats Manual Model-Picking by 60%.

- Source: [[cursor-trained-a-classifier-on-600-000-requests-it-beats-manual-model-picking-by-60]]
- Link: <https://getmegabrain.com/blog/cursor-router-cost-per-task-2026>

## What it says

On July 22, 2026, Cursor turned on a request-level classifier (Cursor Router) trained on 600,000 live coding requests and validated in a millions-of-requests online A/B test, instead of leaving model selection to developers. Cost per accepted commit: Claude Fable 5 $12.69, Claude Opus 4.8 $7.34, Router Intelligence mode $6.76, Router Balance mode $4.63, a 63% spread between the instinct-picked model and the cheapest router mode. Early-access savings were 30-50% vs. defaulting to Opus 4.8, climbing to 60% at full production scale. In the same window, Artificial Analysis Intelligence Index v4.1 tracked cost/time/tokens per task for the first time, retired IFBench as saturated, and showed Fable 5 scoring 60 at $3.25/task versus DeepSeek V4 Pro at 44 for $0.04/task (81x the price for 16 more points). Four frontier models launched in eight days (July 8-16, 2026), near-frontier intelligence dropped 2-3x in that week, and six labs now field a model scoring above 50.

## Claims drawn from this source

- **Router trained on 600,000 live requests.** Cursor's request-level classifier reads query, context, task complexity, and domain per request and routes simple work to cost-efficient models, UI work to taste-oriented models, and hard reasoning to frontier models.
- **63% cost spread between instinct-picked model and cheapest router mode.** Cost per accepted commit: Fable 5 $12.69, Opus 4.8 $7.34, Router Intelligence $6.76, Router Balance $4.63.
- **Savings grew from 30-50% at pilot to 60% at production scale.** Early access (dozens of enterprise teams) cut 30-50% vs. defaulting to Opus 4.8; full production A/B test across millions of requests reached 60% at what Cursor calls frontier-quality satisfaction.
- **Two signals drive the router, not leaderboard score.** Whether the developer kept the generated code without rewriting it, and task complexity read from the request.
- **Artificial Analysis Index v4.1 re-graded on cost and time.** Cost per Task, Time per Task, and Tokens per Task became headline metrics for the first time; IFBench was retired as saturated. Fable 5 60 at $3.25/task; DeepSeek V4 Pro 44 at $0.04/task.
- **Frontier models launched every two days in the window.** Grok 4.5, GPT-5.6 Sol/Terra/Luna, Muse Spark 1.1, and Kimi K3 launched July 8-16, 2026; near-frontier intelligence got 2-3x cheaper in that week; six labs field a model above 50 on the index.
- **Static model selection accumulates a tax.** A developer who picks one model out of habit is accumulating a tax that resets every time a new model ships, which in this window meant every two days.
