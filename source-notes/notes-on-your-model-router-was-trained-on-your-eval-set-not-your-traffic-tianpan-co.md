---
type: "source-note"
title: "Notes on: Your Model Router Was Trained on Your Eval Set, Not Your Traffic - TianPan.co"
raw: "your-model-router-was-trained-on-your-eval-set-not-your-traffic-tianpan-co"
url: "https://tianpan.co/blog/2026/04/27/model-router-eval-traffic-mismatch-open-loop"
created_at: "2026-12-21T02:03:15Z"
updated_at: "2026-12-21T02:03:15Z"
---

# Notes on: Your Model Router Was Trained on Your Eval Set, Not Your Traffic - TianPan.co

- Source: [[your-model-router-was-trained-on-your-eval-set-not-your-traffic-tianpan-co]]
- Link: <https://tianpan.co/blog/2026/04/27/model-router-eval-traffic-mismatch-open-loop>

## What it says

A team shipped a model router that scored 96% offline accuracy and cut average inference cost by 58%; three weeks in, support tickets clustered around enterprise admins running scripted bulk queries through their API, and the cheap path was sending those users garbage answers. Routing architecture is one of the most reliable cost levers in production LLM systems, with documented savings of 45-85% on standard benchmarks, but those savings assume a benchmark distribution while production traffic is a long tail of malformed inputs, multi-intent queries, off-distribution domains, and adversarial weirdness. Failures cluster hard in a small subset of users with unusual usage patterns, a specific feature surface, thin benchmark locale coverage, or a workflow stage with accumulated context, and they are invisible in aggregate dashboards because the affected segments are roughly 3% of traffic. The capture stops at a paywall marker after the section heading 'A Router Is a Control System, Not a Classifier', so the frameworks and decisions that follow are not captured.

## Claims drawn from this source

- **96% offline accuracy and 58% cost savings did not survive production.** A router scored 96% routing accuracy on an offline benchmark and cut average inference cost by 58%, but within three weeks support tickets clustered around a specific segment, and the cheap path was sending those users garbage answers.
- **Documented routing savings assume a benchmark distribution.** The cost levers document savings between 45% and 85% on standard benchmarks, but the savings number assumes a benchmark distribution and the gap between the two is where quality regressions live.
- **Routers are control systems, not classifiers.** The author frames routers as control systems rather than classifiers: train, validate, ship, monitor accuracy, with no feedback from what they control, and in control theory that is open-loop.
- **Benchmarks are clean; production is a long tail.** Benchmarks such as MT-Bench, MMLU, GSM8K or synthetic query sets are well-formed and single-intent; production carries malformed inputs, multi-intent queries, off-distribution domains, and adversarial weirdness.
- **Failures cluster in a roughly 3% long tail.** Errors cluster in power users, API customers, automation, specific feature surfaces, thin benchmark locales, and workflow stages with accumulated context, so aggregate p99 routing quality looks fine while the 3% segment gets silently cheap-handled queries.
- **Quality loss in the long tail can exceed savings on the hot path.** The author uses the frame that the quality loss in the long tail often exceeds the cost savings on the hot path when teams ask whether to ship a router.
