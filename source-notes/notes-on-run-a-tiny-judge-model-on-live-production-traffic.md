---
type: "source-note"
title: "Notes on: Run a tiny judge model on live production traffic"
raw: "run-a-tiny-judge-model-on-live-production-traffic"
url: "https://mindpattern.ai/s/2026-07-02-run-a-tiny-fine-tuned-judge-on-live-production-traffic"
created_at: "2026-12-22T04:03:38Z"
updated_at: "2026-12-22T04:03:38Z"
---

# Notes on: Run a tiny judge model on live production traffic

- Source: [[run-a-tiny-judge-model-on-live-production-traffic]]
- Link: <https://mindpattern.ai/s/2026-07-02-run-a-tiny-fine-tuned-judge-on-live-production-traffic>

## What it says

A guide to running a tiny fine-tuned judge model on live production traffic instead of waiting for weekly offline review. Galileo's Luna model runs at roughly 440 million parameters, scores each response in milliseconds, and costs a fraction of what a frontier-model judge would. It wires into a random sample of live traffic so a regression that would otherwise wait for the next scheduled review gets flagged the moment it ships. The article's central point is that the hard part is not the fast model but the threshold behind it: set it too loose and drift slides through; too tight and every noisy edge case pages someone. A once-a-week eval misses what breaks on a Tuesday, and a cheap judge watching live traffic fixes that only for teams willing to tune the threshold. The story also notes pricing moves on a sibling Luna: GPT-5.6 Luna went to $0.20 input / $1.20 output per million tokens on July 30, an 80% cut, and undercuts Gemini 3.1 Flash-Lite ($0.25/$1.50) while sitting at one-fifth of Claude Haiku 4.5's $1 input.

## Claims drawn from this source

- **A tiny judge can score live production traffic instead of waiting for a weekly review.** Small fine-tuned models can judge live LLM output instead of waiting for a weekly offline review.
- **Galileo's Luna runs at roughly 440 million parameters.** Galileo's roughly 440-million-parameter Luna model scores production responses in milliseconds.
- **Luna scores in milliseconds at a fraction of frontier-model judge cost.** Luna runs at roughly 440 million parameters, a fraction of a frontier model's size. It scores each response in milliseconds, at a fraction of what a frontier-model judge would cost.
- **Wiring the judge to a random sample of live traffic catches regressions the moment they ship.** Wire a model like Luna to a random sample of live traffic. A regression that would otherwise wait for the next scheduled review gets flagged the moment it ships.
- **The threshold behind the judge is the real work.** Set the bar too loose and drift slides through anyway. Set it too tight and every noisy edge case pages someone. The guide frames Luna as a monitor wired to random sampling.
- **A weekly eval misses what breaks on a Tuesday.** A once-a-week eval doesn't catch what breaks on a Tuesday. A cheap judge model watching live traffic fixes that, but only for teams willing to tune the threshold instead of trusting the default.
- **GPT-5.6 Luna dropped 80% on July 30.** GPT-5.6 Luna went to $0.20 input / $1.20 output per million tokens on July 30. That's an 80% cut.
- **GPT-5.6 Luna undercuts Gemini 3.1 Flash-Lite and sits at one-fifth of Claude Haiku 4.5's input price.** Luna's input now undercuts Gemini 3.1 Flash-Lite ($0.25/$1.50) and sits at one-fifth of Claude Haiku 4.5's $1 input.
