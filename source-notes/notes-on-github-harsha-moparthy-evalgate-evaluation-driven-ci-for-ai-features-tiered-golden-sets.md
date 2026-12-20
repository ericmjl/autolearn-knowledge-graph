---
type: "source-note"
title: "Notes on: GitHub - harsha-moparthy/evalgate: Evaluation-driven CI for AI features: tiered golden sets, paired bootstrap significance on per-item score deltas, validated judges, and a PASS/BLOCK/INCONCLUSIVE merge gate that escalates tiers only when it cannot decide. 300 real gemma4 responses, reproducible offline."
raw: "github-harsha-moparthy-evalgate-evaluation-driven-ci-for-ai-features-tiered-golden-sets"
url: "https://github.com/harsha-moparthy/evalgate"
created_at: "2026-12-20T01:02:55Z"
updated_at: "2026-12-20T01:02:55Z"
---

# Notes on: GitHub - harsha-moparthy/evalgate: Evaluation-driven CI for AI features: tiered golden sets, paired bootstrap significance on per-item score deltas, validated judges, and a PASS/BLOCK/INCONCLUSIVE merge gate that escalates tiers only when it cannot decide. 300 real gemma4 responses, reproducible offline.

- Source: [[github-harsha-moparthy-evalgate-evaluation-driven-ci-for-ai-features-tiered-golden-sets]]
- Link: <https://github.com/harsha-moparthy/evalgate>

## What it says

The evalgate README describes a merge gate for pull requests that touch prompts, models, or retrieval config. It uses tiered golden sets, paired bootstrap significance on per-item score deltas, and judges validated against programmatic truth, returning a three-way PASS, BLOCK, or INCONCLUSIVE verdict. INCONCLUSIVE is not indecision: it is the signal that escalates a PR from the cheap smoke tier to the expensive full tier, or asks a human. All numbers reproduce offline from committed artifacts, including the judge false-pass rate and the knife-edge case where a PR sits exactly on the pass margin.

## Claims drawn from this source

- **A release gate needs to compare paired arms, not average independent repeats.** Pairing baseline and candidate on identical cases cancels score variance dominated by case difficulty: in the limit where a candidate is uniformly 0.1 worse, the paired interval collapses onto the true effect and blocks, while the unpaired interval on the same numbers spans zero and passes. Treating repeats as independent observations triples the apparent sample size and shrinks every interval by roughly sqrt(3), so repeats must be averaged per case before pairing.
- **Scoring must be programmatic, and a format floor blocks contract breaks regardless of score.** Responses are scored programmatically (JSON validity, an enum-constrained schema, label correctness) so the primary signal never depends on a model's opinion. Weighted-score averaging lets prose-wrapped responses still score ~0.8; a format-floor check blocks a candidate whose JSON-valid rate drops below 90%, regardless of score.
- **The verdict rule is non-inferiority with an escalation path.** BLOCK when ci.high < -block_margin, PASS when ci.low > -pass_margin (non-inferiority), INCONCLUSIVE otherwise. Non-inferiority rather than strict superiority is load-bearing: a cosmetic PR's true delta is 0, and requiring ci.low > 0 would block every no-op change forever. INCONCLUSIVE triggers escalation from the cheap smoke tier to the expensive full tier, or a human decision.
- **Judges must be validated against programmatic truth, and the false-pass rate is the headline.** The judges are scored against programmatic truth over all 300 responses: an 80% agreement rate sounds respectable, but the same judge certifies 87% of the responses truth rejects. The false-pass rate is reported separately because that is the error that ships regressions.
- **A verdict sitting on the margin is honestly inconclusive, not smoothed over.** Verdict stability across 200 bootstrap seeds (n_resamples=10000): improved is reported as unstable rather than smoothed over, because its CI lower bound lands exactly on -0.02000, the pass margin. Only 3 of 20 cases moved, so the bootstrap distribution is lumpy and the bound sits atop the threshold; whether it reads greater than or equal flips on resample noise. No amount of resampling fixes a knife-edge.
- **Repeat averaging changes the verdict itself.** Dropping from 3 repeats to 1 flips no_rules to inconclusive on 42 of 200 draws (79% modal), even though the averaged verdict is a confident BLOCK. Averaging repeats before pairing is therefore not a detail but a gate-level decision.
- **Pairing wins in the small-golden-set regime, but unpaired can be narrower for large uniform effects.** On cosmetic and improved, the paired estimator reaches a verdict the unpaired one cannot: every per-case delta is exactly zero, so pairing yields a zero-width interval and a confident PASS, while the unpaired interval is 0.0700 wide and straddles the margin. On no_rules at 0.83x, the unpaired interval is narrower (the honest counter-example), but the verdict is the same (both BLOCK), and pairing's advantage is largest when shared case difficulty dominates, exactly the small-golden-set regime.
