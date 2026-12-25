---
type: "evergreen"
title: "Self-evolution loops need a paired-evaluation gate, not the best score"
created_at: "2026-12-25T08:11:50Z"
updated_at: "2026-12-25T08:11:50Z"
inputs: ["notes-on-onus-guilty-until-proven-better-self-improving-tool-using-agents-without-verifiers", "non-regression-gating-lives-on-the-evolution-split-not-the-held-out-oracle"]
provenance_urls: ["https://arxiv.org/html/2612.21080", "https://arxiv.org/html/2608.10178", "https://arxiv.org/html/2611.23476v1", "https://arxiv.org/html/2607.12227v4", "https://lilianweng.github.io/posts/2026-07-04-harness/", "https://addyo.substack.com/p/agentic-verification", "https://hamel.dev/blog/posts/evals/", "https://eugeneyan.com/writing/cybersecurity-evals", "https://eugeneyan.com/writing/public-evals", "https://arxiv.org/abs/2407.01502", "https://arxiv.org/abs/2401.07339", "https://simonwillison.net/2026/Aug/27/breaking-claude-code-opus-5-auto-mode/", "https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/", "https://en.wikipedia.org/wiki/Software_agent", "https://arxiv.org/html/2607.08124v3"]
refutation_status: "untested"
answers_questions: ["How do self-evolution harness loops set their tolerance band and how large should the evolution split be to avoid overfitting the seed while still lower-bounding held-out gain?"]
---

# Self-evolution loops need a paired-evaluation gate, not the best score

Agent synthesis

A self-evolution loop keeps a package change only when a pre-registered paired evaluation shows a statistically supported gain, not when the candidate scores best. The jury proposes; measurement disposes.

In [[notes-on-onus-guilty-until-proven-better-self-improving-tool-using-agents-without-verifiers|the Onus source note]], a multi-vendor jury of three judges reads the agent's runs and proposes general changes from failures at least two judges agree on, paired with a test that fails without the change. A change stays only if the test flips fail-to-pass, CI stays green, and an offline paired evaluation shows the gain on the staged cases with a hierarchical-bootstrap interval above zero, a one-sided permutation test at p<0.025, and matched negative controls holding. Naive keep-the-best accepts pure noise in 30% of single-candidate comparisons and 58% for the best of eight, while the Onus rule accepts noise in 0.07% and 0.81%. An interval alone looks safer but buys little at small samples: 12% of split-half noise survives the interval alone, and the permutation test cuts that to 0.20%.

According to [[non-regression-gating-lives-on-the-evolution-split-not-the-held-out-oracle|the non-regression-gating evergreen]], a 0.12 tolerance band on a 20-instance evolution split holds the loop inside a trust region, while the held-out oracle audits the loop at the end. The numbers mark where that gate is thin. In 9 of 12 reported gains with raw data, the gain rests on fewer than six differing pairs, and an exact sign-flip test on fewer than six differing pairs cannot reach p<0.025 at any effect size. The pooled layout suite clears at +34 points (95% CI [+11,+63]), but with each change as the unit no suite proves out, since five changes cannot reach the threshold whatever the effect. An adapted RRSI noise-band rule accepts noise in 0.01% to 0.07% of best-of-k searches and retains 8 of 12 reported gains, yet it has no control check and is zero whenever every base repetition agrees, so its advantage over the paired-evaluation rule is a sample-size artifact, not a stronger guarantee. The synthesis is that the tolerance band is not the lever; the unit of evidence is the differing pair and the matched control. No prospective held-out set appears anywhere in the 126 paired evaluations, so the evolution split is a trust region, not proof of held-out gain.

Pin the cases, repetitions, controls and the primary score before the run; require at least six differing pairs on the staged cases before trusting a pooled gain; treat the held-out oracle as the final audit of a verdict, not the gating signal (see: [[non-regression-gating-lives-on-the-evolution-split-not-the-held-out-oracle|non-regression gating lives on the evolution split, not the held-out oracle]]).

## Where it comes from

- [[notes-on-onus-guilty-until-proven-better-self-improving-tool-using-agents-without-verifiers|Onus: Guilty Until Proven Better — Self-Improving Tool-Using Agents Without Verifiers]]

## What this builds on

- [[non-regression-gating-lives-on-the-evolution-split-not-the-held-out-oracle|Non-regression gating lives on the evolution split, not the held-out oracle]]
