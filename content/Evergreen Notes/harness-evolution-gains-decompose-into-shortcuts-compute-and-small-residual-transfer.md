---
type: "evergreen"
title: "Harness-evolution gains decompose into shortcuts, compute, and small residual transfer"
created_at: "2026-12-04T07:02:57Z"
updated_at: "2026-12-04T07:02:57Z"
inputs: ["notes-on-harness-delta-attribution-what-evolves-when-we-talk-about-harness-evolution", "harness-evolution-pays-off-only-with-a-dense-held-out-oracle"]
provenance_urls: ["https://wenwen-d.github.io/blog/harness-delta-attribution/", "https://arxiv.org/html/2607.12227v4", "https://lilianweng.github.io/posts/2026-07-04-harness/", "https://addyo.substack.com/p/agentic-verification", "https://hamel.dev/blog/posts/evals/", "https://eugeneyan.com/writing/cybersecurity-evals", "https://eugeneyan.com/writing/public-evals", "https://arxiv.org/abs/2407.01502", "https://arxiv.org/abs/2401.07339", "https://simonwillison.net/2026/Aug/27/breaking-claude-code-opus-5-auto-mode/", "https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/", "https://en.wikipedia.org/wiki/Software_agent", "https://arxiv.org/html/2607.08124v3"]
refutation_status: "untested"
answers_questions: ["How much selection regret does harness evolution leave on the table, and what fixes it?"]
links: [{"to": "harness-evolution-pays-off-only-with-a-dense-held-out-oracle", "rel": "extends", "why": "Note A builds on Note B's post-selection-oracle framing and adds HDA decomposition plus benchmark-specific evidence for what the gate must measure."}]
created: "2026-12-04T07:02:57Z"
date: "2026-12-04"
---
Agent synthesis

Most harness-evolution gains are not generalizable improvement. Harness-Delta Attribution (HDA) decomposes the score gap between a baseline and the evolved harness into overfitting, test-time scaling, and a residual, and attributes only a small share of the reported gain to the residual on several benchmarks. The mechanism is that the proposer inspects search-split trajectories and evaluates on the same tasks it is graded on, so edits encode task-specific shortcuts that do not transfer. In ALFWorld, all five models reach 100% training success yet HDA attributes 98% of the aggregate gain to overfitting, and the smallest-model harnesses degenerate into rule-based controllers with zero LLM calls. In LiveMath, the option "a stronger result can be proven" appears in 21 of 35 training questions and is always correct, and 79% of the aggregate gain comes from it; 20 of the 27 added correct answers for the 0.8B harness come from that meta-option alone. In CREATE, much of the gain is extra inference compute, and a call-matched baseline recovers 49% of the gain for Claude Haiku 4.5 and even outperforms the evolved harness for Qwen3.6-35B-A3B.

SWE-bench Verified is where evolution produces the most faithful gains, mainly for weaker executors with headroom. The validation-selected Qwen3-4B-Instruct-2507 harness lifts held-out test from 4% to 22% (HDA: 62% residual, 15% overfitting, 23% test-time scaling), and Qwen3-30B-A3B-Instruct-2507 is cleaner: train-selected held-out test rises from 12% to 26% with 0% overfitting, 6% test-time scaling, and 94% residual, and validation selection transfers further to 12% to 36%. Strong executors barely improve despite honest scaffolding: Qwen3.6-27B rises from 77% to 85% on training but from 66% to 64% on test, and Qwen3-Coder-30B-A3B-Instruct drops from 40% to 34% on test, with validation selection recovering only part of it (to 44%). A small overfitting/compute share is not the same as generalization.

The held-out oracle argued for in the harness-evolution note does the post-selection gate, and HDA says exactly what the gate must measure. Search-set gains are not trustworthy evidence: in 4 of 16 settings the train-selected harness performs worse than the baseline on the held-out set, and ALFWorld's large-looking held-out gains come from overfitting to dataset artifacts and data leakage, giving weak evidence of generalizable improvement. Validation-based selection reduces overfitting modestly (+8.0% ALFWorld, +0.8% LiveMath, +8.0% SWE-bench Verified, -0.4 CU CREATE) but leaves gains still 5.9%, 11.7%, 9.3%, and 9.3 CU below the training gains. The sampled note's regret audit makes the same point from a different angle: the judge commits to a 50.0% harness where an oracle over the same final candidates reaches 64.0%. Harness evolution pays off only where trace evidence forces real selection improvements, not where the proposer can distill its own knowledge of well-known benchmarks (see: harness evolution adapts on dense execution traces, gated by held-out oracles).

Report the HDA split and held-out performance, not the search-set delta, before trusting an evolved harness. Budget-match the baseline to the evolved harness's inference cost, neutralize detected shortcuts, and let weak executors with headroom be the protagonists. Keep the held-out scorer outside the loop and require candidates to clear held-out gates before they ship.

## Where it comes from

- [[notes-on-harness-delta-attribution-what-evolves-when-we-talk-about-harness-evolution|Harness-Delta Attribution: What Evolves When We Talk About Harness Evolution?]]

## What this builds on

- [[harness-evolution-pays-off-only-with-a-dense-held-out-oracle|Harness evolution adapts on dense execution traces, gated by held-out oracles]]

## How it relates

- Extends [[harness-evolution-pays-off-only-with-a-dense-held-out-oracle|Harness evolution adapts on dense execution traces, gated by held-out oracles]]: Note A builds on Note B's post-selection-oracle framing and adds HDA decomposition plus benchmark-specific evidence for what the gate must measure.

## Entities mentioned

- [[Entities/Concept/overfitting|overfitting]] (Concept)
- [[Entities/Concept/residual|residual]] (Concept)
- [[Entities/Concept/test-time-scaling|test-time scaling]] (Concept)
- [[Entities/Method/hda|HDA]] (Method)
- [[Entities/Tool/claude-haiku-4.5|Claude Haiku 4.5]] (Tool)
- [[Entities/Tool/qwen3-30b-a3b-instruct-2507|Qwen3-30B-A3B-Instruct-2507]] (Tool)
- [[Entities/Tool/qwen3-4b-instruct-2507|Qwen3-4B-Instruct-2507]] (Tool)
- [[Entities/Tool/qwen3.6-35b-a3b|Qwen3.6-35B-A3B]] (Tool)
- [[Entities/Dataset/alfworld|ALFWorld]] (Dataset)
- [[Entities/Dataset/create|CREATE]] (Dataset)
- [[Entities/Dataset/livemath|LiveMath]] (Dataset)
- [[Entities/Dataset/swe-bench-verified|SWE-Bench Verified]] (Dataset)
