---
type: "source-note"
title: "Notes on: Prod-Ready Probes for Gemini"
raw: "prod-ready-probes-for-gemini"
url: "https://www.emergentmind.com/papers/2601.11516"
created_at: "2026-12-27T14:04:13Z"
updated_at: "2026-12-27T14:04:13Z"
---

# Notes on: Prod-Ready Probes for Gemini

- Source: [[prod-ready-probes-for-gemini]]
- Link: <https://www.emergentmind.com/papers/2601.11516>

## What it says

Google's team on production-ready activation probes for Gemini: probes fail to generalize under distribution shifts, especially the short-to-long-context move, so they design new probe architectures (MultiMax and Max-of-Rolling-Means with Attention), pair them in a two-level cascade with a prompted LLM fallback, and deploy them in user-facing Gemini instances. They also show AlphaEvolve can automate probe architecture search and adaptive red-teaming.

## Claims drawn from this source

- **Probes fail to generalize under production distribution shifts, especially short-to-long context.** Prior work showed activation probes as promising misuse mitigation, but the shift from short-context to long-context inputs is difficult for existing probe architectures. Probes must also handle multi-turn conversations, static jailbreaks, and adaptive red teaming, and they heavily penalize overtriggering on benign inputs.
- **MultiMax and Max-of-Rolling-Means with Attention beat existing probe designs on long contexts.** The team introduces MultiMax, which replaces softmax aggregation with per-head hard maxima, and a Max of Rolling Means with Attention probe that slides a small window across the text and takes the maximum attention-weighted average. Both outperform older designs on very long inputs; softmax weighting causes overtriggering on long contexts.
- **Smart probe designs avoid the ~22x cost of training on million-token inputs.** Training probes directly on million-token inputs is possible but about 22x more expensive; attention probes have sufficient capacity to handle long contexts if given enough data. Architecture choice helps more than random seed sweeps, though several seeds still give a small boost.
- **Two-level probe-then-LLM cascade beats either alone at ~1/50th the cost.** Level one is a cheap probe; level two is a prompted LLM invoked only for uncertain bands. The cascade achieves better accuracy than either approach alone at a tiny fraction of the cost: typical deferral under 10%, roughly 1/50th the cost, and lower test loss than LLM-only.
- **These probes are already deployed in user-facing Gemini instances.** The findings informed the successful deployment of misuse mitigation probes in user-facing instances of Gemini, Google's frontier LLM, to stop cyber misuse while minimizing false alarms on legitimate requests.
- **Adaptive attackers still succeed sometimes; no single method is best.** Adaptive red-teaming jailbreaks still sometimes succeed, and no single probe design was best for every situation. Choosing the architecture helps more than seeds, and residual risk persists regardless of architecture; ongoing monitoring and defense-in-depth are necessary.
- **AlphaEvolve can automate probe architecture search and adaptive red-teaming.** Early results show AlphaEvolve discovering a probe that outperforms other baselines with bootstrap probability above 0.95, and generating stronger adaptive attacks for testing, speeding up AI safety research.
