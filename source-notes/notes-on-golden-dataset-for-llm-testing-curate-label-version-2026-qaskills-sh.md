---
type: "source-note"
title: "Notes on: Golden Dataset for LLM Testing: Curate, Label, Version (2026) | QASkills.sh"
raw: "golden-dataset-for-llm-testing-curate-label-version-2026-qaskills-sh"
url: "https://qaskills.sh/blog/golden-dataset-llm-testing-guide-2026"
created_at: "2027-01-01T12:01:34Z"
updated_at: "2027-01-01T12:01:34Z"
---

# Notes on: Golden Dataset for LLM Testing: Curate, Label, Version (2026) | QASkills.sh

- Source: [[golden-dataset-for-llm-testing-curate-label-version-2026-qaskills-sh]]
- Link: <https://qaskills.sh/blog/golden-dataset-llm-testing-guide-2026>

## What it says

The guide treats the golden dataset as the single most important artifact in LLM evaluation: a curated, labeled collection of real inputs and their expected outputs or grading criteria, version-controlled so scores stay comparable and refreshed so it does not drift from how users actually behave. It covers sourcing from production traffic, labeling discipline (closed-form exact labels, open-ended rubrics, agent success criteria), versioning with per-run dataset tags, drift detection (distribution drift vs label drift), and sizing (small real core, tiered fast-and-comprehensive).

## Claims drawn from this source

- **Labels are the ground truth.** The guide defines the gold in golden dataset as the trusted, agreed-upon expectation per case; without labels, a dataset is just inputs, and a useful set must be representative, labeled, and stable and versioned.
- **Real production traffic beats synthetic sets.** The highest-value source of cases is anonymized production traffic, sampled stratified across intents, with historical logs and hand-written coverage-gap cases as deliberate supplements; generated cases count as drafts that still need human-checked labels.
- **Labels must be stored and verified like code.** Store the rubric with each case, write a labeling guideline, and measure inter-annotator agreement on a sample; cases carry source, labeled_by, and version_added so scores can be sliced and label provenance audited.
- **A relabel is not a coverage add.** Versioning treats adding, removing, or relabeling a case as a reviewed change, and separates fixing a wrong label from adding new coverage because a relabel can move the score on an unchanged model.
- **Two distinct drifts have distinct symptoms.** Distribution drift shows up as offline scores staying high while production signals worsen; label drift shows up as a score drop right after a product change with no model change, when expected answers reference an old policy or price.
- **Drift defense is a cadence plus failure mining.** Refresh from production on a cadence, mine production failures continuously into the set, re-validate labels after product changes, and track set age per case to flag stale slices for review.
- **Start small and real, then tier the set.** 30-50 carefully chosen cases covering the top intents beat 1,000 sloppy synthetic ones; a fast core for CI plus a larger comprehensive set for periodic deep runs balances cost against coverage.
