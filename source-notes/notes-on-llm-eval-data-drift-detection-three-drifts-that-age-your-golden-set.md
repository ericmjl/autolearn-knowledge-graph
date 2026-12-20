---
type: "source-note"
title: "Notes on: LLM Eval Data Drift Detection: Three Drifts That Age Your Golden Set"
raw: "llm-eval-data-drift-detection-three-drifts-that-age-your-golden-set"
url: "https://futureagi.com/blog/llm-eval-data-drift-detection-2026/"
created_at: "2026-12-20T20:02:58Z"
updated_at: "2026-12-20T20:02:58Z"
---

# Notes on: LLM Eval Data Drift Detection: Three Drifts That Age Your Golden Set

- Source: [[llm-eval-data-drift-detection-three-drifts-that-age-your-golden-set]]
- Link: <https://futureagi.com/blog/llm-eval-data-drift-detection-2026/>

## What it says

An operations guide for catching the three drifts that age an LLM golden set: input-distribution drift, prompt-template drift, and retrieval-corpus drift. It gives one signal per drift (embedding cosine distance, a nightly template hash, top-k overlap), a monthly four-step refresh protocol (stratified sample, label against the active rubric, version the dataset, re-baseline the CI gate), and four anti-patterns that hide the rot.

## Claims drawn from this source

- **The eval score does not warn you that the golden set stopped representing production.** A golden set is a snapshot of a distribution on authoring day; by May the production query distribution has shifted, the template moved, and the corpus rotated, while the eval stays honest about the wrong product. Eight percent of current traffic can ask about a feature the golden set has zero examples of.
- **Input-distribution drift is caught by embedding cosine distance.** Compute one centroid for the golden set on the same embedder used for retrieval and a rolling 7-day centroid over production traces; alert when the distance crosses two standard deviations of a 30-day baseline. KL divergence on intent tags gives sharper attribution, and nightly HDBSCAN clusters with zero golden-set neighbors show uncovered long-tail intents.
- **Prompt-template drift is caught by hashing the active template nightly.** Hash the system message plus few-shot block plus tool schema, compare against the hash stored alongside the dataset, alert on mismatch, and pin every dataset version to the template hash it was authored against.
- **Retrieval-corpus drift is caught by top-k overlap, not by groundedness.** Snapshot the retrieved chunks for every golden-set query at authoring time, then on each refresh cadence re-retrieve and compute BM25 or embedding-cosine overlap; alert when overlap drops below 0.6 (a 40 percent drop). The generator can faithfully ground in a doc that does not apply, so groundedness stays high while retrieval moves.
- **The refresh protocol runs monthly, weekly under fast change, and immediately after a vendor bump or re-index.** Step 1: stratified sample of 200 to 500 recent production traces from the last 14 to 28 days, over-representing new intents. Step 2: label against the active rubric with hand corrections or SME review. Step 3: version the dataset as a new named collection pinned to the template hash, embedder version, and retrieval-corpus snapshot. Step 4: re-baseline the CI gate and capture the score delta between old and new versions on the same model.
- **Most score movement between refreshes is dataset rot, not model drift.** The guide reports that the score delta between v3 and v4 on the same model shows 30 to 50 percent of the movement was the dataset, not the model; keeping the previous version live for at least one release cycle lets teams A/B the two scores.
- **Four anti-patterns hide dataset rot.** Treating the golden set as ground truth instead of a versioned artifact, skipping input-distribution monitoring, versioning prompt templates and eval datasets in separate places, and never snapshotting the retrieval corpus. All four leave the dataset silently stale until users complain.
