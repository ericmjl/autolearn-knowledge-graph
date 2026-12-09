---
type: "source-note"
title: "Notes on: LLM Drift Detection: Build a Behavior Canary for Production AI - Pavel Duglas"
raw: "llm-drift-detection-build-a-behavior-canary-for-production-ai-pavel-duglas"
url: "https://pavelduglas.com/en/blog/llm-behavior-canary-drift-detection"
created_at: "2026-12-09T03:01:40Z"
updated_at: "2026-12-09T03:01:40Z"
---

# Notes on: LLM Drift Detection: Build a Behavior Canary for Production AI - Pavel Duglas

- Source: [[llm-drift-detection-build-a-behavior-canary-for-production-ai-pavel-duglas]]
- Link: <https://pavelduglas.com/en/blog/llm-behavior-canary-drift-detection>

## What it says

Pavel Duglas describes a behavior canary for production LLM systems: a small, fixed set of real production inputs scored by deterministic code checks and compared against a stored baseline, run on a schedule, to detect provider-side drift that a version bump hides. The checks are code-level (schema validity, field accuracy, refusal rate, output length, latency and cost, tool-call shape), compared to a baseline built from repeated runs, with thresholds set against movement rather than perfection. A passive half tracks live-traffic signals like parse-failure and retry rates to separate model drift from input-distribution change. When the canary fires, the playbook is: check own changes, check the returned model ID and fingerprint, read the failing outputs, pin or fall back, then fix forward and re-baseline deliberately.

## Claims drawn from this source

- **A canary is a fixed set of inputs run on a schedule, scored by deterministic checks, compared against a stored baseline.** The author defines the canary as a fixed set of inputs sent to the production model configuration on a schedule, scored by deterministic checks, compared against a stored baseline, with no LLM-as-judge in the critical path.
- **Canary sets should come from real production traffic, weighted 60% typical, 25% edge, 15% adversarial, and be 30 to 80 cases.** The author pulls 30 to 80 real inputs from production logs, anonymized, and picks them deliberately: 60% typical cases, 25% edge cases that previously broke something, 15% adversarial or ambiguous inputs. Fewer than 30 and noise dominates; more than 100 mostly adds cost.
- **Deterministic scoring should cover schema validity, field accuracy, refusal rate, output length, latency and cost, and tool-call shape.** Schema validity is the first metric to break and the most expensive to miss; a sudden 40% jump in output length is often the first visible sign of a checkpoint change; refusal rate on normal cases above zero is an alert.
- **Alert thresholds are set against a stored baseline distribution, not against perfection, with two-consecutive-run persistence required.** The author runs the canary 10 to 20 times over a couple of days to capture noise, then sets thresholds like schema validity dropping more than 2 points alerts immediately, field accuracy dropping more than 5 points across two consecutive runs alerts, and median output length moving more than 30% in either direction warns. Single-run dips are noise; two in a row is a pattern.
- **The canary should run against the exact production configuration and record the served model ID and fingerprint.** The same model string, temperature, system prompt layers, tools and SDK version as production; record the model identifier and fingerprint the API returns, not what you requested, because when drift shows up the first thing to know is whether the served model changed.
- **Passive live-traffic signals split the model from the inputs: canary green with doubled retry rate means input distribution changed; both moving together means model or config.** Track parse failure and retry rate per hour, share of items routed to human review, output length distribution on live calls, and downstream rejection rate; if the canary is green but live retry rate doubles, the model is probably fine and the input distribution changed.
- **When the canary fires, check own changes first, then the returned fingerprint, then read failing outputs, then pin or fall back, then fix forward and re-baseline.** Diff deploys, prompt layers, SDK versions and retrieval indexes since the last green run; in the author's experience this explains more than half of incidents. Keep at least one alternative model per critical task that passes the canary daily, so fallback is a prepared decision rather than an improvisation.
- **An LLM-as-judge stays out of the alerting path.** A judge model can drift too, and then the canary measures one moving target with another; deterministic checks catch most real regressions, and a judge can run as a secondary, informational metric with a pinned version.
