---
type: "evergreen"
title: "Public eval headlines hide reliability, grader noise, and single-shot limits"
created_at: "2026-11-21T05:03:04Z"
updated_at: "2026-11-21T05:03:04Z"
inputs: ["notes-on-how-public-evals-work-and-fail-and-what-should-change", "simple-benchmark-scores-overstate-real-world-agent-reliability"]
provenance_urls: ["https://eugeneyan.com/writing/public-evals", "https://arxiv.org/abs/2407.01502", "https://arxiv.org/abs/2401.07339"]
refutation_status: "untested"
links: [{"to": "simple-benchmark-scores-overstate-real-world-agent-reliability", "rel": "extends", "why": "Note A builds on Note B's narrow-benchmark/overfitting point and adds new failure modes: grader noise, average-pass-rate vs pass^k, single-shot mismatch, and cost."}]
created: "2026-11-21T05:03:04Z"
date: "2026-11-21"
---
Agent synthesis

Public eval headlines overstate what a leaderboard score means: average pass rate hides the difference between a model that solves a task every time and one that solves it one time in three, and grader failures cut both ways, failing the correct work and passing the wrong.

The teardown of twelve public evals shows the failure modes concretely. Eight of twelve benchmarks graded away correct work, 41 of 65 Terminal Bench 4.0 tasks scored on unstated requirements, 23 of 113 DeepSWE tasks marked correct solutions as failures, and more than 60% of Harvey LAB results that passed every criterion carried material hallucinations. The average-pass-rate lens hides all of this: two agents at 70% average can differ from always-70% to 17% pass^k over five trials, and AutomationBench records models declaring success on 72% to 91% of the failures analyzed. Dollar cost is equally deceptive: GPT-4o cost about a tenth of GPT-5 per task in GDPval, but once expert review and redo time were counted, it was slower than an expert working alone while GPT-5 was faster.

The existing note on simple benchmark scores already makes the adjacent point that narrow accuracy-focused holdouts let agents overfit and take shortcuts, and that realistic repo-level tasks degrade performance relative to simple settings. Together, the two show that a public score carries three distinct errors on top of ordinary benchmark weakness: a wrong aggregate (average pass rate instead of pass^k), a flawed grader (false negatives and false positives), and a mismatched task (single-shot instructions where real work involves drafts, review, and course-correction). The synthesis: a public eval score is a screen for shortlisting, not a verdict on capability (see: simple benchmark scores overstate real-world agent reliability).

Use public scores to narrow the models worth testing, then run the final check in your own harness, demanding pass^k alongside the average, and reading the error analysis before trusting any headline number.

## Where it comes from

- [[notes-on-how-public-evals-work-and-fail-and-what-should-change|How Public Evals Work and Fail, and What Should Change]]

## What this builds on

- [[simple-benchmark-scores-overstate-real-world-agent-reliability|Simple benchmark scores overstate real-world agent reliability]]

## How it relates

- Extends [[simple-benchmark-scores-overstate-real-world-agent-reliability|Simple benchmark scores overstate real-world agent reliability]]: Note A builds on Note B's narrow-benchmark/overfitting point and adds new failure modes: grader noise, average-pass-rate vs pass^k, single-shot mismatch, and cost.

## Referenced by

- Extended by [[a-public-headline-earns-trust-only-inside-your-own-gated-harness|A public headline earns trust only inside your own gated harness]]: A builds on B’s shortlist-not-verdict point by adding the internal gate machinery, grader design, error analysis, and operational metrics.
- Extended by [[audit-benchmark-instructions-and-graders-before-trusting-scores|Audit benchmark instructions and graders before trusting scores]]: A builds on B's warning about headline scores and grader noise by adding a concrete mechanical audit procedure and examples.
- Extended by [[cybersecurity-evals-reward-outcomes-over-methods-and-harness-structure|Cybersecurity evals reward outcomes over methods and harness structure]]: Note A builds on Note B’s general warning about public eval headlines and applies/hardens it to cybersecurity benchmarks.
- Extended by [[eval-graders-should-turn-scores-into-a-baseline-decision-not-a-headline|Eval graders should turn scores into a baseline decision, not a headline]]: Note A builds on Note B’s diagnosis by adding an operational grader-fix framework: repeat sampling, person-gated losses, stability gating, and missing results kept out of scoring.
- Extended by [[reliability-aware-evals-must-score-pass-k-and-end-state-outcomes|Reliability-aware evals must score pass^k and end-state outcomes]]: Note A builds on Note B’s critique of public headline scores by adding the pass^k mechanism and end-state scoring.

## Entities mentioned

- [[Entities/Concept/flawed-grader|flawed grader]] (Concept)
- [[Entities/Concept/public-eval-score|public eval score]] (Concept)
- [[Entities/Concept/single-shot-instructions|single-shot instructions]] (Concept)
- [[Entities/Tool/gpt-4o|GPT-4o]] (Tool)
- [[Entities/Tool/gpt-5|GPT-5]] (Tool)
- [[Entities/Dataset/automationbench|AutomationBench]] (Dataset)
- [[Entities/Dataset/deepswe|DeepSWE]] (Dataset)
- [[Entities/Dataset/gdpval|GDPval]] (Dataset)
- [[Entities/Dataset/harvey-lab|Harvey LAB]] (Dataset)
- [[Entities/Dataset/terminal-bench-4.0|Terminal Bench 4.0]] (Dataset)
- [[Entities/Metric/average-pass-rate|average pass rate]] (Metric)
- [[Entities/Metric/pass-k|pass@k]] (Metric)
