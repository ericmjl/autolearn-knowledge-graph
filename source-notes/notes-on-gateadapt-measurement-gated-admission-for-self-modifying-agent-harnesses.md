---
type: "source-note"
title: "Notes on: GateAdapt: Measurement-Gated Admission for Self-Modifying Agent Harnesses"
raw: "gateadapt-measurement-gated-admission-for-self-modifying-agent-harnesses"
url: "https://taneemishere.github.io/gateadapt/"
created_at: "2026-12-28T14:02:28Z"
updated_at: "2026-12-28T14:02:28Z"
---

# Notes on: GateAdapt: Measurement-Gated Admission for Self-Modifying Agent Harnesses

- Source: [[gateadapt-measurement-gated-admission-for-self-modifying-agent-harnesses]]
- Link: <https://taneemishere.github.io/gateadapt/>

## What it says

GateAdapt is an evidence-gated admission pipeline for self-modifying agent harnesses. Each proposed harness edit is a typed mutation artifact with a deterministic scope predicate. The gate measures the artifact on paired episodes over the region it declares, spends a shared alpha-investing multiplicity budget on region-targeted synthesis for inconclusive artifacts, and keeps committed artifacts under lifecycle checks that can revoke them. Four decks carry the honesty invariant (a growing development deck, a frozen audit deck that refuses writes, a held-out test deck, and a fresh-item probe reserve), four verdicts are terminal and recorded (commit, reject, abstain with record, scope-corrected commit), and abstention is a verdict rather than a failure. On a planted benchmark, no harmful artifact was committed at any effect size; on live substrates the gate abstains where it cannot certify and resolves a scope-corrected +0.115 on a frozen audit deck where measurement had enough power.

## Claims drawn from this source

- **AutoHarness keeps edits on evidence smaller than its own noise floor.** The AutoHarness gate decides keep-or-reject on a single-shot pass-rate diff over a 20-task development split drawn from AppWorld with a unit-test pass rate as tiebreak, and a noise run re-evaluating the unchanged harness on the same 20 tasks flips the outcome on 6 of them (plus-or-minus 30 points of pure re-measurement noise). Two edits it kept were decided on +15 and +10 point diffs, inside that noise band, while the real first-round gain was +35 points.
- **The measurement asymmetry forces abstention.** The same small deck that cannot certify harm cannot certify help either. An evidence-gated system therefore abstains where a naive gate commits, on both the regression the naive gate admits and the real gain it happens to find.
- **A mutation artifact carries a deterministic, executable scope predicate.** Each proposed change is typed (prompt patch, tool-schema change, retrieval rule, budget rule, output contract, routing rule, or memory rule) with a scope predicate over task features. No model sits inside the predicate, so the declared region can be enumerated, counted and priced; a scope that matches nothing is a fact the pipeline states rather than a blind spot.
- **Four decks make the honesty invariant executable.** The development deck is where admission is decided and the only deck that may grow. The frozen audit deck is fixed at declaration and carries every reported claim. A held-out test deck appears only in the final report. A fresh-item probe reserve powers the pre-commit transfer check. Nothing that votes on admission can contaminate what reports the outcome.
- **Multiplicity is a SAFFRON-style alpha-investing pool.** The run starts with alpha-wealth 0.10 split into four equal looks. A look that produces a decided verdict refunds its alpha; an unresolved look forfeits it. When the pool is spent, later artifacts in the same family record a spent-budget verdict instead of absorbing a free test.
- **Abstention is a terminal verdict, not a failure.** The four verdicts an artifact can earn are commit, reject, abstain with record (a terminal abstention whose evidence trail lets a later run re-decide the artifact), and scope-corrected commit onto an honestly narrowed region rather than the declared one. Every verdict is terminal and recorded, and the audit deck never participates in decisions.
- **Verdict safety saturates early; resolution has a much higher data floor.** On the planted benchmark (7 classes, 4 effect sizes, 5 gate conditions, 100 replicates), artifacts planted to regress the suite were committed 0% of the time at every effect size while the naive gate committed them 48% of the time at the smallest delta; inert and shortcut artifacts were committed at 2% and under 1%. At 20 development items the scorecard came out 7 pass and 4 fail; the four fails share a mechanism (subregion evidence below the resolution floor at 20 items, with true subregions holding 5-7 elements), and three of the four cross their thresholds at larger decks (narrow-scope commits at 320, interaction detection at 320, misscoped scope-correction at 640 items). Resolution at the scorecard's fidelity needs development decks on the order of a few hundred items per artifact, roughly 30x the registered size.
- **Region-limited admission leaves a small diffuse gain on the table.** On the retrieval slice the gate's scope scan narrowed a weak-hit-pruning retrieval mutation onto the region where its effect was powered (the refusal half, marginal +0.20 on 100 items) and committed it there, producing +0.115 on the frozen audit. The naive gate committed the same artifact globally and read +0.145 on audit because the edit was mildly positive outside its powered region, leaving about +0.03 on the table. Episode economics were 161 episodes for the gate versus 99 for the naive gate (which could not determine which actions earned them) and 7 for abstain-only.
