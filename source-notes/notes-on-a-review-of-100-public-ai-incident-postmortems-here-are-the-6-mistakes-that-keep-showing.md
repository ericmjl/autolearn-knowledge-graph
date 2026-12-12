---
type: "source-note"
title: "Notes on: A Review of 100 Public AI Incident Postmortems. Here Are the 6 Mistakes That Keep Showing Up."
raw: "a-review-of-100-public-ai-incident-postmortems-here-are-the-6-mistakes-that-keep-showing"
url: "https://dev.to/gabrielanhaia/a-review-of-100-public-ai-incident-postmortems-here-are-the-6-mistakes-that-keep-showing-up-16b0"
created_at: "2026-12-12T22:04:27Z"
updated_at: "2026-12-12T22:04:27Z"
---

# Notes on: A Review of 100 Public AI Incident Postmortems. Here Are the 6 Mistakes That Keep Showing Up.

- Source: [[a-review-of-100-public-ai-incident-postmortems-here-are-the-6-mistakes-that-keep-showing]]
- Link: <https://dev.to/gabrielanhaia/a-review-of-100-public-ai-incident-postmortems-here-are-the-6-mistakes-that-keep-showing-up-16b0>

## What it says

The post reviews six patterns that recur across public AI incident postmortems, with one instrument per mistake. The instrument that answers how often an LLM judge goes stale is meta-evaluation of the judge: a held-out set of 200 human-labeled examples per rubric, re-run every week, with a judge under 0.7 Cohen's kappa treated as broken and its dashboard treated as lying. The review adds three specific bias results from the judge literature, recurring postmortem shapes, and a detection principle: read the payload, not the envelope.

## Claims drawn from this source

- **Meta-evaluation held-out set: 200 human labels per rubric, weekly.** A meta-evaluation held-out set of two hundred human-labeled examples per rubric, run weekly against the judge and compared to the human labels, is the instrument the review names for catching an uncalibrated judge.
- **Below 0.7 Cohen's kappa means the dashboard is lying.** The review sets the threshold: if agreement with human labels is under 0.7 Cohen's kappa, the judge is broken and the dashboard that depends on it is lying.
- **Same model family for judge and generator inflates preference scores.** Shi et al. (arXiv:2406.07791) on position bias, Justice or Prejudice (arXiv:2410.02736) on verbosity bias, and Self-Preference Bias in LLM-as-a-Judge (arXiv:2410.21819) document a two- to four-point lift on paired preference scores when the judge and the generator share a model family - enough to silently flip an A/B test from inconclusive to ship.
- **Judges should rotate quarterly and come from a different provider family.** The review prescribes a different provider family for the judge than for the generator, quarterly judge rotation, randomizing order on pairwise comparisons, and throwing out verdicts that flip with position.
- **The composite judge incident shape.** A team runs an online judge for weeks, the dashboard reads 94%, a user files a ticket on an answer the judge scored 0.92, and the judge was the same model family as the system under test - it had learned to rate its own voice high.
- **Meta-evaluation reads the judge against human ground truth.** The instruments that catch these incidents have one thing in common: they read the payload, not the envelope - online judges read the response body, character-distribution alarms read the tokens, and meta-evaluation reads the judge against a human ground truth.
- **Offline evals cannot see day-one rollout regressions.** Offline evals run on a frozen, curated dataset while real users send edge cases, adversarial prompts, and emotional context; in the failure the author cites, the GPT-4o update became noticeably more sycophantic on April 25-28, 2025, offline evals passed, and the rollback took four days.
