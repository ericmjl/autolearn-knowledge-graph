---
type: "source-note"
title: "Notes on: What Is Slice-Based Evaluation? Why Aggregate Accuracy Numbers Lie | Alpesh Nakrani"
raw: "what-is-slice-based-evaluation-why-aggregate-accuracy-numbers-lie-alpesh-nakrani"
url: "https://alpeshnakrani.com/blog/what-is-slice-based-evaluation-why-aggregate-accuracy-lies/"
created_at: "2026-12-23T05:02:35Z"
updated_at: "2026-12-23T05:02:35Z"
---

# Notes on: What Is Slice-Based Evaluation? Why Aggregate Accuracy Numbers Lie | Alpesh Nakrani

- Source: [[what-is-slice-based-evaluation-why-aggregate-accuracy-numbers-lie-alpesh-nakrani]]
- Link: <https://alpeshnakrani.com/blog/what-is-slice-based-evaluation-why-aggregate-accuracy-lies/>

## What it says

Alpesh Nakrani argues that aggregate eval scores hide catastrophic failures on the slices that matter, and that the fix is a slice-based release gate, not a better average. Production evals must be gated per risk slice: partition the golden evaluation dataset into explicit risk slices (adversarial edge cases, multi-hop synthesis, permission boundaries, negation queries, malformed upstream payloads) and block a merge when a pull request regresses on a safety- or revenue-critical slice even if the average improves. A 94% overall pass rate can still hide a 0% pass rate on refund requests or multi-tenant permission checks. In a shadow replay of 2,500 historical production requests, p95 latency ballooned to 5600ms, edge-case failure rates hit 32%, and unit cost hit $3.15 per workflow; after the boundary rebuild, p95 fell to 485ms, exceptions fell to 3%, and unit cost settled at $0.14. Gate every pull request on slice-level evaluation floors, with anomalous production traces sampled into the staging queue so last week's production surprise becomes next week's permanent CI regression test.

## Claims drawn from this source

- **Slice-based release gates, not average gates.** Partition the golden evaluation dataset into explicit risk slices: adversarial edge cases, multi-hop synthesis, permission boundaries, negation queries, and malformed upstream payloads. A pull request that improves average score by two points while regressing on the security or revenue-critical slice is automatically blocked from merging.
- **A 94% average hides 0% slices.** A 94% overall pass rate can hide a 0% pass rate on refund requests or multi-tenant permission checks; production reliability depends on 100% enforcement on safety-critical and revenue-critical slices.
- **Shadow replay exposed the failure.** Soren, a Director of Data and ML at Ironclad Telemetry (a 145-person industrial IoT platform), saw a prototype pass twenty hand-picked cases yet score badly under a shadow replay of 2,500 historical production requests: p95 latency reached 5600ms, edge-case failure rates hit 32%, and unit inference plus verification cost reached $3.15 per completed workflow.
- **Rebuild moved p95, failures, and cost.** After rebuilding around deterministic schemas, calibrated release gates, and a structured eval-driven release harness, p95 latency dropped to 485ms, unhandled exceptions fell to 3%, and unit cost settled at $0.14 per verified run.
- **Slice gates in CI.** Wire a fast 40-to-60 case golden evaluation subset into GitHub Actions so no prompt edit, chunking change, or model upgrade merges if it regresses on safety or revenue-critical slices.
- **Anomalous traces feed next week's CI.** Every completed execution writes an OpenTelemetry span; anomalous traces, retries, abstentions, human overrides, and high-latency outliers are sampled into the staging evaluation queue so last week's production surprise becomes next week's permanent CI regression test.
- **Concrete outcomes within 30 days.** Across deployments instrumented over twelve months, these controls deliver a 55% to 75% reduction in p95 latency, a 60% to 80% drop in unhandled runtime exceptions, and a 3x improvement in engineering iteration velocity, because developers can test changes against the golden CI suite in ninety seconds instead of arguing over anecdotal screenshots.
- **Golden dataset versioning and shadow replay.** Keep golden datasets and prompt specifications versioned in Git alongside application code; replay the stratified suite in CI and run asynchronous shadow traffic for forty-eight hours before shifting live customer traffic to a new model checkpoint.
