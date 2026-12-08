---
type: "source-note"
title: "Notes on: Benchmark Contamination Detection: N-grams Miss Paraphrases"
raw: "benchmark-contamination-detection-n-grams-miss-paraphrases"
url: "https://nexbytelab.com/ngram-dedup-paraphrase-benchmark-leak-detection/"
created_at: "2026-12-08T13:03:19Z"
updated_at: "2026-12-08T13:03:19Z"
---

# Notes on: Benchmark Contamination Detection: N-grams Miss Paraphrases

- Source: [[benchmark-contamination-detection-n-grams-miss-paraphrases]]
- Link: <https://nexbytelab.com/ngram-dedup-paraphrase-benchmark-leak-detection/>

## What it says

The author runs a controlled synthetic experiment (220 template-generated test statements, 60 held-out items, four leak variants) to test whether the standard n-gram overlap filter catches paraphrased benchmark leaks. Both detectors showed zero false positives on genuinely unrelated pairs, but the n-gram detector caught 100% of exact duplicates, 0% of reordered items, 25-38.3% of synonym-substituted items, and 0% of heavy reorder-plus-synonym variants (~32% mean on synonym, across 5 seeds), while an order-insensitive Jaccard word-set detector reached 100% recall on exact, reorder, and synonym pairs yet fell to 50-73.3% (mean ~64%) on heavy variants. The author ties the experiment to the literature: Yang et al. found that a 13B model trained on rephrased benchmark items scored on par with GPT-4, and 8-18% of HumanEval-overlapping content sat hidden in RedPajama-Data-1T and StarCoder-Data; 2024 surveys report n-gram matching produces higher false negative rates on subtle differences, Evasive Augmentation Learning achieves score gains while remaining undetected by standard filters, contamination estimates across multiple-choice QA range from 1% to 45%, and Microsoft Phi-1 switched to embedding-based retrieval because n-gram overlap cannot capture logic similarity between coding functions. The author stresses that n-gram filtering is a real first-pass floor, not a contamination guarantee, and that Jaccard overlap degrades once vocabulary changes, so embedding- or similarity-based detectors are the honest answer.

## Claims drawn from this source

- **The standard n-gram filter misses most paraphrased benchmark leaks.** In the experiment, n-gram recall was 0% on reordered items in all 5 seeds, 25-38.3% on synonym-substituted items (mean ~32%), and 0% on heavy reorder-plus-synonym variants, while staying at 100% for exact duplicates.
- **Order-insensitive word-set overlap survives surface-form changes longer.** The Jaccard detector reached 100% recall on exact, reorder, and synonym pairs in every run, but fell to 50-73.3% (mean ~64%) on heavy variants; the 0.5 threshold gave 100% recall with 0% false positives on synonym pairs.
- **Rephrased training items let a small model score near a large one.** Yang et al. found a 13B-parameter model trained on rephrased, not verbatim, benchmark test sets could easily overfit the benchmark and achieve drastically high performance on par with GPT-4, because the n-gram decontamination pass upstream let the rephrased items through.
- **Leakage hid in pretraining corpora that string matching missed.** The same study found 8-18% of HumanEval-overlapping content in pretraining corpora like RedPajama-Data-1T and StarCoder-Data that simple string matching had missed; surveys report n-gram and substring matching carry higher false negative rates on subtle differences and give contamination estimates across multiple-choice QA ranging from 1% to 45%.
- **Adversarial augmentation evades standard filters.** A 2024 survey notes Evasive Augmentation Learning achieved measurable benchmark score gains while remaining undetected by standard filters.
- **Embedding-based retrieval replaces n-grams in code.** A companion 2024 survey calls out the code domain, where n-gram overlap fails to capture logic similarities between coding functions, and documents that Microsoft Phi-1 developers switched to embedding-based retrieval for exactly this reason.
- **N-gram filtering is a first-pass filter, not a guarantee.** The filter caught every exact and most non-trivially-edited duplicate, runs at trillion-token scale essentially free, and carries a 0% false-positive cost, but 'we deduplicated with n-grams' is a materially weaker claim than 'we checked for semantic duplicates', and benchmarks that report only the former report a lower bound on cleanliness.
