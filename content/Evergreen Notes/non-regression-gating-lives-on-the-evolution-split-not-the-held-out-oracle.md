---
type: "evergreen"
title: "Non-regression gating lives on the evolution split, not the held-out oracle"
created_at: "2026-12-03T15:02:48Z"
updated_at: "2026-12-03T15:02:48Z"
inputs: ["notes-on-one-recipe-many-harnesses-what-self-evolution-encodes-across-languages-and-models", "regret-guided-gating-turns-harness-selection-into-a-non-regression-decision"]
provenance_urls: ["https://arxiv.org/html/2608.10178", "https://arxiv.org/html/2611.23476v1", "https://arxiv.org/html/2607.12227v4", "https://lilianweng.github.io/posts/2026-07-04-harness/", "https://addyo.substack.com/p/agentic-verification", "https://hamel.dev/blog/posts/evals/", "https://eugeneyan.com/writing/cybersecurity-evals", "https://eugeneyan.com/writing/public-evals", "https://arxiv.org/abs/2407.01502", "https://arxiv.org/abs/2401.07339", "https://simonwillison.net/2026/Aug/27/breaking-claude-code-opus-5-auto-mode/", "https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/", "https://en.wikipedia.org/wiki/Software_agent", "https://arxiv.org/html/2607.08124v3"]
refutation_status: "untested"
answers_questions: ["Can the non-regression gate in harness evolution work when the held-out oracle is expensive or unavailable, and what substitutes for it?"]
links: [{"to": "regret-guided-gating-turns-harness-selection-into-a-non-regression-decision", "rel": "extends", "why": "A builds on B by adding the evolution-split checkpoint contract and demoting the held-out oracle to a final audit."}]
created: "2026-12-03T15:02:48Z"
date: "2026-12-03"
---
Agent synthesis

Non-regression gating lives on the evolution split, not the held-out oracle. The new source holds a harness recipe fixed across eight languages and three models and records every edit as a falsifiable contract, scored checkpoint-level on a 20-instance evolution split. An edit survives only if it clears a 0.12 tolerance band, the loop reverts to the incumbent after two non-improving rounds or a 0.25 catastrophic drop, and the shipped harness is the best-scoring checkpoint floored at the seed, so held-out gain is lower-bounded by zero by construction. The held-out split, evaluated once at the end on the promoted checkpoint, never proposes, scores, or selects an edit.

This is the mechanism behind the sampled regret-guided gating note, which decomposes tasks into an atomic checklist and ranks criteria by paired directional regret under a non-regression gate (see: regret-guided gating turns harness selection into a non-regression decision). According to the new source, when the held-out oracle is expensive or unavailable, the substitution is a checkpoint-level contract on the evolution split that does the gate's real work, and the oracle is demoted to a one-shot final audit. The flip side is the paper's own structure. Gains compensate recoverable execution defects, so two null regions, Python under every model and GPT-5-mini in every language, show gain near zero where defect mass is already low. And the portable core is only part of the artifact: transplants help in 18 of 20 ordered pairs but fall short in 14 of 20, and distillation recovers only 48-68% of native gains on Java, C++, and TypeScript.

The synthesis neither input states alone is that the non-regression gate is a compensation-layer regulator, not a fidelity judge. It holds the harness inside a trust region on the training split while the oracle audits the loop's total. The two nulls are exactly the cases where the gate cannot install anything: a Python harness already follows the detected disciplines at 5.6% detector-covered defect rate, and a GPT-5-mini harness ships no test-file rule at all. A tight gate with a low tolerance band answers the real question, whether the loop beats the seed, and leaves the held-out number as the audit of that verdict.

Build the selector on the evolution split and treat the held-out oracle as the final check, not the gating signal.

## Where it comes from

- [[notes-on-one-recipe-many-harnesses-what-self-evolution-encodes-across-languages-and-models|One Recipe, Many Harnesses: What Self-Evolution Encodes Across Languages and Models]]

## What this builds on

- [[regret-guided-gating-turns-harness-selection-into-a-non-regression-decision|Regret-guided gating turns harness selection into a non-regression decision]]

## How it relates

- Extends [[regret-guided-gating-turns-harness-selection-into-a-non-regression-decision|Regret-guided gating turns harness selection into a non-regression decision]]: A builds on B by adding the evolution-split checkpoint contract and demoting the held-out oracle to a final audit.

## Entities mentioned

- [[Entities/Concept/compensation-layer-regulator|compensation-layer regulator]] (Concept)
- [[Entities/Concept/evolution-split|evolution split]] (Concept)
- [[Entities/Concept/falsifiable-contract|falsifiable contract]] (Concept)
- [[Entities/Concept/fidelity-judge|fidelity judge]] (Concept)
- [[Entities/Concept/held-out-oracle|held-out oracle]] (Concept)
- [[Entities/Concept/non-regression-gate|non-regression gate]] (Concept)
- [[Entities/Concept/non-regression-gating|non-regression gating]] (Concept)
- [[Entities/Method/distillation|distillation]] (Method)
- [[Entities/Method/regret-guided-gating|regret-guided gating]] (Method)
- [[Entities/Method/transplants|transplants]] (Method)
- [[Entities/Tool/gpt-5-mini|GPT-5-mini]] (Tool)
- [[Entities/Metric/tolerance-band|tolerance band]] (Metric)
