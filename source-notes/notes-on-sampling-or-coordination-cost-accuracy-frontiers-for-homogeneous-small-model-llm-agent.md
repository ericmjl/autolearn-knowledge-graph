---
type: "source-note"
title: "Notes on: Sampling or Coordination? Cost-Accuracy Frontiers for Homogeneous Small-Model LLM Agent Workflows"
raw: "sampling-or-coordination-cost-accuracy-frontiers-for-homogeneous-small-model-llm-agent"
url: "https://aipapers.ai/paper/27162806"
created_at: "2026-12-22T22:02:55Z"
updated_at: "2026-12-22T22:02:55Z"
---

# Notes on: Sampling or Coordination? Cost-Accuracy Frontiers for Homogeneous Small-Model LLM Agent Workflows

- Source: [[sampling-or-coordination-cost-accuracy-frontiers-for-homogeneous-small-model-llm-agent]]
- Link: <https://aipapers.ai/paper/27162806>

## What it says

The authors compare multi-agent coordination workflows (debate, generator-evaluator, planner-executor) against self-consistency (SC) and single-call baselines for homogeneous small language models, asking whether coordinating calls beats repeated sampling at equal token budget. On Qwen2.5-3B-Instruct (4-bit, local) across GSM8K, MATH, MMLU, MMLU-Pro engineering and HumanEval, no debate, generator-evaluator or planner-executor workflow was detectably more accurate than the best SC or single-call configuration at equal or lower total-token cost. On the hardest MATH levels 4 and 5, every workflow scored 5 to 8 points below SC of no greater cost.

## Claims drawn from this source

- **Debate costs more tokens without more accuracy.** On GSM8K and MATH, debate used 3.1 times the tokens of the cheapest SC configuration that is at least as accurate.
- **Hardest MATH problems penalize coordination.** On MATH levels 4 and 5, under a protocol fixed before any SC or coordination accuracy was computed, every workflow scored 5 to 8 points below SC of no greater cost.
- **The verdict replicates across four more models.** Two Qwen3 thinking models, Phi-4-mini and Qwen2.5-3B unquantized gave the same verdict under total and output tokens.
- **Why thinking models change the picture.** The thinking models' long private reasoning made debate cheaper than eight SC samples, though four stayed cheaper.
- **Token totals overstate energy cost.** A generated token used 29 to 39 times the measured GPU energy of a prompt token (code, GSM8K), so token totals overstate the energy of workflows that resend transcripts.
- **A reusable dominance test is released.** The authors release a cost-matched dominance test for any cost unit and give the price ratio at which SC stops being cheaper than debate; identical reruns can move beyond their within-run intervals.
