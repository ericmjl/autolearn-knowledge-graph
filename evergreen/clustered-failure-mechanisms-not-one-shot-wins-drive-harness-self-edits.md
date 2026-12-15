---
type: "evergreen"
title: "Clustered failure mechanisms, not one-shot wins, drive harness self-edits"
created_at: "2026-12-15T10:14:14Z"
updated_at: "2026-12-15T10:14:14Z"
inputs: ["notes-on-self-harness-harnesses-that-improve-themselvesthanks-corresponding-authors", "regret-guided-gating-turns-harness-selection-into-a-non-regression-decision"]
provenance_urls: ["https://arxiv.org/html/2606.09498v1", "https://arxiv.org/html/2611.23476v1", "https://arxiv.org/html/2607.12227v4", "https://lilianweng.github.io/posts/2026-07-04-harness/", "https://addyo.substack.com/p/agentic-verification", "https://hamel.dev/blog/posts/evals/", "https://eugeneyan.com/writing/cybersecurity-evals", "https://eugeneyan.com/writing/public-evals", "https://arxiv.org/abs/2407.01502", "https://arxiv.org/abs/2401.07339", "https://simonwillison.net/2026/Aug/27/breaking-claude-code-opus-5-auto-mode/", "https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/", "https://en.wikipedia.org/wiki/Software_agent", "https://arxiv.org/html/2607.08124v3"]
refutation_status: "untested"
answers_questions: ["How does paired directional regret rank criteria when tasks arrive sequentially rather than in batches?"]
---

# Clustered failure mechanisms, not one-shot wins, drive harness self-edits

Agent synthesis

Clustered failure mechanisms, not one-shot wins, drive harness self-edits. In [[notes-on-self-harness-harnesses-that-improve-themselvesthanks-corresponding-authors|the Self-Harness source note]], a fixed model runs on a held-in split, clusters failed traces by verifier-grounded signatures, orders the clusters by support and estimated actionability, and proposes K diverse yet minimal edits in a bounded proposer role; an edit is promoted only when it improves at least one split without degrading the other. In [[regret-guided-gating-turns-harness-selection-into-a-non-regression-decision|the regret-gating note]], gating must separate a regression from a gap, so a criterion the latest promotion broke outranks one that is merely unsolved, with a held-out oracle as the post-selection audit. The synthesis is that the two gates sit in the same sequential loop at different points: cluster-level evidence decides which mechanism the proposer targets, and the non-regression gate decides whether the edit is safe to keep, which is why a harness that self-edits under sequential tasks cannot run one scalar pass-rate screen.

The numbers carry the claim. Self-Harness reports held-out pass rates rising from 40.5% to 61.9% for MiniMax M2.5, 23.8% to 38.1% for Qwen3.5-35B-A3B, and 42.9% to 57.1% for GLM-5, with held-in gains up to 138% relative for the weakest backend. The promoted edits are model-specific and concrete: early artifact creation with a tool-message limit for MiniMax M2.5, dependency prechecking with retry discipline and tool-error middleware for Qwen3.5, persistent environment settings across shell sessions and an exploration-to-implementation transition for GLM-5. In [[regret-guided-gating-turns-harness-selection-into-a-non-regression-decision|the regret-gating note]], the same shape holds at scale: 19/19 non-regressive execution-gated promotions across the suites, zero stream-mean drops across 12 block transitions, and a 54.5% cut in tokens per task.

Sequential tasks change the shape of the gate. Evidence arrives recurrently, cluster by cluster, rather than as a single batch, so the harness that self-edits must cluster symptoms first and promote edits only through a regression gate, and keep the held-out scorer outside as an audit step. Start with one loop: cluster, propose narrowly, gate, merge. Then add paired-regret ranking once the harness carries more than one criterion of interest.

## Where it comes from

- [[notes-on-self-harness-harnesses-that-improve-themselvesthanks-corresponding-authors|Self-Harness: Harnesses That Improve ThemselvesThanks: Corresponding Authors]]

## What this builds on

- [[regret-guided-gating-turns-harness-selection-into-a-non-regression-decision|Regret-guided gating turns harness selection into a non-regression decision]]
