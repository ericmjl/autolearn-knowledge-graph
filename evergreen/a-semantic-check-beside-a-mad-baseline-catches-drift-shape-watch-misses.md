---
type: "evergreen"
title: "A semantic check beside a MAD baseline catches drift shape-watch misses"
created_at: "2026-12-28T06:06:20Z"
updated_at: "2026-12-28T06:06:20Z"
inputs: ["notes-on-the-semantic-gap-in-data-quality-why-your-monitoring-is-lying-to-you", "a-7-run-mad-baseline-on-duration-and-size-catches-silent-drift-that-exit-0-hides"]
provenance_urls: ["https://dev.to/vivekjami/the-semantic-gap-in-data-quality-why-your-monitoring-is-lying-to-you-af4", "https://runvouch.com/blog/agent-drift-detection-output-size-duration", "https://jatinbansal.com/ai-engineering/long-horizon-reliability/", "https://arxiv.org/html/2603.29231v1", "https://sierra.ai/blog/benchmarking-ai-agents", "https://eugeneyan.com/writing/public-evals", "https://arxiv.org/abs/2407.01502", "https://arxiv.org/abs/2401.07339"]
refutation_status: "untested"
answers_questions: ["What semantic check should sit alongside a 7-run MAD baseline for silent drift, and how does it distinguish confident nonsense from real output?"]
---

# A semantic check beside a MAD baseline catches drift shape-watch misses

Agent synthesis

A MAD baseline watches the shape of an agent's output, duration and byte size, and cannot read meaning; a semantic check beside it closes the gap for structurally perfect rows that carry test data, dead references, or wrong dates.

According to [[notes-on-the-semantic-gap-in-data-quality-why-your-monitoring-is-lying-to-you|the semantic-gap source]], the rollout runs shadow-only first and measures detection accuracy against production incidents before any automatic action fires; high-confidence anomalies then trigger actions, and the layer scales across pipelines. The reported examples include a 50K-article/day financial news pipeline that caught 847 test rows in 4 seconds and a healthcare referral pipeline that flagged 12% deprecated ICD-10 codes at 88% precision.

Exit 0 hides collapse, short circuit, and bloat, and a confident run at the usual speed passes shape-watch anyway (see: [[a-7-run-mad-baseline-on-duration-and-size-catches-silent-drift-that-exit-0-hides|shape watches speed and size, not meaning]]). Shape flags the changed run; meaning confirms the change is real.

Keep the MAD baseline on every scheduled agent, add a semantic check over a sample of its output, and gate any automatic action on a confidence threshold rather than on the shape change alone.

## Where it comes from

- [[notes-on-the-semantic-gap-in-data-quality-why-your-monitoring-is-lying-to-you|The Semantic Gap in Data Quality: Why Your Monitoring is Lying to You]]

## What this builds on

- [[a-7-run-mad-baseline-on-duration-and-size-catches-silent-drift-that-exit-0-hides|A 7-run MAD baseline on duration and size catches silent drift that exit 0 hides]]
