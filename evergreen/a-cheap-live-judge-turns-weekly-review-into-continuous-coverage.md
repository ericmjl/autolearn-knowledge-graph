---
type: "evergreen"
title: "A cheap live judge turns weekly review into continuous coverage"
created_at: "2026-12-22T04:11:55Z"
updated_at: "2026-12-22T04:11:55Z"
inputs: ["notes-on-run-a-tiny-judge-model-on-live-production-traffic", "cohort-evals-flip-from-change-triggered-review-to-continuous-coverage"]
provenance_urls: ["https://mindpattern.ai/s/2026-07-02-run-a-tiny-fine-tuned-judge-on-live-production-traffic", "https://galileo.ai/blog/evaluating-ai-agentic-systems", "https://en.wikipedia.org/wiki/Test", "https://hamel.dev/blog/posts/evals/", "https://blog.anthropic.com/building-effective-agents"]
refutation_status: "untested"
answers_questions: ["What is the per-call scoring cost at which cohort evals become cheaper than gating significant changes, and which scorer classes reach it?"]
---

# A cheap live judge turns weekly review into continuous coverage

Agent synthesis

A cheap live judge turns weekly review into continuous coverage, because the per-call scoring cost collapses once a small fine-tuned model replaces the frontier judge. In [[notes-on-run-a-tiny-judge-model-on-live-production-traffic|the tiny-judge source]], Galileo's Luna, a roughly 440-million-parameter model, scores each response in milliseconds at a fraction of a frontier-model judge's cost. Wired to a random sample of live traffic, a regression that would otherwise wait for the next scheduled review gets flagged the moment it ships.

According to [[cohort-evals-flip-from-change-triggered-review-to-continuous-coverage|the cohort-evals note]], per-call scoring cost is the number that flips the cohort layer from gating significant changes to continuous coverage. The mechanism that makes the flip affordable comes from [[notes-on-run-a-tiny-judge-model-on-live-production-traffic|the tiny-judge source]]: milliseconds per response, a tuned threshold, and sampled traffic. Its second claim is that the threshold is the real work, not the model. Too loose and drift slides through; too tight and every noisy edge case pages someone. The cohort flip is therefore cheap to run and expensive to calibrate.

The pricing story sharpens the margin. In [[notes-on-run-a-tiny-judge-model-on-live-production-traffic|the same source]], GPT-5.6 Luna went to $0.20 input / $1.20 output per million tokens on July 30, an 80% cut, undercutting Gemini 3.1 Flash-Lite at $0.25/$1.50 and sitting at one-fifth of Claude Haiku 4.5's $1 input. The weekday-Tuesday failure that weekly evals miss is the gap this closes (see: [[cohort-evals-flip-from-change-triggered-review-to-continuous-coverage|continuous coverage replaces gating significant changes]]). Set the threshold to the miss rate the team can absorb, wire the judge to random traffic, and keep the weekly review as the calibration check rather than the detection layer.

## Where it comes from

- [[notes-on-run-a-tiny-judge-model-on-live-production-traffic|Run a tiny judge model on live production traffic]]

## What this builds on

- [[cohort-evals-flip-from-change-triggered-review-to-continuous-coverage|Cohort evals flip from change-triggered review to continuous coverage]]
