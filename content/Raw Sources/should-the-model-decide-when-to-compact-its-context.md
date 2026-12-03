---
title: "Should the Model Decide When to Compact Its Context?"
type: "raw-source"
url: "https://www.ahood.dev/blog/model-managed-context-compaction"
author: "Ahood (no individual author named)"
publication: "Ahood"
published: "2026-11-26"
archived: "2026-12-03T01:01:36Z"
created: "2026-12-03T01:01:36Z"
date: "2026-12-03"
---

> [!quote] Original source
> **Author(s):** Ahood (no individual author named)  
> **Title:** Should the Model Decide When to Compact Its Context?  
> **Published in:** Ahood  
> **Date:** 2026-11-26  
> **Original:** <https://www.ahood.dev/blog/model-managed-context-compaction>
>
> This is a plain-text archive kept so the wiki's notes can be checked against the source. Images, scripts and embedded media were removed. All rights stay with the original author(s); read and cite the original at the link above.

Notes on this source: [[notes-on-should-the-model-decide-when-to-compact-its-context|Source note]]
Themes: [[Context, memory and tools]]
Why it was archived: Question 2: what metrics measure compaction loss and how should the compaction trigger be tuned vs context budget?

## Archived text

Should the Model Decide When to Compact? What NVIDIA's NOOA Context API Experiment Found

"Letting Models Manage Their Own Context: Where We Stand" (Devoto et al., NVIDIA, arXiv 2611.34147, HF Daily Papers) asks a plain question. If the model, not the harness, decides when and what to compact, does the agent do better? The authors test four models on two benchmarks inside NOOA, NVIDIA's open source agent harness.

The mechanism: two policies, one budget

In harness-driven management the harness waits until usage hits 80% of the budget, then summarizes the history and keeps the initial instructions plus the 10 most recent events. In model-driven management the model gets a context API with two operations: collapse replaces a range of events with a summary, and self.events["9"] retrieves any archived original by its tag. It also sees a live usage indicator, an instruction to consider compacting only at 85% usage, and a warning near the limit.

The paper's metrics are defined in prose. Written out, a compaction call's effect is the compression factor, and its timing is the budget share in use at the first call:

\(c = \frac{T_{\text{in}}(r_k)}{T_{\text{in}}(r_{k+1})}, \qquad \tau = \frac{u_{\text{first}}}{B}\)

Here \(T_{\text{in}}(r_k)\) is the input tokens of the request where the model decided to compact, \(r_{k+1}\) is the next request, \(u_{\text{first}}\) is the tokens in use at the model's first compaction call in a task, and \(B\) is the context budget. A factor of \(2\times\) means the context was halved.

# simplified from the paper's setup; not the authors' code

for budget B in 8K .. 512K:

    run agent on task

    each turn:

        if request > B: drop oldest events, retry (3 failures = wrong answer)

        harness-driven: if usage >= 0.80 * B: summarize, keep last 10 events

        model-driven:   model may call events.collapse(first, last, summary)

                        model may read events[tag] to get originals back

The budget is a hard limit on request size. Shrinking it simulates longer tasks.

Figure 3 (GPT panel) from Devoto et al., CC BY 4.0. Score vs. context budget on OfficeQA Pro v2. Solid green: model-driven; dashed gray: harness-driven.

What they found

- Tight budgets pay. GPT-6.1 Sol goes from 21% to 56% at 32K on OfficeQA Pro v2 (90 questions). The gain shrinks as the budget grows. On MLE-bench Lite (22 competitions) the effect is smaller and limited to the tightest budgets.
- Adoption differs. GPT, Kimi K3 and DeepSeek V4 Pro call the API in 42-53% of tasks. Claude Opus 5.5 does in 4%, and trails the harness baseline until the budget is large.
- Compression differs. Median factor per compaction: GPT 3.7x, Kimi 2.1x, DeepSeek 1.8x, Opus 1.5x. GPT retrieves archived content after 19% of its compactions, Kimi 7%, DeepSeek 3%.
- Under a context warning at 64K, GPT reads the API docs first in 69% of episodes, DeepSeek inspects history first in 46%, and Kimi compacts immediately in 49%. Opus mostly returns an answer.
- Context anxiety. Without the "wait until 85%" instruction, Kimi's median first compaction falls from about 84% of the budget to 29% (128K) and DeepSeek's from 83% to 40% (256K). At 128K and above those variants score about 8 points below the harness baseline.
- Fewer tokens. At 32K, Kimi processes 41% fewer cumulative input tokens (36M vs. 62M) and scores 43% vs. 41%. At 64K it uses about 11% fewer and scores 57% vs. 52%.
- Cheaper edits. Compacting invalidates the KV cache after the edit point. A suffix KV reuse prototype in SGLang with Qwen3.6-27B cut prefill compute by 4-15% per request on MLE-bench Lite, OfficeQA Pro and DeepSWE, with no measurable accuracy change.

Figure 5 from Devoto et al., CC BY 4.0. Share of tasks with at least one compaction call, model-driven runs, all budgets.

What to take from it

- Compaction timing is a harness choice you can move. Context Engineering vs. Harness Engineering draws the line between what the agent reads and what the system does. Here the model gets control, and the result depends on which model.
- Measure per model. One timing instruction shifted Kimi and DeepSeek a lot and GPT little. Check your own budget with context rot and the context budget in mind.
- Edits have a serving cost. A shorter prompt is not automatically cheaper, as prompt caching explains. Reusable compaction habits are skill material (/browse), though the paper does not test that.

Caveats

OfficeQA Pro v2 has 90 questions and MLE-bench Lite 22 competitions, so small differences may not be significant. Context pressure is simulated by shrinking the budget, and the oldest-event fallback can itself affect scores. Four models were tested and their training is unknown; the authors call their explanation for GPT's results a conjecture. KV reuse was tested with one open model in one engine, measuring prefill compute, not latency or cost. The pseudocode above is simplified and is not the authors' code.
