---
type: "source-note"
title: "Notes on: Tool-Selection Failures and the Readout Bottleneck: Why Your Agent Sees the Right Tool but Picks the Wrong One — and How Codex CLI’s Filtering Stack Closes the Gap"
raw: "tool-selection-failures-and-the-readout-bottleneck-why-your-agent-sees-the-right-tool-but"
url: "https://codex.danielvaughan.com/2026/07/04/tool-selection-failures-llm-agents-readout-bottleneck-codex-cli-minimal-tool-filtering-enabled-tools/"
created_at: "2026-12-16T03:03:29Z"
updated_at: "2026-12-16T03:03:29Z"
---

# Notes on: Tool-Selection Failures and the Readout Bottleneck: Why Your Agent Sees the Right Tool but Picks the Wrong One — and How Codex CLI’s Filtering Stack Closes the Gap

- Source: [[tool-selection-failures-and-the-readout-bottleneck-why-your-agent-sees-the-right-tool-but]]
- Link: <https://codex.danielvaughan.com/2026/07/04/tool-selection-failures-llm-agents-readout-bottleneck-codex-cli-minimal-tool-filtering-enabled-tools/>

## What it says

An article on why tool-heavy agents pick the wrong tool despite a clear tool surface: three papers (Chen's attention-segment account of tool-selection failures, Repantis et al.'s 99% Success Paradox, and Suresh Babu and Ganesh Iyer's Causal Minimal Tool Filtering) converge on a readout bottleneck at output generation, not retrieval. The article maps the findings onto Codex CLI's filtering stack (enabled_tools allow lists, deferred tool search, approval modes, token limits) and argues that reducing the candidate set before the readout layer is the highest-leverage intervention.

## Claims drawn from this source

- **The gold tool is usually correctly attended but mis-committed at readout.** Across ten models (3-32B) on 198 real BFCL failures, the attention mechanism identifies the gold tool as the most-attended segment 80% of the time against a 21% random baseline; the gold tool is under-attended in only 10% of failure cases. The failure happens during output generation, not retrieval.
- **Readout-side interventions recover far more failures than input-side prompt engineering.** Reordering or duplicating tool definitions recovers at most 23% of failures; readout-side interventions (attention-logit bias and residual-stream steering) recover 59-91%, overlapping with Jaccard similarity 0.865.
- **A training-free confidence-gated selector closes the gap at ~15ms overhead.** Using per-segment attention, the selector closes 11.9 points on BFCL and 14.9 points on Seal-Tools against 226-283ms baseline generation; the effect is concentrated in the final quarter of transformer layers, and boosting attention in earlier layers degrades performance.
- **Near-perfect selectors collapse at high candidate counts.** When all tool definitions are injected at once, even a perfect selector achieves roughly 0.02 bits of selectivity over random chance, and the collapse boundary is reached faster for tools than for documents because the candidate count is small enough that marginal confusion compounds.
- **Causal minimal tool filtering cuts the candidate surface by 99x.** CMTF uses precondition-effect contracts to expose only the minimal next-step tool frontier; across 102 tasks, 100 tools, four LLM backends and 2,448 runs, visible tools per step fell from 100 to 1, token usage dropped ~90% versus all-tools exposure, and task success matched the strongest causal baseline.
- **The gated selector does not transfer to multi-turn scenarios, and name-forcing hurts argument quality.** The confidence-gated selector still breaks 2.7% of previously successful calls and does not transfer to multi-turn scenarios where readout dynamics change; Chen's hard name-forcing protocol shows AST scores drop 19.1 points below free generation.
- **Architectural filtering: enabled_tools, deferred loading, approval gates, and output token limits.** Codex CLI implements the principle at configuration level: per-server enabled_tools allow lists as a causal frontier, default tool search since v0.142.2 with deferred schemas, approval_mode prompt for destructive tools, and tool_output_token_limit to keep context clean against the lost-in-the-middle effect (gold tools in first position attended with coefficient 0.0449 versus 0.0271 in middle positions).
