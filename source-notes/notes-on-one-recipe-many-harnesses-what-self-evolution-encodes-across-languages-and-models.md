---
type: "source-note"
title: "Notes on: One Recipe, Many Harnesses: What Self-Evolution Encodes Across Languages and Models"
raw: "one-recipe-many-harnesses-what-self-evolution-encodes-across-languages-and-models"
url: "https://arxiv.org/html/2608.10178"
created_at: "2026-12-03T15:01:55Z"
updated_at: "2026-12-03T15:01:55Z"
---

# Notes on: One Recipe, Many Harnesses: What Self-Evolution Encodes Across Languages and Models

- Source: [[one-recipe-many-harnesses-what-self-evolution-encodes-across-languages-and-models]]
- Link: <https://arxiv.org/html/2608.10178>

## What it says

The authors hold a harness self-evolution recipe fixed across eight programming languages and three base models, routing every edit through a typed failure signal and recording it as a falsifiable contract. They find the loop improves held-out solve rates over both a minimal seed and mini-SWE-agent in most cells, gains compensate recoverable execution defects, evolved harnesses share a discipline-level playbook but near-disjoint ecosystem machinery, and the portable core does not reach the native ceiling, leaving an ecosystem margin that demands native re-evolution on heavy ecosystems.

## Claims drawn from this source

- **Typed routing makes every evolved harness edit attributable.** TRIAGE routes failure signals through a fixed typed attribution schema (verifier interaction, verification, localization, incorrect repair, efficiency) and records each edit as a falsifiable contract with predicted fixes and regressions scored next round.
- **Self-evolving harnesses often beat both a minimal seed and mini-SWE-agent.** Across the 8x3 language-model grid, held-out solve rates improve over minimal seed H0 in most cells and the loop matches or exceeds mini-SWE-agent in 14 of 24 cells; two null regions, Python under every model and GPT-5-mini in every language, are explained by the defect-mass mechanism rather than left as exceptions.
- **Gains compensate recoverable execution defects, and which defect dominates is cell-specific.** Detected recoverable defects are test-file collisions (81%), build-breaking patches (7%), and submit-without-running-the-test; non-compiling changes account for 70% of C++ rollout defects but under 10% of Go's, so no single rule is the mechanism.
- **Evolved harnesses share an abstract playbook but instantiate it with near-disjoint ecosystems.** Cross-language Jaccard overlap is moderate at the concept level and near-none at the implementation level; 20-40% of each evolved harness is ecosystem-specific machinery, and the same quantity is measured once in text and once in held-out solve rate.
- **The portable core is real but incomplete.** Transplanting a natively evolved harness onto a foreign language helps in 18 of 20 ordered pairs but falls short in 14 of 20; distilling the shared core into a language-agnostic harness recovers only 48-68% of native gains on Java (0.68), C++ (0.65), and TypeScript (0.48), while generic targets like Go (1.08) and JavaScript (1.13) are indistinguishable from native.
- **The non-regression gate runs on the evolution split, never on the held-out set.** Edits are scored checkpoint-level on the 20-instance evolution split with a 0.12 tolerance band kept without counting against patience; the loop reverts to the incumbent only after 2 non-improving rounds or a 0.25 catastrophic drop, and the shipped harness is the best-scoring checkpoint floored at the seed, so held-out gain is lower-bounded by zero by construction.
- **The held-out split is never used to propose, score, or select an edit.** The disjoint held-out split (50 instances per language) is reserved for final evaluation on the promoted checkpoint and never proposes, scores, or selects an edit; combining this with checkpoint-level validation is what makes the held-out gain a post-hoc audit rather than the gating signal.
