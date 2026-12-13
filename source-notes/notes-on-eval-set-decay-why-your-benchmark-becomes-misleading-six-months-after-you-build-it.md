---
type: "source-note"
title: "Notes on: Eval Set Decay: Why Your Benchmark Becomes Misleading Six Months After You Build It - TianPan.co"
raw: "eval-set-decay-why-your-benchmark-becomes-misleading-six-months-after-you-build-it"
url: "https://tianpan.co/blog/2026/04/19/eval-set-decay-benchmark-drift"
created_at: "2026-12-13T15:05:10Z"
updated_at: "2026-12-13T15:05:10Z"
---

# Notes on: Eval Set Decay: Why Your Benchmark Becomes Misleading Six Months After You Build It - TianPan.co

- Source: [[eval-set-decay-why-your-benchmark-becomes-misleading-six-months-after-you-build-it]]
- Link: <https://tianpan.co/blog/2026/04/19/eval-set-decay-benchmark-drift>

## What it says

The source argues that an eval set is a frozen snapshot of the user distribution at the moment it is built, and that real traffic diverges from it in a directional, accelerating way. Green eval scores keep landing while the traffic the set represents drifts away, so the benchmark quietly stops measuring production reality. The fix is to treat eval maintenance as an ongoing engineering function: continuously sample live traffic, measure drift with coverage heatmaps and semantic-distance checks, refresh on a monthly cadence, retire stale cases, and version the set like code.

## Claims drawn from this source

- **An eval set is a frozen snapshot of the user distribution.** Real traffic is not frozen. Users evolve how they phrase requests, new use cases emerge, and edge cases invisible in beta become common in broad release.
- **Decay is directional and accelerating, producing three failure modes.** Misleading green metrics, invisible failure-class emergence, and benchmark saturation without capability gain, including scores climbing toward 98-99% while real performance plateaus or falls.
- **Decay runs through vocabulary evolution, cohort change, use case drift, and domain knowledge currency.** Users adapt their language to what they observe works, a product launched to ML engineers reaches enterprise operations teams at 10x scale, and ground truth decays through passage of time, with high-churn domains going stale in weeks.
- **Production-eval semantic distance is the early-warning signal.** Embed a sample of recent production queries and eval cases in the same space and measure centroid distance and overlap; a weekly check can automate this.
- **Coverage heatmaps make decay spatial.** Cluster production queries by topic, intent, and phrasing pattern, measure what fraction of each cluster has corresponding eval cases, and point to the query types with zero eval coverage.
- **Statistical drift tests catch actionable drift.** Kolmogorov-Smirnov or Population Stability Index on embedded query distributions on a rolling basis; PSI above roughly 0.2 warrants investigation.
- **Quality drift is invisible to infrastructure monitoring.** A customer support bot with 99.2% uptime and healthy latency can see its hallucination detection score drop from 94% to 82% over a quarter with no alerts firing.
- **Maintenance is an ongoing engineering function, not a one-time task.** Establish continuous production sampling at 5-10% of traffic into a candidate pool, prioritize low-coverage and high-uncertainty cases, retire cases older than six months, review monthly, and version the eval set alongside the model quality number.
- **Patterns that look like decay fixes but are not work.** Expanding the set without diversifying it, relying solely on LLM-as-judge on static cases, and trusting A/B test metrics as a proxy for eval coverage all fail; the eval set is treated as wrong by default, not the model.
