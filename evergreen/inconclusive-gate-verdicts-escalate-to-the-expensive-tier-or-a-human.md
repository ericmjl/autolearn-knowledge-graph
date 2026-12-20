---
type: "evergreen"
title: "Inconclusive gate verdicts escalate to the expensive tier or a human"
created_at: "2026-12-20T01:10:53Z"
updated_at: "2026-12-20T01:10:53Z"
inputs: ["notes-on-github-harsha-moparthy-evalgate-evaluation-driven-ci-for-ai-features-tiered-golden-sets", "repeated-paired-trials-beat-single-run-release-gates"]
provenance_urls: ["https://github.com/harsha-moparthy/evalgate", "https://makeyouragent.ai/blog/stop-flaky-ai-agent-evals-release-gates", "https://www.endorlabs.com/learn/why-evals-are-the-missing-layer-in-integration-testing", "https://eugeneyan.com/writing/public-evals", "https://arxiv.org/abs/2407.01502", "https://arxiv.org/abs/2401.07339"]
refutation_status: "untested"
answers_questions: ["When a release-gate trial returns inconclusive, what should the operational policy be: block, re-run, or escalate to a human?"]
---

# Inconclusive gate verdicts escalate to the expensive tier or a human

Agent synthesis

An inconclusive verdict escalates the PR to a more expensive check or to a human; it never re-runs until green. In [[notes-on-github-harsha-moparthy-evalgate-evaluation-driven-ci-for-ai-features-tiered-golden-sets|the evalgate source]], INCONCLUSIVE is the trigger that takes a PR from the cheap smoke tier (8 cases, 24 generations) to the full tier (20 cases, 3 repeats per case), because smoke carries too little power to decide. A reduced-sampling verdict is not a verdict either: dropping from 3 repeats to 1 flips a 79%-modal inconclusive on 42 of 200 draws, even though the averaged verdict reads a confident BLOCK.

The mechanism behind the tiering is measurement. Pairing the baseline and candidate arms on identical cases cancels score variance dominated by case difficulty, so a candidate uniformly 0.1 worse collapses the paired interval onto the true effect while the unpaired interval spans zero and passes. A weighted aggregate lets a prose-wrapped response score ~0.8, so the source layers a format floor under the score interval: a candidate whose JSON-valid rate drops below 90% is blocked regardless of score. Judges get validated against programmatic truth over all 300 responses, and the number that decides trust is the false-pass rate, not agreement: an 80%-agreement judge certifies 87% of the responses the truth rejects.

The honest output is the knife-edge, not a thresholded verdict. Across 200 bootstrap seeds at 10,000 resamples, improved is reported as unstable rather than smoothed over: its CI lower bound lands exactly on -0.02000, the pass margin, and only 3 of 20 cases moved, so the bound sits atop the threshold and flips on resample noise. No amount of resampling fixes a boundary case. [[repeated-paired-trials-beat-single-run-release-gates|The paired-trials note]] already demands the same verdict discipline: a release gate returns pass, fail, or inconclusive with a tamper-evident receipt instead of smoothing an inconclusive result into a pass (see: [[repeated-paired-trials-beat-single-run-release-gates|paired trials beat single-run release gates]]).

Run the cheap proof first and escalate only what it cannot decide. Never re-run CI until green: an inconclusive verdict is the trigger to pay for more evidence, or to ask a human, not the license to retry.

## Where it comes from

- [[notes-on-github-harsha-moparthy-evalgate-evaluation-driven-ci-for-ai-features-tiered-golden-sets|GitHub - harsha-moparthy/evalgate: Evaluation-driven CI for AI features: tiered golden sets, paired bootstrap significance on per-item score deltas, validated judges, and a PASS/BLOCK/INCONCLUSIVE merge gate that escalates tiers only when it cannot decide. 300 real gemma4 responses, reproducible offline.]]

## What this builds on

- [[repeated-paired-trials-beat-single-run-release-gates|Repeated paired trials beat single-run release gates]]
