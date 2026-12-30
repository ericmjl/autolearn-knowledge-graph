---
type: "source-note"
title: "Notes on: MASPrism: Lightweight Failure Attribution for Multi-Agent Systems Using Prefill-Stage Signals"
raw: "masprism-lightweight-failure-attribution-for-multi-agent-systems-using-prefill-stage"
url: "https://arxiv.org/abs/2605.07509"
created_at: "2026-12-30T02:01:30Z"
updated_at: "2026-12-30T02:01:30Z"
---

# Notes on: MASPrism: Lightweight Failure Attribution for Multi-Agent Systems Using Prefill-Stage Signals

- Source: [[masprism-lightweight-failure-attribution-for-multi-agent-systems-using-prefill-stage]]
- Link: <https://arxiv.org/abs/2605.07509>

## What it says

MASPrism attributes failure in long multi-agent execution traces without decoding: it mines prefill-stage signals from a small language model (token-level negative log-likelihood and attention weights), reconstructs a focused diagnostic prompt, and ranks failure-source candidates on a second prefill pass. With Qwen3-0.6B it beats the best baseline by 33.41% on Who&When-HC and up to 89.50% relative improvement on TRAIL over proprietary LLMs including Gemini-2.5-Pro, at 2.66 seconds per trace, zero output tokens.

## Claims drawn from this source

- **Prefill-stage signals avoid decoding.** MASPrism extracts token-level negative log-likelihood and attention weights during a prefill pass to identify symptom-like steps and earlier candidate sources, without decoding.
- **Two prefill passes reconstruct the diagnostic.** After the first pass, MASPrism reconstructs a focused diagnostic prompt and performs a second prefill pass to rank failure-source candidates.
- **Small model beats larger baselines.** Using Qwen3-0.6B as the SLM, MASPrism achieves the best performance on three of the four evaluated subsets across Who&When and TRAIL, improving Top-1 accuracy on Who&When-HC by 33.41% over the best baseline.
- **Beats proprietary LLMs on TRAIL.** On TRAIL, MASPrism outperforms strong proprietary LLMs including Gemini-2.5-Pro, with up to 89.50% relative improvement.
- **Fast and zero-output.** MASPrism processes each trace in 2.66 seconds on average, achieving a 6.69x speedup over the single-pass prompting baseline, with zero output tokens.
