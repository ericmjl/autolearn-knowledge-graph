---
type: "source-note"
title: "Notes on: Golden dataset evaluation: build and maintain LLM test sets - Langfuse"
raw: "golden-dataset-evaluation-build-and-maintain-llm-test-sets-langfuse"
url: "https://langfuse.com/resources/engineering/golden-dataset-evaluation"
created_at: "2026-12-15T00:02:30Z"
updated_at: "2026-12-15T00:02:30Z"
---

# Notes on: Golden dataset evaluation: build and maintain LLM test sets - Langfuse

- Source: [[golden-dataset-evaluation-build-and-maintain-llm-test-sets-langfuse]]
- Link: <https://langfuse.com/resources/engineering/golden-dataset-evaluation>

## What it says

The Langfuse engineering guide defines a golden dataset as a curated collection of inputs with reviewed reference outputs (or explicit pass criteria) that represents what your application must handle, and argues that building one is easy while keeping it representative is the part most teams get wrong. It covers building from production traces (the + Add to dataset action, bulk filtering, CSV import, and synthetic augmentation for thin regions), enforcing schema validation from day one, and the maintenance loop: dedup on intake, item versioning with pinned experiment runs, deliberate retirement rather than silent deletion, quarterly review of items older than six months, and CI regression gates that fail on a delta against a designated baseline. Drift is detected structurally: continuous addition of sampled recent traces and fresh failures, added-date metadata for age distribution, and a divergence symptom between strong experiment scores and weakening production signals.

## Claims drawn from this source

- **A golden dataset is curated, reviewed, and scoped to one component or behavior.** Each item records an input and a reviewed definition of what a correct response looks like; the trust is the entire value, since an unreviewed pile produces scores nobody acts on while a reviewed set produces scores that block or promote releases, and a dataset targets one component such as retrieval, routing, or summarization, not a mix of behaviors.
- **Size is matched to the job: tens to low hundreds for per-PR gates, 20-50 starting reviewed items growing to 100-1000 for a full regression set.** The working sizes: tens to low hundreds for a gate that runs on every pull request, keeping the full set for release branches or nightly runs; start with 20 to 50 reviewed items covering the most important behaviors to catch gross regressions, then grow toward 100 to 1000 for a full regression set, with coverage of distinct failure modes mattering more than raw count.
- **Every failure mode that caused an incident or support ticket belongs in the dataset.** Coverage of failure modes, not just happy paths, matters most: the ambiguous question, the multi-part request, the wrong-language input, and the prompt-injection attempt each deserve at least a few items, because a dataset of easy cases scores 95 percent forever and tells you nothing.
- **Freshness decays silently; the set is an append-mostly log with dated items.** A set assembled in January describes January's traffic; users ask different questions by July while the product ships new features, so items should be dated in metadata and the set treated as an append-mostly log that tracks production, with a quarterly review pass over items older than six months.
- **Dataset drift is detected by divergence between experiment scores and production signals.** The clearest symptom is strong experiment scores while production signals such as user feedback or online evaluator scores weaken; counter it structurally by continuously adding sampled recent traces and fresh failures, recording an added date per item to measure the age distribution, and retiring items for behaviors that no longer exist.
- **Deduplicate on intake and version the dataset; experiments run against pinned versions.** Before adding an item, check whether the dataset already covers the same intent by exact-matching normalized inputs or by embedding similarity for paraphrases, and keep the hardest one or two variants per cluster; datasets are versioned automatically on every addition or deletion, experiments record the dataset state they ran against, and comparisons should pin a dataset version so both runs are tested on the same items.
- **Synthetic items fill gaps but must extend, not replace, a production-grounded core.** Synthetic generation covers paraphrases of known-hard inputs, edge cases for newly launched features, and adversarial phrasings, but each synthetic item must be reviewed with the same rigor as a real one, because unreviewed synthetic items dilute the trust that makes the set golden.
