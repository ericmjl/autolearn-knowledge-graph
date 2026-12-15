---
type: "source-note"
title: "Notes on: The 80% Problem: Why Getting an LLM System to 'Works in Demo' Is 20% of the Work"
raw: "the-80-problem-why-getting-an-llm-system-to-works-in-demo-is-20-of-the-work"
url: "https://dev.to/techlogstack/the-80-problem-why-getting-an-llm-system-to-works-in-demo-is-20-of-the-work-3cni"
created_at: "2026-12-15T11:04:58Z"
updated_at: "2026-12-15T11:04:58Z"
---

# Notes on: The 80% Problem: Why Getting an LLM System to 'Works in Demo' Is 20% of the Work

- Source: [[the-80-problem-why-getting-an-llm-system-to-works-in-demo-is-20-of-the-work]]
- Link: <https://dev.to/techlogstack/the-80-problem-why-getting-an-llm-system-to-works-in-demo-is-20-of-the-work-3cni>

## What it says

An 80%-quality LLM system arrives in a few weeks; the final 15%, the gap between a demo and a product trustworthy with real customers, takes most of the total development time. Shopify's Flow agent and Sidekick teams lived this curve. Their fix was a production mirroring flywheel: calibrate an LLM judge against human labels, score production traffic at scale, route real traffic through current and candidate models, feed the failure cases back into training, and retrain weekly on H200 GPUs. Benchmarks pass early but reflect engineer-imagined distributions; production mirroring surfaces the long-tail merchant intent the benchmark never captured.

## Claims drawn from this source

- **0.02 → 0.61 Cohen's Kappa closes a near-random judge to near-human agreement.** Shopify's early Flow agent judge scored Kappa 0.02 against human evaluators, barely better than chance; iterative prompt and rubric improvement against disagreement patterns brought it to 0.61, close to the 0.69 human evaluator baseline and sufficient to drive reliable engineering decisions. The calibration target is Kappa ≥ 0.60.
- **Benchmarks are necessary but not sufficient.** The Flow agent passed a hand-crafted 300-example benchmark at high accuracy, but when deployed to production shadow traffic its performance on real merchant workflows diverged. The benchmark was engineer-crafted and implicitly sampled from the distribution engineers understood, missing the long tail of real merchant intent.
- **Production mirroring closes the benchmark-to-production gap.** Routing real traffic through both the current and candidate models generated the failures that benchmarks never captured. The gap from benchmark-ready to production-ready closed in two weeks, and the source calls two weeks of shadow traffic the standard cost of final validation.
- **Golden datasets anchor judge calibration and detect judge drift.** A judge trained on last month's quality standards may give wrong verdicts on today's outputs. Golden datasets, small carefully curated human-labelled examples representing ground truth, anchor judge calibration and detect drift over time; without one, there is no way to know when the quality measurement system itself has stopped working. ZenML's 1,200-deployment analysis found every successful production deployment maintains human-in-the-loop golden datasets for critical domains.
- **Weekly retraining keeps a model aligned with drifting production behavior.** Merchant behavior evolves, new workflow patterns emerge and new merchant categories join. Weekly retraining cycles on H200 GPUs (a 12-hour full run per cycle), made economically viable by intelligent caching that reruns only steps affected by a change, keep the model aligned with the world it serves.
- **80% quality arrives fast; 95% takes the majority of time.** ZenML analysed 1,200 production LLM deployments and found reaching 80% quickly but pushing past 95% requires the majority of total development time. Teams that mistake 80% for done ship products that quietly erode user trust.
