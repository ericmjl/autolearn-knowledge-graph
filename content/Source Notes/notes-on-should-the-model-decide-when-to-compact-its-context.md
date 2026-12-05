---
type: "source-note"
title: "Notes on: Should the Model Decide When to Compact Its Context?"
raw: "should-the-model-decide-when-to-compact-its-context"
url: "https://www.ahood.dev/blog/model-managed-context-compaction"
created_at: "2026-12-03T01:02:11Z"
updated_at: "2026-12-03T01:02:11Z"
created: "2026-12-03T01:02:11Z"
date: "2026-12-03"
---
- Archived full text: [[should-the-model-decide-when-to-compact-its-context|Full archived text, with credits]]
- Link: <https://www.ahood.dev/blog/model-managed-context-compaction>

## What it says

NVIDIA's NOOA experiments test whether the model, rather than the harness, should decide when and what to compact. In harness-driven management the harness triggers summarization at 80% of the budget and keeps the initial instructions plus the 10 most recent events. In model-driven management the model gets a context API with two operations: collapse, which replaces a range of events with a summary, and self.events[tag], which retrieves any archived original. The model sees a live usage indicator, an instruction to consider compacting only at 85% usage, and a warning near the limit. According to the article, timing is a harness choice you can move, results differ per model, and compaction edits have a serving cost because they invalidate the KV cache after the edit point.

## Claims drawn from this source

- **Model-driven compaction wins at tight budgets.** GPT-6.1 Sol goes from 21% to 56% at a 32K budget on OfficeQA Pro v2 (90 questions). The gain shrinks as the budget grows, and on MLE-bench Lite the effect is smaller and limited to the tightest budgets.
- **Adoption of the context API differs by model.** GPT, Kimi K3 and DeepSeek V4 Pro call the API in 42-53% of tasks. Claude Opus 5.5 does in 4% and trails the harness baseline until the budget is large.
- **Compression factors differ by model.** Median factor per compaction: GPT 3.7x, Kimi 2.1x, DeepSeek 1.8x, Opus 1.5x. GPT retrieves archived content after 19% of its compactions, Kimi 7%, DeepSeek 3%.
- **Context anxiety moves the first compaction far earlier.** Without the 'wait until 85%' instruction, Kimi's median first compaction falls from about 84% of the budget to 29% (128K) and DeepSeek's from 83% to 40% (256K). At 128K and above those variants score about 8 points below the harness baseline.
- **Model-driven compaction reduces cumulative input tokens.** At 32K, Kimi processes 41% fewer cumulative input tokens (36M vs. 62M) and scores 43% vs. 41%. At 64K it uses about 11% fewer and scores 57% vs. 52%.
- **Compaction timing and effect are measurable.** The paper defines a compaction call's effect as compression factor c = Tin(rk)/Tin(rk+1) and its timing as budget share tau = u_first/B; a factor of 2x means the context was halved.
- **Under a context warning at 64K models react differently.** GPT reads the API docs first in 69% of episodes, DeepSeek inspects history first in 46%, and Kimi compacts immediately in 49%. Opus mostly returns an answer.
- **Compaction invalidates the KV cache after the edit point.** A suffix KV reuse prototype in SGLang with Qwen3.6-27B cut prefill compute by 4-15% per request on MLE-bench Lite, OfficeQA Pro and DeepSWE, with no measurable accuracy change.

## Entities mentioned

- [[Entities/Concept/context-anxiety|context anxiety]] (Concept)
- [[Entities/Concept/cumulative-input-tokens|cumulative input tokens]] (Concept)
- [[Entities/Concept/harness-driven-management|harness-driven management]] (Concept)
- [[Entities/Method/context-api|context API]] (Method)
- [[Entities/Method/model-driven-management|Model-driven management]] (Method)
- [[Entities/Tool/gpt-6.1-sol|GPT-6.1 Sol]] (Tool)
- [[Entities/Tool/kimi|Kimi]] (Tool)
- [[Entities/Tool/qwen3.8-27b|Qwen3.8-27B]] (Tool)
- [[Entities/Tool/sglang|SGLang]] (Tool)
- [[Entities/Dataset/officeqa-pro-v2|OfficeQA Pro v2]] (Dataset)
- [[Entities/Metric/prefill-compute|prefill compute]] (Metric)
