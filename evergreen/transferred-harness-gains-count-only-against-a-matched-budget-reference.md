---
type: "evergreen"
title: "Transferred-harness gains count only against a matched-budget reference"
created_at: "2027-01-02T17:09:09Z"
updated_at: "2027-01-02T17:09:09Z"
inputs: ["notes-on-harness-transferability-in-llm-agents-what-transfers-across-what-and-how-should-we", "a-held-out-gain-counts-only-if-it-clears-a-matched-budget-baseline", "harness-rankings-do-not-transfer-across-models"]
provenance_urls: ["https://arxiv.org/abs/2612.33451v2", "https://huggingface.co/papers/2607.12227", "https://arxiv.org/html/2607.12227v4", "https://lilianweng.github.io/posts/2026-07-04-harness/", "https://addyo.substack.com/p/agentic-verification", "https://hamel.dev/blog/posts/evals/", "https://eugeneyan.com/writing/cybersecurity-evals", "https://eugeneyan.com/writing/public-evals", "https://arxiv.org/abs/2407.01502", "https://arxiv.org/abs/2401.07339", "https://simonwillison.net/2026/Aug/27/breaking-claude-code-opus-5-auto-mode/", "https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/", "https://en.wikipedia.org/wiki/Software_agent", "https://arxiv.org/html/2607.08124v3", "https://composio.dev/bench/research/agent-harness-benchmark", "https://arena.ai/blog/coding-agents-harness-tax", "https://cursor.com/blog/reward-hacking-coding-benchmarks"]
refutation_status: "untested"
answers_questions: ["What is the minimum held-out panel needed before a harness ranking can be trusted across models?"]
---

# Transferred-harness gains count only against a matched-budget reference

Agent synthesis

Transferred-harness gains only count when the new model clears a matched-budget reference, not just the initial configuration. The mechanism is accounting: a reuse bundles the harness, its search history, and its adaptation budget, so a lift over the initial configuration hides how much of the gain came from reuse and how much came from the budget the new model absorbed. In [[notes-on-harness-transferability-in-llm-agents-what-transfers-across-what-and-how-should-we|the harness-transfer source]], 15 of 22 hand-offs shipped unchanged; the two coding-agent studies reported a transfer lift of 3.4 to 10.1 percentage points over the initial configuration; no individual tool or middleware contribution was isolated in either study; video-agent transfers beat the initial configuration in five of six planner transfers yet fell short of a harness built for the receiving planner in all six; and reuse won in all four domains only once the optimizer inherited and updated the search history. The matched-budget comparison is the same instrument applied to transfer: in [[a-held-out-gain-counts-only-if-it-clears-a-matched-budget-baseline|the held-out matched-budget note]], the split is a measurement instrument, not a verdict, and the reference must sit on the same split. A ranking from one model partly predicts another at best (see: [[harness-rankings-do-not-transfer-across-models|harness rankings do not transfer across models]]), and the transfer verdict has the same locality. Run the transfer and the matched reference on the same held-out split, report both, and treat any reuse that fails to clear the reference as the same search dressed in a new model.

## Where it comes from

- [[notes-on-harness-transferability-in-llm-agents-what-transfers-across-what-and-how-should-we|Harness Transferability in LLM Agents: What Transfers, Across What, and How Should We Measure It?]]

## What this builds on

- [[a-held-out-gain-counts-only-if-it-clears-a-matched-budget-baseline|A held-out gain counts only if it clears a matched-budget baseline]]
- [[harness-rankings-do-not-transfer-across-models|Harness rankings do not transfer across models]]
