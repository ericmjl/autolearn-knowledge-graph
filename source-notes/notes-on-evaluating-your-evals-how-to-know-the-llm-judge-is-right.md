---
type: "source-note"
title: "Notes on: Evaluating your evals: how to know the LLM judge is right"
raw: "evaluating-your-evals-how-to-know-the-llm-judge-is-right"
url: "https://loopandretry.github.io/posts/evaluating-your-evals/"
created_at: "2026-12-18T09:03:19Z"
updated_at: "2026-12-18T09:03:19Z"
---

# Notes on: Evaluating your evals: how to know the LLM judge is right

- Source: [[evaluating-your-evals-how-to-know-the-llm-judge-is-right]]
- Link: <https://loopandretry.github.io/posts/evaluating-your-evals/>

## What it says

The article covers meta-evaluation: how to check an LLM-as-judge before shipping on its scores. It argues that an unvalidated judge is a measurement device never compared against a known standard, and that bias does not cancel the way noise does. The method is four steps: a small trusted gold set weighted toward hard cases, Cohen's kappa beside raw agreement to expose the class-prior inflation, direct bias probes (position flip rate, verbosity delta, self-preference gap), and cadence-based re-validation that alerts on kappa dropping rather than on agent-score moves.

## Claims drawn from this source

- **Small gold sets beat large ones.** An 80-case carefully-adjudicated gold set beats 800 hastily-labeled examples, with hard cases included on purpose: near-misses, fluent-but-wrong outputs, and adversarial shapes.
- **Raw agreement hides the real failure.** If 90% of outputs are pass, a judge that says pass to everything scores 90% agreement while useless; Cohen's kappa corrects for chance agreement, and raw agreement can hit 0.92 while kappa is 0.31.
- **Kappa thresholds separate barely-better-than-coin from usable from strong.** Below ~0.4 the judge is barely better than a coin weighted to the majority class; 0.6-0.8 is usable; above 0.8 is strong.
- **Bias probes catch tilt that kappa hides.** Position flip rate (grade (A,B) then (B,A)), verbosity delta (pad correct answers with filler), and self-preference gap (grade a cross-family batch) measure directional bias.
- **Kappa plus a bias tilt is still a bad judge.** A judge with kappa 0.7 and a 15% position-flip rate hands out fake wins once the agent learns to exploit ordering.
- **Judges drift, so re-validation runs on cadence.** Provider silent updates, rubric-prompt tweaks, and distribution shift as the agent improves all move the judge; re-run the gold set on every judge-prompt change and on a calendar cadence, alerting on kappa dropping rather than agent scores.
- **A score jump asks the wrong question first.** When agent eval scores jump, the first question is whether the judge changed, not whether the agent improved.
- **Target the gold set at 80-150 cases.** Build an 80-150 case human-labeled gold set weighted toward hard and adversarial cases; the labels must out-rank the judge.
