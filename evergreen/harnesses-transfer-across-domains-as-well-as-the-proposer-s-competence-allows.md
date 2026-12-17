---
type: "evergreen"
title: "Harnesses transfer across domains as well as the proposer's competence allows"
created_at: "2026-12-17T18:14:37Z"
updated_at: "2026-12-17T18:14:37Z"
inputs: ["notes-on-multi-task-self-evolving-harnesses-with-the-agent-as-its-own-optimizer", "harness-evolution-makes-the-harness-itself-the-optimization-target", "frozen-task-specific-harnesses-evolve-within-the-backbone-s-competence-range"]
provenance_urls: ["https://www.alphaxiv.org/abs/2609.38372", "https://lilianweng.github.io/posts/2026-07-04-harness/", "https://addyo.substack.com/p/agentic-verification", "https://hamel.dev/blog/posts/evals/", "https://eugeneyan.com/writing/cybersecurity-evals", "https://eugeneyan.com/writing/public-evals", "https://arxiv.org/abs/2407.01502", "https://arxiv.org/abs/2401.07339", "https://simonwillison.net/2026/Aug/27/breaking-claude-code-opus-5-auto-mode/", "https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/", "https://en.wikipedia.org/wiki/Software_agent", "https://arxiv.org/html/2608.08466", "https://arxiv.org/html/2607.12227v4", "https://arxiv.org/html/2607.08124v3", "https://arxiv.org/html/2610.41216v1"]
refutation_status: "untested"
answers_questions: ["Can a frozen harness that transfers to SWE-bench-verified also transfer across benchmark tiers, and what breaks the transfer?"]
---

# Harnesses transfer across domains as well as the proposer's competence allows

Agent synthesis

A self-evolving harness carries its gains only as far as the proposer behind it is competent, and transfers across domains only along that same boundary. A strong proposer produces a harness that holds up on tasks it never saw; a weak proposer produces one that gains nothing and can regress below the seed.

The mechanism is self-reference. In [[notes-on-multi-task-self-evolving-harnesses-with-the-agent-as-its-own-optimizer|the new source]], the same frozen model acts as both solver and proposer: it solves tasks, then reads the complete run records and directly edits the harness that runs it. Each evolution batch draws tasks from five benchmarks across different domains, training and held-out tasks stay strictly separated, and five out-of-distribution benchmarks are evaluated that were never used in the first stage.

The outcome tracks proposer strength. Starting from a 49-line seed harness, harnesses evolved by GLM-5.3 and GPT-5.6 Sol gain about 5 points on in-distribution benchmarks and match Claude Code and Codex there, and the GPT-5.6 Sol harness matches Codex on the five out-of-distribution benchmarks. GLM-5.3-Flash gains less than 2 points, and the GPT-5.6 Luna harness scores below the seed. In the second stage, continued evolution on Claw-Eval further improves GPT-5.6 Sol and GLM-5.3-Flash on multimodal tasks.

The result joins what [[harness-evolution-makes-the-harness-itself-the-optimization-target|the harness-evolution evergreen]] and [[frozen-task-specific-harnesses-evolve-within-the-backbone-s-competence-range|the competence-range note]] already encode: the harness is the object being optimized, and the transfer boundary sits inside the proposer's competence range. In [[notes-on-multi-task-self-evolving-harnesses-with-the-agent-as-its-own-optimizer|the new source]], the strength boundary is made concrete: the same frozen model that is mediocre as a proposer leaves the harness with no headroom to transfer before any out-of-distribution evaluation starts (see: [[harness-evolution-makes-the-harness-itself-the-optimization-target|the harness, not the model, is the optimized object]]). Keep the proposer strong, keep the runs and the verifier outside the evolving loop, and select the deployed harness on out-of-distribution benchmarks.

## Where it comes from

- [[notes-on-multi-task-self-evolving-harnesses-with-the-agent-as-its-own-optimizer|Multi-Task Self-Evolving Harnesses with the Agent as Its Own Optimizer]]

## What this builds on

- [[harness-evolution-makes-the-harness-itself-the-optimization-target|Harness evolution makes the harness itself the optimization target]]
- [[frozen-task-specific-harnesses-evolve-within-the-backbone-s-competence-range|Frozen task-specific harnesses evolve within the backbone's competence range]]
