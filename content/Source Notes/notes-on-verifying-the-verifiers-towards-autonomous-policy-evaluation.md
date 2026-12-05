---
type: "source-note"
title: "Notes on: Verifying the Verifiers: Towards Autonomous Policy Evaluation"
raw: "verifying-the-verifiers-towards-autonomous-policy-evaluation"
url: "https://ape.socialcatalystlab.org/verify"
created_at: "2026-11-29T13:05:03Z"
updated_at: "2026-11-29T13:05:03Z"
created: "2026-11-29T13:05:03Z"
date: "2026-11-29"
---
- Archived full text: [[verifying-the-verifiers-towards-autonomous-policy-evaluation|Full archived text, with credits]]
- Link: <https://ape.socialcatalystlab.org/verify>

## What it says

Project APE (Social Catalyst Lab and University of Zurich) quantifies how reliable LLM-powered verifiers are by injecting known errors into self-reproducing policy evaluation papers and scoring detectors with a deterministic matcher instead of an LLM judge. It builds the CRED codebook (Classification of Research Errors and Defects), a versioned taxonomy of four chapters: prose-table inconsistency, paper-code inconsistency, execution/reproducibility failure, and data integrity. From 100 host papers that pass a deterministic reproduction gate, it injects one or two errors per paper (n=200 for the single-error pool) and scores 45 detector configurations, spanning single-shot and agentic harnesses and roughly two orders of magnitude in price. Detection recall climbed from 12-14% for models released by July 2024 to 30-40% in January 2025 with the first reasoning models, 80% in February 2026, and 99% in July 2026 (Codex 5.6 Sol, high), while the cheapest price of 50% recall fell roughly 90x over the past year. Ensembles built largely from open-weight models are highly cost-effective (four members reach 99.3% recall at about $0.07 per paper; 15 members reach 100% held-out recall at $0.44), and diversity, not redundancy, drives the gain. The headline recall, however, is not the whole story: recall degrades when a second error is present, per-error outcomes flip between identical runs for mid-ranked models, stated confidence is miscalibrated, and attribution lags detection. On 100 unmutated papers, Codex 5.5 high produced 461 findings of which 449 are valid (97.4%, Wilson interval 95.5-98.5%), but confidence does not separate valid findings from invalid ones, and reviewers agreed on 91.3% before consensus.

## Claims drawn from this source

- **Detection recall climbed from 12-14% in July 2024 to 99% in July 2026.** Models released by July 2024 clustered around 12-14% recall; January 2025 brought 30-40% with the first reasoning models (o1, DeepSeek R1), February 2026 reached 80%, and Codex 5.6 Sol (high) reached 99% on the single-error pool. Recall of 80% or better did not exist at any price before February 2026.
- **Cheaper recall became dramatically cheaper in one year.** The cheapest price of 50% recall fell roughly 90x over the past year, and the cheapest price of 20% recall fell more than 400x in eight months, computed as API-equivalent cost per paper.
- **Within a model family, reasoning effort acts as a price dial, not a free lunch.** Codex 5.5 climbs from 88.5% to 96.5% recall across its effort ladder for 1.9x the cost, Sonnet 4.6 from 72% to 83.5% for 2.6x the cost, and Codex 5.6 Sol from 94.5% to 99% for 2.0x the cost; effort labels are ordinal within a family, not comparable across families.
- **Paper-code inconsistency is the hardest error to catch.** Average per-chapter recall is 99% for execution errors (by design, since the reproduction log is in the input), 80% for data integrity, 64% for prose-table inconsistency, and 48% for paper-code inconsistency; code-side errors are caught by 81% of configurations on average while manuscript-side errors are caught by 54%.
- **Ensembles win through diversity, not redundancy.** A four-member ensemble reaches 99.3% recall at about $0.07 per paper; 15 members reach 100% held-out recall at $0.44. Counter to expectation, correlations in the errors pairs of detectors miss show little clustering by lab, and same-lab configurations do not consistently miss the same errors. The OR rule multiplies findings, so validity of the combined set is not measured.
- **Adding a second error lowers per-defect recall.** In the two-error arm, 17 of 18 configurations lose recall with the same errors paired, with effects from a 9.5-point drop to a 1.5-point gain (median drop of 4 points); finding volume stays flat, and the drop concentrates in the consistency chapters (PCI and PTI).
- **Per-error outcomes flip between identical runs even when aggregate recall is stable.** Aggregate recall differs by only 0-4 percentage points across two identical runs, yet mid-ranked models flip up to 28% of per-error outcomes; Codex 5.5 high changes 1% of outcomes while DeepSeek V4 Flash xhigh changes 15%.
- **Confidence is miscalibrated and does not order with recall.** The current recall leader has AUROC 0.72 for confidence discrimination, below the at-scale median of 0.74; Fable 5 med, a 96.0%-recall configuration, is the best discriminator at AUROC 0.85; among findings above 90% confidence, 16% of Codex 5.6 Sol high's findings detect the injected error compared with 84% of Opus 4.8's.
- **Attribution lags detection.** Among credited findings, the correct chapter is named 93% of the time; 18% of credited PCI findings are emitted as PTI, which accounts for 83% of all misattribution in the pool.

## Entities mentioned

- [[Entities/Concept/confidence|confidence]] (Concept)
- [[Entities/Concept/cred-codebook|CRED codebook]] (Concept)
- [[Entities/Concept/llm-powered-verifiers|LLM-powered verifiers]] (Concept)
- [[Entities/Concept/open-weight-models|open-weight models]] (Concept)
- [[Entities/Concept/paper-code-inconsistency|paper-code inconsistency]] (Concept)
- [[Entities/Concept/per-error-outcomes|per-error outcomes]] (Concept)
- [[Entities/Concept/project-ape|Project APE]] (Concept)
- [[Entities/Concept/redundancy|redundancy]] (Concept)
- [[Entities/Method/deterministic-matcher|deterministic matcher]] (Method)
- [[Entities/Method/ensembles|Ensembles]] (Method)
- [[Entities/Method/llm-as-a-judge|LLM-as-a-judge]] (Method)
- [[Entities/Method/wilson-interval|Wilson interval]] (Method)
- [[Entities/Tool/codex-5.5|Codex 5.5]] (Tool)
- [[Entities/Tool/codex-5.5-high|Codex 5.5 high]] (Tool)
- [[Entities/Tool/codex-5.6-sol|Codex 5.6 Sol]] (Tool)
- [[Entities/Tool/codex-5.6-sol-high|Codex 5.6 Sol high]] (Tool)
- [[Entities/Tool/deepseek-v4-flash-xhigh|DeepSeek V4 Flash xhigh]] (Tool)
- [[Entities/Tool/fable-5-med|Fable 5 med]] (Tool)
- [[Entities/Tool/opus-4.8|Opus 4.8]] (Tool)
- [[Entities/Tool/sonnet-4.6|Sonnet 4.6]] (Tool)
- [[Entities/Dataset/single-error-pool|single-error pool]] (Dataset)
- [[Entities/Metric/auroc|AUROC]] (Metric)
- [[Entities/Metric/detection-recall|detection recall]] (Metric)
- [[Entities/Metric/recall|recall]] (Metric)
- [[Entities/Paper/verifying-the-verifiers-towards-autonomous-policy-evaluation|Verifying the Verifiers: Towards Autonomous Policy Evaluation]] (Paper)
- [[Entities/Organization/social-catalyst-lab|Social Catalyst Lab]] (Organization)
- [[Entities/Organization/university-of-zurich|University of Zurich]] (Organization)
