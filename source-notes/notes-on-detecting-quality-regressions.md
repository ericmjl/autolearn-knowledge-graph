---
type: "source-note"
title: "Notes on: Detecting Quality Regressions"
raw: "detecting-quality-regressions"
url: "https://menuagentic.com/operations/evaluation-and-observability/quality-regression-detection/"
created_at: "2026-12-13T22:03:58Z"
updated_at: "2026-12-13T22:03:58Z"
---

# Notes on: Detecting Quality Regressions

- Source: [[detecting-quality-regressions]]
- Link: <https://menuagentic.com/operations/evaluation-and-observability/quality-regression-detection/>

## What it says

The source makes the case that judged evaluation cannot be the detector for production quality regressions: production has no labels, judging enough traffic to see a five-point drop takes about fourteen hundred scored runs and roughly a fortnight at realistic sampling rates, while the shape of the run (step count, tool-error rate, retry rate, termination mix) moves within an hour for free. The recommended detector is a layered stack: band trajectories, enforce invariants in CI, judge pairwise only to confirm the anomaly, run a fixed canary suite on a schedule to catch silent third-party changes, and wire every alert to a rollback action that closes confirmed regressions into the offline eval set.

## Claims drawn from this source

- **Judging enough traffic to see a five-point drop needs about fourteen hundred scored runs.** Detecting a drop from 90% to 85% success at alpha 0.05 and power 0.80 needs 700 runs per arm, about 1,400 in total; at 2,000 runs/day, judging 100% of traffic is detectable inside a day at 2x inference, but judging 5% of traffic takes about two weeks.
- **The shape of the run moves hours before a judged metric could.** Steps per run (p50, p90, and the fraction hitting the step cap), per-tool error rate, retry and reformulation rate, termination-reason mix, context length at the final turn, and refusal/clarification rate are visible in the traces without any labels, cost nothing, and shift within an hour of an unannounced change; the step-cap rate is called the single most informative number on the list.
- **Invariants are the cheapest unambiguous quality signal.** Structured-output validation failures (flat zero under constrained decoding), loop detection (the same tool with the same arguments three times in one run), citation grounding in the cited chunk, policy-gate hit rate, and a tool-argument distribution drift are rare but signal a defect with no interpretation required; because they need no baseline, they can be enforced in a pre-merge check that gates CI rather than monitoring.
- **Judging is the confirmation, stratified by the anomaly.** Once a band is breached, judge the runs that hit the cap (or the anomaly), judge pairwise against the previous version rather than absolutely, pin and version the judge model, score the trajectory alongside the answer, and keep a small standing human review of judged runs, since the judge itself drifts and the human sample is the first thing cut.
- **A canary suite on a schedule catches silent third-party changes.** Twenty to fifty representative tasks run hourly or daily against the live stack, real tools and real model endpoints, asserting on invariants and band membership rather than exact output, with an adversarial slice of injection attempts permanently in the suite; this is the only instrument that sees a provider model update, an MCP tool-description change, or an index re-embed the same day.
- **Every alert must name the change and wire to a rollback action.** Each alert names prompt version, tool-schema version, model ID, index version, and retrieval config; the first response is to pin and roll back rather than debug, the kill switch is scoped per segment, and every confirmed regression is closed into the offline eval set so the same failure is detected once.
- **Three numbers give the first working detector.** Step-cap rate, per-tool error rate, and termination-reason mix, banded over fourteen days and segmented by tenant, entry point, and agent version, cost nothing beyond the traces already emitted and catch the majority of real regressions before a customer notices.
