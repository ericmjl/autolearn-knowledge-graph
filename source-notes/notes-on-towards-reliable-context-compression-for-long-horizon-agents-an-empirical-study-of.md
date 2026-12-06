---
type: "source-note"
title: "Notes on: Towards Reliable Context Compression for Long-Horizon Agents: An Empirical Study of Execution Instability"
raw: "towards-reliable-context-compression-for-long-horizon-agents-an-empirical-study-of"
url: "https://arxiv.org/html/2608.06503"
created_at: "2026-12-06T21:04:03Z"
updated_at: "2026-12-06T21:04:03Z"
---

# Notes on: Towards Reliable Context Compression for Long-Horizon Agents: An Empirical Study of Execution Instability

- Source: [[towards-reliable-context-compression-for-long-horizon-agents-an-empirical-study-of]]
- Link: <https://arxiv.org/html/2608.06503>

## What it says

The authors show that recurrent context compression distorts recent interactions, increasing blocked actions, repeated exploration, and cross-run instability, and they introduce TRACE, a boundary-local framework that scores each compaction event through paired closed-loop continuations and optimizes the compression prompt on summary preferences while keeping all models frozen.

## Claims drawn from this source

- **Recurrent compression attenuates recent interaction updates.** Retaining a raw update yields divergence 0.149 from full-history behavior, compressing it into the updated summary raises divergence to 0.233, and omitting it produces 0.289. Compressed POST continuations produce 0.108 more blocked/error actions than pre-compaction PRE continuations at the first step, with the effect remaining positive throughout the continuation.
- **Summary compaction does not uniformly beat FIFO truncation.** On AppWorld, at 16K, 8K, and 4K budgets, FIFO matches or slightly exceeds summary-based execution; only at the tightest budget does summarization win, at 72.8% versus FIFO's 42.2%.
- **Compression converts reliably solved tasks into intermittently solved ones.** Under stronger compression, the gap between Pass@2 and Pass2 widens substantially: tasks that were reliably solved at full context become only intermittently solved, and longer-horizon tasks degrade more sharply as budgets shrink.
- **Summary replacement impairs terminal completion.** At a 2K token budget, summary-conditioned agents terminate in only 44.6% of samples, with 37.3% using the required output form, compared with 77.2%/68.1% for FIFO and 66.6%/60.6% for full history. The deficit persists at 4K and 8K.
- **TRACE evaluates each compaction boundary, not the terminal outcome.** From the same environment state, paired PRE and POST continuations are rolled out closed-loop through the original tools; the compression-induced burden counts blocked actions and repeated tool calls beyond the pre-compaction control. Boundary-level supervision avoids confounding compression errors with the frozen agent's intrinsic variability.
- **TRACE improves task performance and reliability without touching model parameters.** On AppWorld test-normal, TRACE reaches 77.1% accuracy, 67.3% Pass2, and 86.9% Pass@2, beating Prompting-O's 71.4%, 59.5%, and 83.3%, and keeps average steps close to full context while using less than half its peak context, especially on hard tasks at 63.5% accuracy.
- **The MiniMax-M3-optimized prompt transfers to a different model without re-optimization.** Applied to Kimi-K2.7-Code with no further prompt optimization, the transferred template exceeds full context in overall accuracy (84.5% vs 82.7%) and Pass2 (79.2% vs 73.8%), with a 20.8-point Pass2 gain on medium tasks.
- **Compaction fires when compressible history exceeds the budget and the recent turn stays verbatim.** In the harness, compaction is triggered when the compressible history exceeds the token budget, while the most recent interaction turn is preserved verbatim. The final template is selected on the development split by a two-run Pass2, not by terminal outcomes inside the boundary-local verifier.
