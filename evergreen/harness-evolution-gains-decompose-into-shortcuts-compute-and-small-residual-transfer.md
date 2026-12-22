---
type: "evergreen"
title: "Harness-evolution gains decompose into shortcuts, compute, and small residual transfer"
created_at: "2026-12-04T07:02:57Z"
updated_at: "2026-12-22T09:15:22Z"
inputs: ["notes-on-harness-delta-attribution-what-evolves-when-we-talk-about-harness-evolution", "harness-evolution-pays-off-only-with-a-dense-held-out-oracle", "notes-on-harness-delta-attribution-dissecting-gains-from-harness-evolution", "evolved-harnesses-transfer-to-compact-agents-when-the-state-they-encode-is-frozen-not"]
provenance_urls: ["https://wenwen-d.github.io/blog/harness-delta-attribution/", "https://arxiv.org/html/2607.12227v4", "https://lilianweng.github.io/posts/2026-07-04-harness/", "https://addyo.substack.com/p/agentic-verification", "https://hamel.dev/blog/posts/evals/", "https://eugeneyan.com/writing/cybersecurity-evals", "https://eugeneyan.com/writing/public-evals", "https://arxiv.org/abs/2407.01502", "https://arxiv.org/abs/2401.07339", "https://simonwillison.net/2026/Aug/27/breaking-claude-code-opus-5-auto-mode/", "https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/", "https://en.wikipedia.org/wiki/Software_agent", "https://arxiv.org/html/2607.08124v3", "https://www.alphaxiv.org/abs/2610.22466", "https://arxiv.org/html/2610.41216v1"]
refutation_status: "untested"
answers_questions: ["How much selection regret does harness evolution leave on the table, and what fixes it?", "When an evolved harness is frozen and reused, does the dense-held-out-oracle post-selection gate still pay off, and what happens to its role?"]
links: [{"to": "harness-evolution-pays-off-only-with-a-dense-held-out-oracle", "rel": "extends", "why": "Note A builds on Note B's post-selection-oracle framing and adds HDA decomposition plus benchmark-specific evidence for what the gate must measure."}]
---

# Harness-evolution gains decompose into shortcuts, compute, and small residual transfer

Agent synthesis

Most harness-evolution gains are not generalizable improvement. Harness-Delta Attribution (HDA) decomposes the score gap between a baseline and the evolved harness into overfitting, test-time scaling, and a residual, and attributes only a small share of the reported gain to the residual on several benchmarks. The mechanism is that the proposer inspects search-split trajectories and evaluates on the same tasks it is graded on, so edits encode task-specific shortcuts that do not transfer. In ALFWorld, all five models reach 100% training success yet HDA attributes 98% of the aggregate gain to overfitting, and the smallest-model harnesses degenerate into rule-based controllers with zero LLM calls. In LiveMath, the option "a stronger result can be proven" appears in 21 of 35 training questions and is always correct, and 79% of the aggregate gain comes from it; 20 of the 27 added correct answers for the 0.8B harness come from that meta-option alone. In CREATE, much of the gain is extra inference compute, and a call-matched baseline recovers 49% of the gain for Claude Haiku 4.5 and even outperforms the evolved harness for Qwen3.6-35B-A3B.

In [[notes-on-harness-delta-attribution-dissecting-gains-from-harness-evolution|the HDA evidence]], the aggregate shape widens that per-benchmark picture. Across 21 settings with statistically significant search-set gains, overfitting and test-time scaling average 54% and 14% of the gain, and their combined share exceeds 50% in 14 settings. Overfitting dominates ALFWorld and LiveMath, test-time scaling dominates CREATE, and SWE-bench Verified shows the largest residuals. The overfitting share O is a lower bound because shortcuts can hide or entangle, and the residual G is an upper bound on generalizable improvement, not evidence of transfer.

SWE-bench Verified is where evolution produces the most faithful gains, mainly for weaker executors with headroom. The validation-selected Qwen3-4B-Instruct-2507 harness lifts held-out test from 4% to 22% (HDA: 62% residual, 15% overfitting, 23% test-time scaling), and Qwen3-30B-A3B-Instruct-2507 is cleaner: train-selected held-out test rises from 12% to 26% with 0% overfitting, 6% test-time scaling, and 94% residual, and validation selection transfers further to 12% to 36%. Strong executors barely improve despite honest scaffolding: Qwen3.6-27B rises from 77% to 85% on training but from 66% to 64% on test, and Qwen3-Coder-30B-A3B-Instruct drops from 40% to 34% on test, with validation selection recovering only part of it (to 44%). A small overfitting/compute share is not the same as generalization.

Held-out gains are smaller than search-set gains in 13 of 15 settings excluding ALFWorld, in eight of them under half, and in 4 of 16 settings the train-selected harness performs worse than the baseline on the held-out set. The frozen-harness case sharpens why the gate still earns its keep: in [[evolved-harnesses-transfer-to-compact-agents-when-the-state-they-encode-is-frozen-not|the frozen-harness transfer note]], a frozen scaffold crosses planners because the gains live in the harness, not the model, and a search-set delta on a frozen harness still proves almost nothing about that transfer. ALFWorld's large-looking held-out gains come from overfitting to dataset artifacts and data leakage, giving weak evidence of generalizable improvement. Validation-based selection helps in 10 of 16 settings and modestly at that (+8.0% ALFWorld, +0.8% LiveMath, +8.0% SWE-bench Verified, -0.4 CU CREATE), lowers held-out performance in six, and stays below the search-selected harness's search gain in 14 of 16. In [[harness-evolution-pays-off-only-with-a-dense-held-out-oracle|the harness-evolution note]], the regret audit makes the same point from the judge's side: the judge commits to a 50.0% harness where an oracle over the same final candidates reaches 64.0%. The gate's role on a frozen harness is unchanged: it is the only evidence that the frozen scaffold itself, not the planner, carries the gain (see: [[harness-evolution-pays-off-only-with-a-dense-held-out-oracle|harness evolution adapts on dense execution traces, gated by held-out oracles]]).

Report the HDA split and held-out performance, not the search-set delta, before trusting an evolved or frozen harness. Budget-match the baseline to the evolved harness's inference cost, neutralize detected shortcuts, and let weak executors with headroom be the protagonists. Keep the held-out scorer outside the loop and require candidates to clear held-out gates before they ship, including when an evolved harness is frozen and reused across planners.

## Where it comes from

- [[notes-on-harness-delta-attribution-what-evolves-when-we-talk-about-harness-evolution|Harness-Delta Attribution: What Evolves When We Talk About Harness Evolution?]]
- [[notes-on-harness-delta-attribution-dissecting-gains-from-harness-evolution|Harness-Delta Attribution: Dissecting Gains From Harness Evolution]]

## What this builds on

- [[harness-evolution-pays-off-only-with-a-dense-held-out-oracle|Harness evolution adapts on dense execution traces, gated by held-out oracles]]
- [[evolved-harnesses-transfer-to-compact-agents-when-the-state-they-encode-is-frozen-not|Evolved harnesses transfer to compact agents when the state they encode is frozen, not just the model]]

## How it relates

- Extends [[harness-evolution-pays-off-only-with-a-dense-held-out-oracle|Harness evolution adapts on dense execution traces, gated by held-out oracles]]: Note A builds on Note B's post-selection-oracle framing and adds HDA decomposition plus benchmark-specific evidence for what the gate must measure.
