---
type: "evergreen"
title: "Evidence-gated admission abstains instead of committing on a noise-floor diff"
created_at: "2026-12-28T14:05:11Z"
updated_at: "2026-12-28T14:05:11Z"
inputs: ["notes-on-gateadapt-measurement-gated-admission-for-self-modifying-agent-harnesses", "fresh-state-bound-receipts-gate-release-not-green-tests"]
provenance_urls: ["https://taneemishere.github.io/gateadapt/", "https://arxiv.org/html/2607.14890v1", "https://makeyouragent.ai/blog/stop-flaky-ai-agent-evals-release-gates", "https://www.endorlabs.com/learn/why-evals-are-the-missing-layer-in-integration-testing", "https://eugeneyan.com/writing/public-evals", "https://arxiv.org/abs/2407.01502", "https://arxiv.org/abs/2401.07339"]
refutation_status: "untested"
answers_questions: ["How do you pair release receipts with paired-trial statistics, and what is the honest verdict logic when a trial is inconclusive?"]
---

# Evidence-gated admission abstains instead of committing on a noise-floor diff

Agent synthesis

A release gate that commits on a diff smaller than its own noise floor certifies noise, not progress. According to [[notes-on-gateadapt-measurement-gated-admission-for-self-modifying-agent-harnesses|the GateAdapt source]], the AutoHarness rule decides keep-or-reject on a single-shot pass-rate diff over a 20-task development split, and a noise run re-evaluating the unchanged harness on the same 20 tasks flips the outcome on 6 of them. Two edits it kept were decided on +15 and +10 point diffs, while the real first-round gain read +35. The gate cannot tell a real gain from a lucky diff, and the shipped history shows it did not.

The mechanism is a declared scope. Each proposed edit is a typed mutation artifact carrying a deterministic scope predicate, and the gate measures it on paired episodes over that region, not on a whole-suite diff. Uncertainty is priced with a SAFFRON-style alpha-investing pool: a look that earns a decided verdict refunds its alpha, an unresolved look forfeits it, and an empty pool records a spent-budget verdict instead of a free test. Four verdicts stay terminal: commit, reject, abstain with record, and scope-corrected commit onto an honestly narrowed region. Abstention is a verdict, not a failure. The same honesty invariant sits behind release receipts: fresh state-bound receipts make a release decision ride on evidence bound to the exact tracked tree [[fresh-state-bound-receipts-gate-release-not-green-tests|the fresh-state-bound-receipts note]], while the paired-trial gate decides whether the region was measured at all. The two halves are the same control problem seen from two sides.

The cost of honesty is real and disclosed. On the constructed benchmark, no harmful artifact was committed at any effect size, while the naive gate committed regressions 48% of the time at the smallest delta; resolution, not safety, has the burden: at 20 development items, the planted scorecard ran 7 pass and 4 fail, with the four fails sharing one mechanism, subregion evidence below the resolution floor. A deck of a few hundred items per artifact is needed to resolve, roughly 30x the registered size. On the retrieval slice, region-limited admission cost about +0.03 of diffuse gain the naive gate swept up globally. On the drift arm, the lifecycle re-audit revoked 54 to 99% of committed artifacts whose true effect inverted, retaining the stable portion, because a scope cannot declare the latent population shift and only re-measurement can see it.

Release on the receipt, not the badge, and let the gate abstain in writing whenever the substrate cannot power the declared region. Report a never-run trial as inconclusive instead of a pass, and re-decide abstained artifacts with more data when the budget allows.

## Where it comes from

- [[notes-on-gateadapt-measurement-gated-admission-for-self-modifying-agent-harnesses|GateAdapt: Measurement-Gated Admission for Self-Modifying Agent Harnesses]]

## What this builds on

- [[fresh-state-bound-receipts-gate-release-not-green-tests|Fresh state-bound receipts gate release, not green tests]]
