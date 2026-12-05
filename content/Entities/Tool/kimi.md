---
title: "Kimi"
---

Kimi is a model developed by Moonshot AI; it shows model-specific compaction behavior, with median first compaction falling from about 84% to 29% of the budget at 128K and 41% fewer cumulative input tokens at 32K.

**Type:** Tool  
**Mentioned in:** 4 notes

## Notes that mention it

- [[Evergreen Notes/compaction-timing-is-a-per-model-measurement-not-a-fixed-harness-trigger|Compaction timing is a per-model measurement, not a fixed harness trigger]] — "Kimi's median first compaction fell from about 84% of the budget to 29% at 128K"
- [[Evergreen Notes/harness-configuration-is-per-model-across-every-knob|Harness configuration is per-model across every knob]] — "Kimi's median first compaction fell from about 84% to 29% of the budget at 128K"
- [[Source Notes/notes-on-disrupting-a-coordinated-model-distillation-campaign|Notes on: Disrupting a coordinated model-distillation campaign]] — "a core cluster is attributed to individuals associated with Moonshot AI, the developer of Kimi."
- [[Source Notes/notes-on-should-the-model-decide-when-to-compact-its-context|Notes on: Should the Model Decide When to Compact Its Context?]] — "Kimi processes 41% fewer cumulative input tokens"

## Relations

- contrasts with [[Entities/Tool/gpt|GPT]] — "without the wait-until-85% instruction, Kimi's median first compaction fell from about 84% to 29% of the budget at 128K while GPT barely moved" ([[Evergreen Notes/harness-configuration-is-per-model-across-every-knob|Harness configuration is per-model across every knob]])
- depends on [[Entities/Concept/wait-until-85-instruction|wait-until-85% instruction]] — "without the wait-until-85% instruction, Kimi's median first compaction fell from about 84% to 29% of the budget at 128K while GPT barely moved" ([[Evergreen Notes/harness-configuration-is-per-model-across-every-knob|Harness configuration is per-model across every knob]])
- measured by [[Entities/Metric/compression|compression]] — "Median compression is GPT 3.7x, Kimi 2.1x, DeepSeek 1.8x, Opus 1.5x" ([[Evergreen Notes/compaction-timing-is-a-per-model-measurement-not-a-fixed-harness-trigger|Compaction timing is a per-model measurement, not a fixed harness trigger]])
- measured by [[Entities/Concept/cumulative-input-tokens|cumulative input tokens]] — "Kimi processes 41% fewer cumulative input tokens (36M vs. 62M)" ([[Source Notes/notes-on-should-the-model-decide-when-to-compact-its-context|Notes on: Should the Model Decide When to Compact Its Context?]])
- proposed by [[Entities/Organization/moonshot-ai|Moonshot AI]] — "a core cluster is attributed to individuals associated with Moonshot AI, the developer of Kimi." ([[Source Notes/notes-on-disrupting-a-coordinated-model-distillation-campaign|Notes on: Disrupting a coordinated model-distillation campaign]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
