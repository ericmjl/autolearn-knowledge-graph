---
type: "evergreen"
title: "Frozen harness gains live in recurrent, verbalizable control failures"
created_at: "2026-12-17T15:12:17Z"
updated_at: "2026-12-17T15:12:17Z"
inputs: ["notes-on-where-does-harness-optimization-value-live-localized-gains-and-the-budget-splitting-trap", "frozen-task-specific-harnesses-evolve-within-the-backbone-s-competence-range"]
provenance_urls: ["https://arxiv.org/html/2609.02889", "https://arxiv.org/html/2608.08466", "https://arxiv.org/html/2607.12227v4", "https://lilianweng.github.io/posts/2026-07-04-harness/", "https://addyo.substack.com/p/agentic-verification", "https://hamel.dev/blog/posts/evals/", "https://eugeneyan.com/writing/cybersecurity-evals", "https://eugeneyan.com/writing/public-evals", "https://arxiv.org/abs/2407.01502", "https://arxiv.org/abs/2401.07339", "https://simonwillison.net/2026/Aug/27/breaking-claude-code-opus-5-auto-mode/", "https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/", "https://en.wikipedia.org/wiki/Software_agent", "https://arxiv.org/html/2607.08124v3", "https://arxiv.org/html/2610.41216v1"]
refutation_status: "untested"
answers_questions: ["What marks the boundary between the frozen harness's competence range and its failure, and does meta-evolution extend that boundary?"]
---

# Frozen harness gains live in recurrent, verbalizable control failures

Agent synthesis

Frozen harness evolution pays off exactly where the backbone's failures are recurrent and verbalizable as a control rule. On ALFWorld with a frozen 7B backbone, the whole gain of a structured four-slot harness decomposition comes from the reflection/control slot: leaving that slot in and evolving it alone lifts held-out success by +0.119 (p=0.0046, 22 vs 6 discordant tasks), while role, strategy and format are individually null. According to [[notes-on-where-does-harness-optimization-value-live-localized-gains-and-the-budget-splitting-trap|the HarnessEvo source]], the audited control text is a compact self-correction: skip a repeated action that returned nothing happens, open closed receptacles before taking, confirm the object is held before placing, and stop once the goal is satisfied.

The gain disappears the moment the budget gets split. The full structured method ties both baselines (0.657 held-out success vs 0.642 for stock and 0.642 for flat single-string evolution, McNemar p=0.617 and p=0.480), because the four-way split of the iso-budget of 64 rollouts leaves 16 per slot, at or below the optimizer's accept-and-rescore floor, so every slot freezes empty. The full-harness gain of +0.015 sits an order of magnitude below the sum of single-slot gains (+0.164): the budget-splitting trap. Concentrating the same budget on the control slot recovers it: 0.761 at half the split's budget (+0.119, p=0.0046) and 0.724 at the full budget (+0.082, borderline).

The boundary is task-contingency, not budget or backbone competence. On WebShop, a concentrated all-to-control run stayed null (0.535 vs 0.518 stock, p=0.36, ns): the dense attribute-match reward never shows a recurrent, verbalizable control failure, and the optimizer declined to fill the slot even with the full budget. Evolution pays within the backbone's competence range and stalls on Make (0.36) where multi-step crafting sits near the capability edge (see: [[frozen-task-specific-harnesses-evolve-within-the-backbone-s-competence-range|frozen harness gains stop at the capability edge]]). The method stays single-pass: the optimizer is fixed and recursion is treated as orthogonal, so the boundary is not claimed to move under meta-evolution.

Run a cheap single-slot leave-one-in probe, concentrate the budget on the slot that pays off, and expect a genuine null where the failures are neither recurrent nor verbalizable.

## Where it comes from

- [[notes-on-where-does-harness-optimization-value-live-localized-gains-and-the-budget-splitting-trap|Where Does Harness-Optimization Value Live? Localized Gains and the Budget-Splitting Trap in Self-Evolving LLM Agents]]

## What this builds on

- [[frozen-task-specific-harnesses-evolve-within-the-backbone-s-competence-range|Frozen task-specific harnesses evolve within the backbone's competence range]]
