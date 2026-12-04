---
type: "evergreen"
title: "Compaction timing is a per-model measurement, not a fixed harness trigger"
created_at: "2026-12-03T01:04:40Z"
updated_at: "2026-12-03T01:04:40Z"
inputs: ["notes-on-should-the-model-decide-when-to-compact-its-context", "clearing-compaction-and-memory-divide-context-management-by-failure-mode"]
provenance_urls: ["https://www.ahood.dev/blog/model-managed-context-compaction", "https://platform.claude.com/cookbook/tool-use-context-engineering-context-engineering-tools", "https://www.anthropic.com/research/effective-context-engineering-for-ai-agents", "https://addyosmani.com/blog/ai-coding-workflow/", "https://blog.anthropic.com/building-effective-agents"]
refutation_status: "untested"
answers_questions: ["What metrics best measure what a compaction summary loses, and how do you tune the compaction trigger so it preserves the high-value details a probe shows are at risk?"]
links: [{"to": "clearing-compaction-and-memory-divide-context-management-by-failure-mode", "rel": "extends", "why": "A builds on B's compaction/clearing/memory division of labor by adding a per-model measurement of compaction timing and showing how the same instruction moves models very differently."}]
created: "2026-12-03T01:04:40Z"
date: "2026-12-03"
---
Agent synthesis

Compaction timing is a harness decision the agent can override, and the right trigger must be measured per model rather than copied from a default. Harness-driven compaction summarizes at a fixed 80% of budget and keeps the initial instructions plus the 10 most recent events. Model-driven management hands the agent a collapse operation, a retrieve-by-tag operation for archived originals, a live usage indicator, an instruction to compact only at 85% usage, and a warning near the limit. The NVIDIA experiment behind the new source shows the two policies diverge hard: at a 32K budget, GPT-6.1 Sol rose from 21% to 56% on OfficeQA Pro v2, while Claude Opus 5.5 adopted the API in only 4% of tasks and trailed the harness baseline until the budget was large.

Two numbers make the tradeoff legible: the compression factor c = Tin(rk)/Tin(rk+1) and the timing tau = u_first/B, the budget share in use at the first call. One timing instruction moved the models by very different amounts: without the "wait until 85%" instruction, Kimi's median first compaction fell from about 84% of the budget to 29% at 128K and DeepSeek's from 83% to 40% at 256K, and those variants scored about 8 points below the harness baseline at 128K and above, while GPT barely moved. Model-driven runs also cut cumulative input tokens, with Kimi at 32K processing 41% fewer (36M vs. 62M) while scoring 43% vs 41%. Median compression is GPT 3.7x, Kimi 2.1x, DeepSeek 1.8x, Opus 1.5x, and GPT reaches back into the archive after 19% of its compactions while Kimi and DeepSeek do so 7% and 3% of the time.

Read against the existing compaction-and-memory note, the two sources fit. The cookbook note tunes the trigger per workload and shows a ~2,783-token summary keeping all three high-level facts while losing all three obscure specifics; the new source adds the instrument that turns that knob into a measurement, and shows the same instruction spanning nearly unmatched moves across models. The division of labor still holds (compaction for the conversation that cannot be re-fetched, clearing for the bulky output that can, memory for what must outlive the session) (see: context management divides by failure mode), but its trigger is a policy with a known effect, not a constant. The cookbook note also misses a serving cost the new source surfaces: compacting invalidates the KV cache after the edit point, so a shorter prompt is not automatically cheaper; a suffix-KV-reuse prototype cut prefill compute 4-15% per request in SGLang with Qwen3.6-27B. Measure tau and compression per model, set the trigger from that, and treat the 85% instruction as a per-model starting point rather than a universal constant.

## Where it comes from

- [[notes-on-should-the-model-decide-when-to-compact-its-context|Should the Model Decide When to Compact Its Context?]]

## What this builds on

- [[clearing-compaction-and-memory-divide-context-management-by-failure-mode|Clearing, compaction, and memory divide context management by failure mode]]

## How it relates

- Extends [[clearing-compaction-and-memory-divide-context-management-by-failure-mode|Clearing, compaction, and memory divide context management by failure mode]]: A builds on B's compaction/clearing/memory division of labor by adding a per-model measurement of compaction timing and showing how the same instruction moves models very differently.

## Referenced by

- Extended by [[harness-configuration-is-per-model-across-every-knob|Harness configuration is per-model across every knob]]: Note A generalizes Note B’s per-model compaction-timing measurement into a broader per-model harness-configuration rule across every knob.

## Entities mentioned

- [[Entities/Method/harness-driven-compaction|Harness-driven compaction]] (Method)
- [[Entities/Method/model-driven-management|Model-driven management]] (Method)
- [[Entities/Tool/claude-opus-5.5|Claude Opus 5.5]] (Tool)
- [[Entities/Tool/deepseek|DeepSeek]] (Tool)
- [[Entities/Tool/gpt-6.1-sol|GPT-6.1 Sol]] (Tool)
- [[Entities/Tool/kimi|Kimi]] (Tool)
- [[Entities/Tool/qwen3.8-27b|Qwen3.8-27B]] (Tool)
- [[Entities/Tool/sglang|SGLang]] (Tool)
- [[Entities/Dataset/officeqa-pro-v2|OfficeQA Pro v2]] (Dataset)
- [[Entities/Metric/compression|compression]] (Metric)
