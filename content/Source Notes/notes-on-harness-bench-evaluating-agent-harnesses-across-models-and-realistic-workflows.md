---
type: "source-note"
title: "Notes on: Harness-Bench: Evaluating Agent Harnesses across Models and Realistic Workflows"
raw: "harness-bench-evaluating-agent-harnesses-across-models-and-realistic-workflows"
url: "https://arxiv.org/html/2605.27922"
created_at: "2026-12-04T20:03:27Z"
updated_at: "2026-12-04T20:03:27Z"
created: "2026-12-04T20:03:27Z"
date: "2026-12-04"
---
- Archived full text: [[harness-bench-evaluating-agent-harnesses-across-models-and-realistic-workflows|Full archived text, with credits]]
- Link: <https://arxiv.org/html/2605.27922>

## What it says

The authors compare seven agent harnesses across ten model backends on 300 sandboxed workflow tasks. Each harness runs against shared inputs and initial environments while keeping its native prompting, tools, context management, and recovery behavior. Task-specific oracles score final artifacts module by module, awarding partial credit for completed requirements under hard safety gates. The result is model-dependent: no harness leads across all ten backends, GLM-5.3's full-credit rate varies by 13.5 percentage points across harnesses, and the harness that wins on mean score can lose on complete delivery.

## Claims drawn from this source

- **No harness leads across all ten backends.** General-task score gaps range from 5.0 to 9.5 points within nine models, and reach 39.2 for Qwen. OpenCode exceeds Codex by 13.5 points in full-credit attainment with GLM-5.3.
- **Harness ranking depends on the delivery objective.** OpenCode leads mean score at 66.3, but OpenClaw leads full-credit attainment at 27.1 with the lowest API cost at $0.153 per task. Luna's quality-cost frontier contains three harnesses under mean score, four under R0.8, and only OpenClaw under R1.
- **Higher spend can mean lower delivery.** With GPT-5.6 Sol, Nanobot incurs 2.97 times OpenClaw's API cost and still achieves lower full-credit attainment (24.82% versus 31.02%). Nanobot averages 38.45 requests per task with Sol, versus 9.38 to 15.01 for the other harnesses.
- **Per-model harness selection improves held-out full credit.** Choosing a separate harness per model on training tasks improves held-out full-credit attainment by 2.53 to 2.73 percentage points over a single shared harness. Mean-score gains stay within +/-0.14 points, and R0.8 gains within 0.31 points.
- **Higher mean performance tracks lower harness sensitivity.** Spearman's rho is -0.76, or -0.67 excluding Qwen. Higher-scoring models vary less in mean score across harnesses, yet full delivery stays sensitive: GPT Sol has the highest mean score but a 9.12-point full-credit spread.
- **Local checks miss omitted requirements.** GPT Luna under Hermes downloads only the resume, sends an unnecessary reminder, and records a still-valid declaration as missing. Hermes later verifies the selected files and hashes without detecting the omission, leaving the outputs mutually consistent but incomplete.
- **Repaired tool calls do not restore delivery.** Qwen-Goose eventually reads the controller and queries the database for certificate recovery but writes no plan and leaves six artifacts absent. OpenCode writes its plan by request 8 and executes the recovery.

## Entities mentioned

- [[Entities/Tool/codex|Codex]] (Tool)
- [[Entities/Tool/glm-5.3|GLM-5.3]] (Tool)
- [[Entities/Tool/gpt-luna|GPT Luna]] (Tool)
- [[Entities/Tool/gpt-5.6-sol|GPT-5.6 Sol]] (Tool)
- [[Entities/Tool/hermes|Hermes]] (Tool)
- [[Entities/Tool/nanobot|Nanobot]] (Tool)
- [[Entities/Tool/openclaw|OpenClaw]] (Tool)
- [[Entities/Tool/opencode|OpenCode]] (Tool)
- [[Entities/Tool/qwen|Qwen]] (Tool)
- [[Entities/Tool/qwen-goose|Qwen-Goose]] (Tool)
- [[Entities/Paper/harness-bench|Harness-Bench]] (Paper)
