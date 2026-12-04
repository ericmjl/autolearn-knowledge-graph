---
type: "evergreen"
title: "Re-measure per-model harness fit when models or the task mix change"
created_at: "2026-12-04T20:06:40Z"
updated_at: "2026-12-04T20:06:40Z"
inputs: ["notes-on-harness-bench-evaluating-agent-harnesses-across-models-and-realistic-workflows", "harness-configuration-is-per-model-across-every-knob"]
provenance_urls: ["https://arxiv.org/html/2605.27922", "https://www.langchain.com/blog/tuning-the-harness-not-the-model-a-nemotron-3-ultra-playbook", "https://www.ahood.dev/blog/model-managed-context-compaction", "https://platform.claude.com/cookbook/tool-use-context-engineering-context-engineering-tools", "https://www.anthropic.com/research/effective-context-engineering-for-ai-agents", "https://addyosmani.com/blog/ai-coding-workflow/", "https://blog.anthropic.com/building-effective-agents"]
refutation_status: "untested"
answers_questions: ["How do you keep a per-model harness fit current as models and tasks drift?"]
created: "2026-12-04T20:06:40Z"
date: "2026-12-04"
---
Agent synthesis

A harness fit is a snapshot, so a new model or a shifting task mix needs a fresh measurement, not an inherited default. The mechanism is that a harness carries the prompt, tool descriptions, middleware, and compaction guidance for one specific model and task mix; each knob re-fits to the model, and the fit dies when the model or the task mix changes. The paper reports Harness-Bench results: on 274 general tasks and 1,408 scored modules, no harness leads across all ten backends. GLM-5.3's general-task full-credit rate varies by 13.5 percentage points across harnesses, and Qwen's spread reaches 39.2 points. The delivery objective moves the ranking: OpenCode leads mean score at 66.3, while OpenClaw leads full-credit attainment at 27.1 and the lowest API cost at $0.153 per task. Luna's quality-cost frontier contains three harnesses under mean score, four under R0.8, and only OpenClaw under full credit.

The harness-configuration note describes the same discipline from the knob side: the Nemotron playbook tunes the prompt, tool descriptions, middleware, and compaction guidance per model and promotes changes through a cheap screen then a broad run, only when they repeat across trials and regress nothing. Compaction timing is measured per model, as tau and compression factor. Harness-Bench adds the measurement discipline to the rule: pick the delivery metric you actually ship, run the paired evaluation per model, and select per model instead of sharing a single harness. The paper reports that per-model selection improves held-out full-credit attainment by 2.53 to 2.73 points over a single shared harness, while mean-score gains stay within +/-0.14 points.

What wins on mean score need not win on complete delivery. A harness can run cheap yet deliver less: with GPT-5.6 Sol, Nanobot spends 2.97 times OpenClaw's API cost and still lands a lower full-credit rate (24.82% versus 31.02%). High partial credit hides unfinished work: general-task R0.8 is 50.81% while full credit is 26.22%, so the average conceals the runs that failed to ship. (see: harness configuration is per-model across every knob)

When the fleet, the tasks, or the delivery standard changes, re-run the paired harness evaluation on the new model and task mix, score full-credit attainment next to mean score, and promote only changes that repeat on held-out tasks.

## Where it comes from

- [[notes-on-harness-bench-evaluating-agent-harnesses-across-models-and-realistic-workflows|Harness-Bench: Evaluating Agent Harnesses across Models and Realistic Workflows]]

## What this builds on

- [[harness-configuration-is-per-model-across-every-knob|Harness configuration is per-model across every knob]]

## Entities mentioned

- [[Entities/Concept/single-shared-harness|single shared harness]] (Concept)
- [[Entities/Method/paired-evaluation|paired evaluation]] (Method)
- [[Entities/Method/per-model-selection|per-model selection]] (Method)
- [[Entities/Tool/glm-5.3|GLM-5.3]] (Tool)
- [[Entities/Tool/gpt-5.6-sol|GPT-5.6 Sol]] (Tool)
- [[Entities/Tool/nanobot|Nanobot]] (Tool)
- [[Entities/Tool/openclaw|OpenClaw]] (Tool)
- [[Entities/Tool/opencode|OpenCode]] (Tool)
- [[Entities/Metric/api-cost|API cost]] (Metric)
- [[Entities/Metric/full-credit-attainment|full-credit attainment]] (Metric)
- [[Entities/Metric/mean-score|mean score]] (Metric)
- [[Entities/Paper/harness-bench|Harness-Bench]] (Paper)
