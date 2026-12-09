---
type: "evergreen"
title: "Pin, anchor, migrate and re-check the LLM judge as a versioned dependency"
created_at: "2026-12-08T12:04:05Z"
updated_at: "2026-12-08T12:04:05Z"
inputs: ["notes-on-the-llm-judge-is-a-versioned-dependency-not-neutral-infrastructure-tianpan-co", "calibrated-judges-not-trusted-ones-keep-evaluation-honest"]
provenance_urls: ["https://tianpan.co/blog/2026/05/17/llm-judge-versioned-dependency-eval-history", "https://builder.aws.com/content/3H8qTeKHyPXyLX8Nf8HTElUBZJR/a-practitioners-guide-to-llm-as-a-judge-calibration-on-amazon-bedrock", "https://arxiv.org/html/2605.29442v1", "https://arxiv.org/abs/2401.07339", "https://addyosmani.com/blog/ai-coding-workflow/", "https://alignment.anthropic.com/2026/agentic-misalignment-summer-2026/", "https://www.ratkonikolic.com/p/evaluation-how-do-you-know-any-of", "https://arxiv.org/html/2604.22891v4", "https://langfuse.com/resources/engineering/rag-faithfulness-evaluation", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model"]
refutation_status: "untested"
answers_questions: ["How stale can human-label calibration sets be, and what refreshes them?"]
links: [{"to": "a-calibrated-judge-gates-only-the-decisions-its-measured-precision-supports", "rel": "extends", "why": "B builds on the calibrated-judge synthesis and adds the versioned-dependency management layer: pinning, anchor sets, migration mapping and re-checking."}]
---

# Pin, anchor, migrate and re-check the LLM judge as a versioned dependency

Agent synthesis

The LLM judge is a versioned dependency, not a neutral oracle, so eval history stays readable only if the judge is pinned, anchored, migrated with a measured mapping, and re-checked on a cadence.

The mechanism is an exchange-rate discipline. When the judge changes, the new ruler grades differently, not uniformly harder: it may be stricter about hallucinated citations and more lenient about verbosity, and the shift lands unevenly across slices, so a trend line that crosses a judge change is two trends in one line, not one trend. Pin the judge model, snapshot ID, decoding parameters and rubric prompt per suite, record the pin beside every score, and keep a frozen anchor set of about fifty to a few hundred outputs spanning the full quality range as the eval equivalent of a calibration weight in a vault.

The mechanics come from [[notes-on-the-llm-judge-is-a-versioned-dependency-not-neutral-infrastructure-tianpan-co|the new source]]: a judge-migration protocol re-scores the whole anchor set with old and new judges, and the two score vectors give the measured mapping, the exchange rate, for restating old scores or for honestly re-baselining comparisons. The seam gets a changelog entry and a literal vertical line on the dashboard, the calibration cadence re-runs the judge against a human-labeled set on a fixed schedule, and even a pinned judge stays a stable instrument rather than a calibrated one, because per-instance variance under trivial perturbations and a ground-truth mapping that drifts with the input distribution mean calibration is earned and maintained, not granted at setup. This connects with [[calibrated-judges-not-trusted-ones-keep-evaluation-honest|the calibrated-judges note]]: that synthesis gates on discriminability, self-preference and human agreement on live traffic, while the instrument-management half comes from [[notes-on-the-llm-judge-is-a-versioned-dependency-not-neutral-infrastructure-tianpan-co|the new source]], the pin, the anchor set, the migration protocol and the visibility seam that keep those gates comparable across judge changes. Pairing the two, the production gate is not only a three-number check, it is a pinned three-number check with a frozen anchor set, a recorded judge identity on every score, and a migration protocol with an anchor-set delta before any new judge goes live.

Start with the audit on the most-watched dashboard: which exact judge version produced every point on the line. If you cannot answer, the trend is not a trend. Pin the judge, build the anchor set this week, log the judge version on every score, and re-check calibration on a fixed cadence against a human-labeled set.

## Where it comes from

- [[notes-on-the-llm-judge-is-a-versioned-dependency-not-neutral-infrastructure-tianpan-co|The LLM Judge Is a Versioned Dependency, Not Neutral Infrastructure - TianPan.co]]

## What this builds on

- [[calibrated-judges-not-trusted-ones-keep-evaluation-honest|Judges need calibration against human labels and re-calibration after upgrades]]

## How it relates

- Extends [[a-calibrated-judge-gates-only-the-decisions-its-measured-precision-supports|A calibrated judge gates only the decisions its measured precision supports]]: B builds on the calibrated-judge synthesis and adds the versioned-dependency management layer: pinning, anchor sets, migration mapping and re-checking.
