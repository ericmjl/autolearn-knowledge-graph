---
type: "source-note"
title: "Notes on: LLM Evaluation Architecture in 2026: The Three-Tier Stack That Scales"
raw: "llm-evaluation-architecture-in-2026-the-three-tier-stack-that-scales"
url: "https://futureagi.com/blog/llm-evaluation-architecture-2026/"
created_at: "2026-12-22T10:02:26Z"
updated_at: "2026-12-22T10:02:26Z"
---

# Notes on: LLM Evaluation Architecture in 2026: The Three-Tier Stack That Scales

- Source: [[llm-evaluation-architecture-in-2026-the-three-tier-stack-that-scales]]
- Link: <https://futureagi.com/blog/llm-evaluation-architecture-2026/>

## What it says

Future AGI's architecture write-up turns evaluation from a single tier into a five-tier stack: heuristics and schema validators on every span, small classifiers where a fixed label applies, distilled judges on a 5-20% sample plus 100% of upstream-flagged traces, frontier judges only for calibration runs, canary cohorts and audits, and a 200-500 hand-labeled gold-set refreshed quarterly to anchor the middle tier. Offline CI gates run the same stack against a versioned test set, while online drift detection watches rolling-mean rubric scores on production spans; a monthly judge recalibration loop (Cohen's kappa against human labels, recalibration below a threshold) and quarterly gold-set refresh keep the stack honest over time.

## Claims drawn from this source

- **Single-tier evaluation is unaffordable at production scale.** A hypothetical $0.005 per judge call across 30M spans gives $150K per month; single-tier evaluation either costs too much or leaves coverage gaps and must be layered.
- **Distilled judges are the workhorse tier.** Sample rate is 5-20% of production traffic plus 100% of traces flagged by upstream tiers (Tier 1 or Tier 2 failures, errors, top-1% cost or latency).
- **Tier 5 human gold-set anchors the judge.** 200-500 hand-labeled traces per workload, labeled by 2-3 humans against the rubric, with inter-annotator agreement (Cohen's kappa or Krippendorff's alpha) tracked.
- **Monthly judge calibration with kappa threshold.** Run the distilled judge over the gold-set, compute Cohen's kappa against human labels, and trigger recalibration if kappa drops below 0.6: inspect disagreement cases, tighten the rubric prompt, swap the judge model, or retrain a classifier with fresh labels.
- **Quarterly gold-set refresh against current distribution.** Pull 100-200 fresh production traces, label them, and replace the staler gold-set entries so the gold-set reflects the current workload distribution, not the launch distribution.
- **Two surfaces, same evaluator stack.** Offline CI gates run Tiers 1, 2, 3 against a versioned, hashed, dated test set of 500-1,500 prompts on every PR; online drift detection runs the same stack on a sample of production traces with rolling-mean per-rubric per-route watches.
- **Rolling-mean drift triggers.** Rolling-mean drops of 2-5% per rubric typically warrant investigation; 5%+ warrants a page.
- **Frontier judges are a sanity-check tier, not a production tier.** Frontier model judges run calibration runs, canary cohort scoring, and audit/incident response replay; they are 10-50x distilled cost and slow (1-2s per call).
