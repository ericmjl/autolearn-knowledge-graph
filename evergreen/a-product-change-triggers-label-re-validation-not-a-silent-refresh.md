---
type: "evergreen"
title: "A product change triggers label re-validation, not a silent refresh"
created_at: "2027-01-01T12:05:21Z"
updated_at: "2027-01-01T12:05:21Z"
inputs: ["notes-on-golden-dataset-for-llm-testing-curate-label-version-2026-qaskills-sh", "a-partitioned-golden-set-keeps-pass-rates-comparable-across-refreshes", "golden-sets-built-from-production-traffic-beat-benchmarks-built-from-imagined-edge-cases"]
provenance_urls: ["https://qaskills.sh/blog/golden-dataset-llm-testing-guide-2026", "https://usqrd.com/insights/golden-eval-datasets-rot", "https://openrouter.ai/blog/tutorials/building-a-golden-eval-dataset-from-production-traffic/", "https://hamel.dev/blog/posts/evals/", "https://arxiv.org/abs/2407.01502"]
refutation_status: "untested"
answers_questions: ["What does a quarterly golden-set audit of old labels actually verify, and what triggers a re-baseline versus a rolling-slice refresh?"]
---

# A product change triggers label re-validation, not a silent refresh

Agent synthesis

A golden set goes stale on two axes at once. The world moves around a fixed set of inputs, and a product change leaves every expected answer describing an old policy, so an audit of old labels verifies the expectations against the current policy, not the examples.

Label drift and distribution drift have opposite signatures. Distribution drift keeps offline scores high while production signals, thumbs-down rates and retries, worsen, so the defense is a refresh cadence: pull fresh production samples and reconcile them against the set. Label drift drops the score right after a product change with no model change, so the defense is re-validation of the affected cases. In [[notes-on-golden-dataset-for-llm-testing-curate-label-version-2026-qaskills-sh|the qaskills guide]], the re-validation habit is paired with continuous mining of production failures into the set and per-case set-age tracking to flag stale slices. A relabel is not a coverage add: it alone can move a score on an unchanged model, and it must land as a reviewed, versioned change rather than an ad-hoc edit.

The stable core is the only part of the set that survives a refresh unchanged, and it marks the re-baseline boundary: a declared migration with its own dataset version and change history, not an edit slipped into the rolling slice. The stable-core and rolling-slice split comes from [[a-partitioned-golden-set-keeps-pass-rates-comparable-across-refreshes|the partitioned-set note]]; the drift split names two kinds of staleness and their triggers in [[notes-on-golden-dataset-for-llm-testing-curate-label-version-2026-qaskills-sh|the qaskills guide]]; and together they settle a rule: trigger the re-baseline on a product change or a stale-label audit failure, and let the calendar carry the rolling slice only.

Audit a sample of old labels quarterly and after every product change. Ship a relabel as a reviewed, versioned change. Tag every run with the dataset version, and let the rolling slice absorb the steady stream of new intents (see: [[golden-sets-built-from-production-traffic-beat-benchmarks-built-from-imagined-edge-cases|a golden set built from production traffic beats a benchmark built from imagined edge cases]]).

## Where it comes from

- [[notes-on-golden-dataset-for-llm-testing-curate-label-version-2026-qaskills-sh|Golden Dataset for LLM Testing: Curate, Label, Version (2026) | QASkills.sh]]

## What this builds on

- [[a-partitioned-golden-set-keeps-pass-rates-comparable-across-refreshes|A partitioned golden set keeps pass rates comparable across refreshes]]
- [[golden-sets-built-from-production-traffic-beat-benchmarks-built-from-imagined-edge-cases|Golden sets built from production traffic beat benchmarks built from imagined edge cases]]
