---
type: "evergreen"
title: "Inconclusive-failure rate extends the focused-vs-full gap to multi-turn trajectories"
created_at: "2026-12-30T05:07:54Z"
updated_at: "2026-12-30T05:07:54Z"
inputs: ["notes-on-diagnosing-and-mitigating-context-rot-in-long-horizon-search", "the-focused-vs-full-prompt-gap-is-the-metric-that-tells-you-which-tokens-carry-signal"]
provenance_urls: ["https://arxiv.org/html/2606.29718", "https://www.trychroma.com/research/context-rot", "https://www.anthropic.com/research/effective-context-engineering-for-ai-agents", "https://addyosmani.com/blog/ai-coding-workflow/", "https://blog.anthropic.com/building-effective-agents"]
refutation_status: "untested"
answers_questions: ["How do you extend the focused-vs-full prompt gap measurement to multi-turn agent trajectories?"]
---

# Inconclusive-failure rate extends the focused-vs-full gap to multi-turn trajectories

Agent synthesis

Inconclusive-failure rate extends the focused-vs-full gap to multi-turn agent trajectories: instead of one prompt at one length, the instrument names how a trajectory ends, give-up or uncertain incorrect answer, well before the window is exhausted. In [[notes-on-diagnosing-and-mitigating-context-rot-in-long-horizon-search|the ContextRot source]], these inconclusive search failures fire even on easy and moderately difficult queries, so they read as premature termination on queries the model can solve.

The instrument has two parts. A terminal-state taxonomy of give up, uncertain answer, confident answer, and no answer, classified by GPT-OSS-120B with a five-vote majority and 98.7% agreement with human expert labels, turns each trajectory into a named ending, and the inconclusive-failure rate is the share of trajectories that end in give-up or uncertain incorrect answer. A struggle score, the share of steps classified as repeated failed attempts or no progress, predicts the rate within the same trajectory-length bin, and the rate rises as unsuccessful exploration traces accumulate. Simple prompting to continue searching produces only a negligible reduction, so the accumulated context itself is the target.

Set beside [[the-focused-vs-full-prompt-gap-is-the-metric-that-tells-you-which-tokens-carry-signal|the prompt-gap note]], the synthesis is one instrument at two scales: [[the-focused-vs-full-prompt-gap-is-the-metric-that-tells-you-which-tokens-carry-signal|the prompt-gap note]] holds a task constant and varies input length, while the trajectory instrument holds a model and task constant and varies where a growing trace fails to end. Where the focused-vs-full gap says collapse happens, the inconclusive-failure rate says how the collapse arrives, inconclusive or confident.

Mitigation follows the mechanism. Context management is a test-time scaling strategy that lowers peak context length and therefore the upper bound on unsuccessful exploration traces: context isolation via sub-agent calls wins for strong-ability models such as Qwen3.5-397B-A17B, while keep-latest with summarization balances accuracy and cost for weaker models such as GLM-4.7. Behavior-aware parallel sampling, filtering give-up and uncertain-answer trajectories before aggregation, gains 2.6% to 4.9% across three aggregation methods, and on low-ISF datasets such as xbench-DeepSearch, parallel-sampled ReAct can match or beat context management under the same tool-call budget. Measure each long-horizon agent by its ISF rate and its struggle score, not only by final accuracy; pick context management for strong agentic backbones, parallel sampling for low-ISF workloads, and report the rate next to pass rate on every release (see: [[the-focused-vs-full-prompt-gap-is-the-metric-that-tells-you-which-tokens-carry-signal|the focused-vs-full prompt gap is the metric that tells you which tokens carry signal]]).

## Where it comes from

- [[notes-on-diagnosing-and-mitigating-context-rot-in-long-horizon-search|Diagnosing and Mitigating Context Rot in Long-horizon Search]]

## What this builds on

- [[the-focused-vs-full-prompt-gap-is-the-metric-that-tells-you-which-tokens-carry-signal|The focused-vs-full prompt gap is the metric that tells you which tokens carry signal]]
