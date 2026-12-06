---
type: "evergreen"
title: "Frozen task-specific harnesses evolve within the backbone's competence range"
created_at: "2026-12-06T23:06:14Z"
updated_at: "2026-12-06T23:06:14Z"
inputs: ["notes-on-hierarchical-self-improvement-a-framework-for-task-specific-evolvable-agent-harnesses", "harness-evolution-pays-off-only-with-a-dense-held-out-oracle", "evolved-harnesses-transfer-to-compact-agents-when-the-state-they-encode-is-frozen-not"]
provenance_urls: ["https://arxiv.org/html/2608.08466", "https://arxiv.org/html/2607.12227v4", "https://lilianweng.github.io/posts/2026-07-04-harness/", "https://addyo.substack.com/p/agentic-verification", "https://hamel.dev/blog/posts/evals/", "https://eugeneyan.com/writing/cybersecurity-evals", "https://eugeneyan.com/writing/public-evals", "https://arxiv.org/abs/2407.01502", "https://arxiv.org/abs/2401.07339", "https://simonwillison.net/2026/Aug/27/breaking-claude-code-opus-5-auto-mode/", "https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/", "https://en.wikipedia.org/wiki/Software_agent", "https://arxiv.org/html/2607.08124v3", "https://arxiv.org/html/2610.41216v1"]
refutation_status: "untested"
answers_questions: ["Does explicit oracle-over-candidates comparison still pay off once the harness state is frozen and reused?"]
---

# Frozen task-specific harnesses evolve within the backbone's competence range

Agent synthesis

Harness evolution still pays off once the harness state is frozen and reused, but only inside the competence range of the frozen backbone. The task-specific harness is the asset that crosses iterations and agents; the two bounds (feedback fidelity and backbone capability) sit underneath it.

The mechanism is staged. Under [[notes-on-hierarchical-self-improvement-a-framework-for-task-specific-evolvable-agent-harnesses|the HSI source]], a single frozen model executes the task harness with reasoning disabled, then rewrites it through an evolver scoped by a frozen outer anchor, and finally lets a meta-evolver rewrite the evolver's strategy itself. Each candidate is ranked by a lower-confidence-bound reward, the task-injection interface stays fixed so versions are directly comparable and hot-swappable, and the terminal export is generalization-first: validation performance selects the deployed harness. That discipline produced +39.3 on BabyAI, +33.0 on Crafter, +25.0 on TextWorld, and +15.0 on MiniHack over the init harness, with meta-evolution adding further gains on every suite (BabyAI 81.3 vs 77.3 without it, Crafter 44.6 vs 36.4, TextWorld 65.0 vs 46.0, MiniHack 15.8 vs 5.8).

The held-out results show why the oracle still matters. In [[notes-on-hierarchical-self-improvement-a-framework-for-task-specific-evolvable-agent-harnesses|the HSI source]], each BabaIsAI sub-suite evolves an independent harness, and the evolved harness generalizes to unseen tasks: 0.98 on BreakStop and 1.00 on GoTo from a 20% unseen split, while Make stalls at 0.36. That mirrors [[harness-evolution-pays-off-only-with-a-dense-held-out-oracle|the dense-held-out-oracle evergreen]]: dense execution traces steer the adaptation loop, while the held-out oracle stays outside as the post-selection gate rather than the driver. [[evolved-harnesses-transfer-to-compact-agents-when-the-state-they-encode-is-frozen-not|The transfer note]] in [[evolved-harnesses-transfer-to-compact-agents-when-the-state-they-encode-is-frozen-not|the sampled transfer note]] crosses a different boundary, showing that the frozen harness state lets the same harness move into a compact student. The synthesis: the oracle over candidates still pays off once the harness state is frozen, but only within one task family and inside the backbone's competence range. The same mechanism fails on NLE, where the backbone produces near-zero reward, and it makes smaller, noisier gains on Make, where multi-step crafting sits near the capability edge.

Run evolution per task family rather than once per deployment, rank candidates with a confidence-bounded reward on execution evidence, select the export on validation performance, and expect transfer within the family, not across it. Freeze the state, keep the oracle outside the loop, and treat any gains beyond the backbone's competence range as out of reach.

## Where it comes from

- [[notes-on-hierarchical-self-improvement-a-framework-for-task-specific-evolvable-agent-harnesses|Hierarchical Self-Improvement: A Framework for Task-Specific Evolvable Agent Harnesses]]

## What this builds on

- [[harness-evolution-pays-off-only-with-a-dense-held-out-oracle|Harness evolution adapts on dense execution traces, gated by held-out oracles]]
- [[evolved-harnesses-transfer-to-compact-agents-when-the-state-they-encode-is-frozen-not|Evolved harnesses transfer to compact agents when the state they encode is frozen, not just the model]]
