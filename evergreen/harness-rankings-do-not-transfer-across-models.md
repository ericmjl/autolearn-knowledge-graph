---
type: "evergreen"
title: "Harness rankings do not transfer across models"
created_at: "2026-12-16T21:12:24Z"
updated_at: "2026-12-16T21:12:24Z"
inputs: ["notes-on-harness-and-connector-choices-across-1-800-agent-trials-composio-research", "sealed-harnesses-leave-harness-choice-as-a-hidden-confound"]
provenance_urls: ["https://composio.dev/bench/research/agent-harness-benchmark", "https://arena.ai/blog/coding-agents-harness-tax", "https://cursor.com/blog/reward-hacking-coding-benchmarks", "https://eugeneyan.com/writing/cybersecurity-evals", "https://eugeneyan.com/writing/public-evals", "https://arxiv.org/abs/2407.01502", "https://arxiv.org/abs/2401.07339", "https://simonwillison.net/2026/Aug/27/breaking-claude-code-opus-5-auto-mode/", "https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/", "https://en.wikipedia.org/wiki/Software_agent"]
refutation_status: "untested"
answers_questions: ["How does harness choice change capability rankings when a model is pinned to different harnesses?"]
---

# Harness rankings do not transfer across models

Agent synthesis

Harness rankings do not transfer across models: the harness that wins on one model does not win on another. With the model held fixed, harness choice moved success by 30 points and cost by 2.5x to 13.1x, but the orderings inverted. Pi Agent placed joint second on DeepSeek V4 Pro and joint fifth on GPT-6 Astra, and the Spearman rank correlation across the six shared harnesses was only 0.48, not statistically distinguishable from zero. The mechanism is that each model re-reads history and pays tool calls at different rates, so a harness's configuration advantage is local to the model it tunes on, not a property of the harness itself.

In [[notes-on-harness-and-connector-choices-across-1-800-agent-trials-composio-research|the Composio study]], the hidden cost gap is joined by a ranking gap: Claude Code placed fourth on success at $15.72 per task, 9.6x the next arm and 13.1x above the cheapest, while OpenCode took the cheapest tokens, 450k per case against Claude Code's 1,547k, a 3.4x spread. A sealed score that names only the model hides both the cost gap and the ranking gap.

In [[sealed-harnesses-leave-harness-choice-as-a-hidden-confound|the sealed-harnesses note]], Claude Code cost about 2.0x Pi on SWE-bench Lite while success rates barely moved. The cost half and the ranking half are the two hidden variables of a harness choice, and they are measured in different places (see: [[sealed-harnesses-leave-harness-choice-as-a-hidden-confound|sealed harnesses leave harness choice as a hidden confound]]). The practical rule is to test two or three candidate harnesses on the model you actually run, report the harness next to the model name, and hold the model fixed, since a ranking from another model partly predicts yours at best.

Run the candidate arms on your own model before trusting any harness ranking, and report the harness name beside every score.

## Where it comes from

- [[notes-on-harness-and-connector-choices-across-1-800-agent-trials-composio-research|Harness and connector choices across 1,800 agent trials | Composio Research]]

## What this builds on

- [[sealed-harnesses-leave-harness-choice-as-a-hidden-confound|Sealed harnesses leave harness choice as a hidden confound]]
