---
type: "source-note"
title: "Notes on: Why Did Your LLM Golden Dataset Go Stale? A Maintenance and Sampling Workflow"
raw: "why-did-your-llm-golden-dataset-go-stale-a-maintenance-and-sampling-workflow"
url: "https://oneuptime.com/blog/post/2026-08-31-maintain-stale-llm-golden-dataset/view"
created_at: "2026-12-03T14:01:20Z"
updated_at: "2026-12-03T14:01:20Z"
created: "2026-12-03T14:01:20Z"
date: "2026-12-03"
---
- Archived full text: [[why-did-your-llm-golden-dataset-go-stale-a-maintenance-and-sampling-workflow|Full archived text, with credits]]
- Link: <https://oneuptime.com/blog/post/2026-08-31-maintain-stale-llm-golden-dataset/view>

## What it says

The article argues that a golden dataset can remain perfectly valid JSON while becoming a poor model of the product because users change, documentation is revised, new tools appear, and policies move, and that dataset maintenance is therefore a controlled process of detecting drift, refreshing representative samples, and distinguishing a changed product contract from a degraded model. It lays out seven kinds of staleness (traffic, system, knowledge, policy, label, saturation, contamination), a dataset health dashboard comparing a recent production window against the golden set, a three-pool design (stable anchors, rolling representative cases, challenge cases), a repeatable refresh cycle (freeze a window, generate candidates, deduplicate, stratified labeling, re-run calibration, publish a new immutable version), label refresh without rewriting history (versioned source documents, blinded randomized overlap sets, judge recalibration), and conservative retirement of obsolete rows with a reason recorded, ending with the point that the goal is a measurement whose changes can be explained rather than a permanently comparable number at any cost.

## Claims drawn from this source

- **A golden dataset can stay valid JSON while no longer modeling the product.** Users change, documentation is revised, new tools appear, policies move, and old hard cases become easy, so a comforting score stops predicting production quality.
- **Dataset maintenance is a controlled process, not adding rows.** It detects drift, refreshes representative samples, preserves important historical regressions, and distinguishes a changed product contract from a degraded model.
- **Different drift types need different repairs.** Traffic, system, knowledge, policy, label, saturation, and contamination drift each require separate fixes, and policy drift must not be fixed by lowering a score threshold.
- **A single global drift number hides risk.** A two-percent traffic slice may carry the highest risk and deserve a permanent minimum sample size, so dashboards compare intent, route, locale, token-length bucket, retrieval source, tool choice, outcome, severity, and user segment.
- **Use anchor regressions plus a rolling stratified sample.** Three explicit pools: anchors that stay stable unless the contract changes, rolling representative cases whose stratified allocation floors rare but consequential strata, and challenge cases that probe new capabilities without pretending to represent traffic frequency.
- **Refresh is a versioned cycle, not a one-shot edit.** Freeze a production sampling window, generate privacy-safe candidates, cluster and deduplicate, select a stratified review batch, label independently under the current rubric, re-run a calibration subset, publish a new immutable version with the prior one retained.
- **Judges must be recalibrated against freshly adjudicated samples.** For subjective criteria, send a blinded randomized overlap set to multiple reviewers, track raw agreement and disagreements by class, and recalibrate the LLM judge against the newly adjudicated sample before scaling it.
- **Retire cases conservatively and keep an audit report.** Retire obsolete, duplicated, or irreproducible rows to an archive with a reason, and every dataset release should carry a report of source window, sampling plan, counts by slice, additions and removals, label changes, and scorer versions.

## Entities mentioned

- [[Entities/Concept/calibration|calibration]] (Concept)
- [[Entities/Concept/dataset-maintenance|dataset maintenance]] (Concept)
- [[Entities/Concept/drift|drift]] (Concept)
- [[Entities/Concept/golden-set|golden set]] (Concept)
- [[Entities/Concept/immutable-version|immutable version]] (Concept)
- [[Entities/Concept/staleness|staleness]] (Concept)
- [[Entities/Method/blinded-randomized-overlap-set|blinded randomized overlap set]] (Method)
- [[Entities/Method/llm-as-a-judge|LLM-as-a-judge]] (Method)
- [[Entities/Method/refresh-cycle|refresh cycle]] (Method)
- [[Entities/Method/rolling-stratified-sample|rolling stratified sample]] (Method)
- [[Entities/Method/three-explicit-pools|three explicit pools]] (Method)
- [[Entities/Tool/dataset-health-dashboard|dataset health dashboard]] (Tool)
