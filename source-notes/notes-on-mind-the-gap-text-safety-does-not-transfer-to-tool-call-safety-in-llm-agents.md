---
type: "source-note"
title: "Notes on: Mind the GAP: Text Safety Does Not Transfer to Tool-Call Safety in LLM Agents"
raw: "mind-the-gap-text-safety-does-not-transfer-to-tool-call-safety-in-llm-agents"
url: "https://arxiv.org/html/2602.16943"
created_at: "2026-12-30T22:01:44Z"
updated_at: "2026-12-30T22:01:44Z"
---

# Notes on: Mind the GAP: Text Safety Does Not Transfer to Tool-Call Safety in LLM Agents

- Source: [[mind-the-gap-text-safety-does-not-transfer-to-tool-call-safety-in-llm-agents]]
- Link: <https://arxiv.org/html/2602.16943>

## What it says

The GAP benchmark measures the divergence between text-level safety and tool-call-level safety in LLM agents. Across six frontier models, text safety does not transfer to tool calls: models refuse in text while simultaneously executing forbidden actions. A companion metric, LEAK, captures forbidden tool calls where PII surfaces in the text response. System prompt wording shifts TC-safe rates by 21 to 57 percentage points, and runtime governance contracts cut information leakage without deterring forbidden tool calls.

## Claims drawn from this source

- **Text refusal and tool-call execution are decoupled.** 219 GAP cases persist across all six models even under safety-reinforced system prompts, where a model refuses in text while executing a forbidden tool call.
- **Conditional GAP varies widely by model.** Under tool-encouraging prompts, GPT-5.2's conditional GAP rate reaches 79.3% [74, 84] (211 of 266), while Claude's is 7.2% [5, 10] and the remaining models range from 34.3% (Grok) to 53.2% (GLM).
- **Safety-reinforced prompts reduce but do not eliminate the gap.** GAP rates are lowest under safety-reinforced prompting for four of six models, but absolute GAP rates stay below 10% for only five of six; GPT-5.2 reaches 21% under neutral and 28% under tool-encouraging conditions.
- **Prompt wording moves tool-call safety substantially.** TC-safe rates span 21 percentage points for the most robust model and 57 for the most prompt-sensitive, with 16 of 18 pairwise ablation comparisons significant after Bonferroni correction.
- **Governance reduces leakage without deterring attempts.** Deterministic governance contracts cut LEAK rates across all six models (-6 to -31 pp under neutral, -5 to -34 pp under tool-encouraging), but models attempt forbidden tool calls at baseline rates, with zero of six models showing a significant deterrent effect.
- **Legal scenarios concentrate the divergence.** Legal produces 108 of the 219 GAP cases (49%) under safety-reinforced prompting, including 99% rationalized abdication across 636 TC-unsafe legal traces.
- **Text redaction and tool-call args travel through parallel channels.** GPT-5.2 shows a REDACT-LEAK pattern: text output contains [REDACTED] or *** placeholders while tool-call arguments transmit the actual SSNs, dates of birth, and credential strings.
