---
type: "source-note"
title: "Notes on: GitHub - hemanth1999k/mistrial: Is your LLM judge flaky? Re-run any evaluator across runs, judge models and rubric wordings, and get a reliability card."
raw: "github-hemanth1999k-mistrial-is-your-llm-judge-flaky-re-run-any-evaluator-across-runs"
url: "https://github.com/hemanth1999k/mistrial"
created_at: "2026-12-09T13:03:16Z"
updated_at: "2026-12-09T13:03:16Z"
---

# Notes on: GitHub - hemanth1999k/mistrial: Is your LLM judge flaky? Re-run any evaluator across runs, judge models and rubric wordings, and get a reliability card.

- Source: [[github-hemanth1999k-mistrial-is-your-llm-judge-flaky-re-run-any-evaluator-across-runs]]
- Link: <https://github.com/hemanth1999k/mistrial>

## What it says

Mistrial measures how flaky an LLM judge is by re-running the same evaluator across runs, judge models, and rubric wordings, and reports a reliability card: self-agreement, flipped cases, Cohen's kappa and Krippendorff's alpha between judges, accuracy against human labels, and the flakiest cases. On 32 tricky cases with five runs each, gpt-5.4-nano flipped 5/32 cases (92% self-agreement, 81% vs human labels, kappa 0.63), gpt-5.5 never flipped (91% vs human, kappa 0.81), and a 0.5 pass mark on gpt-5.4-mini tripped red 90% of the time when nothing changed. Synonym rubric rewordings moved 16% of nano's verdicts. The tool then ships the fixes: a stabilized judge (majority vote, 92% to 99%), adaptive re-asking (same numbers with 177 fewer calls), a gate-risk probe, a migrate probe that translates pass marks across judge swaps, a sentinel that re-checks a frozen anchor set on a schedule, and a CI gate gated primarily on self-agreement.

## Claims drawn from this source

- **Judges are noisy raters: the same judge flips on the same cases with nothing changed.** On 32 tricky cases with five runs each, gpt-5.4-nano flipped on 5 cases (16%), gpt-5.4-mini on 4 (12%), gpt-5.5 on 0 (100% self-agreement). gpt-5.4-nano failed a hedge that named the right answer on the re-run and failed a case for being in miles when it had worked out km.
- **Raw percent agreement overstates judge reliability; kappa and alpha are the honest numbers.** Raw percent agreement overstates reliability by 30 to 40 points compared with chance-corrected Cohen's kappa across 21 judges (Reliability without Validity, 2026). Between gpt-5.4-nano and gpt-6.1-sol, kappa is only 0.60, while alpha across the three gpt-6 judges is 0.97.
- **A CI gate at a pass mark can go red on its own when the expected score sits in a narrow band.** Gate-risk re-samples the aggregate score 20,000 times from observed verdicts. At a 0.5 pass mark, gpt-5.4-mini lands in a 0.41 to 0.50 band and false-alarms 90% of the time, gpt-5.4-nano 100%, gpt-5.5 0%.
- **Rubric wording moves judge verdicts, and stronger judges do not escape it.** Rewording the rubric (same meaning, different words) changed 16% of gpt-5.4-nano's verdicts; gpt-5.5 moved none. Hard cases at 1-3% flipped in the 64-case precision-vs-reasonableness set: gpt-6-luna F, T, F, T, F on the H2O case; gpt-6.1-sol failed Avogadro's number 4 of 5 runs for missing 'per mole'.
- **A judge migration is a measured mapping, not a judge swap.** Running both judges on the same cases, the migrate probe reports the shift in aggregate score (+0.12), translates the pass mark so the pass rate is preserved (0.5 becomes about 0.62), and lists the cases that change verdict. The translated mark keeps the pass rate; it does not make the judges agree, so the changed cases must be read.
- **Drift detection needs a frozen anchor set that never changes.** A small labeled anchor set is frozen once; re-judging on a schedule and comparing gives exit 0 STABLE, exit 2 JUDGE_DRIFT (more than max-changed anchor verdicts changed, or kappa vs human fell by more than max-kappa-drop), exit 3 if the anchors changed. Any movement is the judge, which is how a vendor's quiet model update is caught before it blocks a release.
- **Majority-vote stabilization is the measured fix, and adaptive re-asking gets the same numbers cheaper.** gpt-5.4-nano wrapped in a 5-vote majority goes from 92% to 99% self-agreement. Adaptive re-asking gives every case two runs, re-runs only the cases that disagreed, estimates self-agreement from pairs, and reaches the same numbers with 177 fewer calls than asking five times everywhere.
- **The CI gate is a self-agreement gate, and the judge itself is gated on honesty.** The recommended gate uses --min-self-agreement as the primary gate (it does not depend on run count); with --pass-mark it also reports gate risk before the gate fires. Known limits: a handful of cases is not evidence, and a judge can be perfectly consistent yet consistently wrong, so the card shows self-agreement and accuracy side by side.
