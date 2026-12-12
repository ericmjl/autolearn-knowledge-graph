---
type: "evergreen"
title: "Content-level overlap, not substring matching, certifies a rewritten benchmark prompt"
created_at: "2026-12-12T03:14:11Z"
updated_at: "2026-12-12T03:14:11Z"
inputs: ["notes-on-benchmark-contamination-in-llms-detection", "surface-matching-cannot-certify-a-rewritten-benchmark-prompt"]
provenance_urls: ["https://mbrenndoerfer.com/writing/benchmark-contamination-llm-detection-mitigation", "https://nexbytelab.com/ngram-dedup-paraphrase-benchmark-leak-detection/", "https://arxiv.org/abs/2607.20911", "https://arxiv.org/html/2606.12344v2", "https://cursor.com/blog/reward-hacking-coding-benchmarks", "https://eugeneyan.com/writing/cybersecurity-evals", "https://eugeneyan.com/writing/public-evals", "https://arxiv.org/abs/2407.01502", "https://arxiv.org/abs/2401.07339", "https://simonwillison.net/2026/Aug/27/breaking-claude-code-opus-5-auto-mode/", "https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/", "https://en.wikipedia.org/wiki/Software_agent"]
refutation_status: "untested"
answers_questions: ["What content-level near-duplicate checks beyond substring and word-set can certify a rewritten benchmark prompt?"]
---

# Content-level overlap, not substring matching, certifies a rewritten benchmark prompt

Agent synthesis

Content-level overlap, not substring matching, certifies a rewritten benchmark prompt. A rewrite reorders words, swaps vocabulary, and shifts format, so the check that certifies it has to run at the level of meaning, structure, and format rather than at the level of strings.

According to [[notes-on-benchmark-contamination-in-llms-detection|the detection source]], no single test declares a model clean. The stack it describes layers 13-gram overlap as a first-pass filter (C above 0.8 for n >= 13), MinHash with LSH at a 0.5 Jaccard threshold to screen trillion-token corpora in hours, sentence-embedding cosine similarity above 0.9 for paraphrases, AST canonicalization (parse, strip comments, rename variables, hash the normalized tree) for code, and differential perplexity against an uncontaminated reference model when training data stays private. A rewrite of a task slips through each layer only where it shares no structure at all, which is the compositional-contamination case where the components are benign in isolation yet jointly preserve the task.

According to [[surface-matching-cannot-certify-a-rewritten-benchmark-prompt|the sampled surface-matching note]], substring matching alone catches every exact copy yet drops to 25-38.3% on synonym substitutions and 0% on reorders and heavy reorder-plus-synonym variants, while an order-insensitive Jaccard word-set check reaches 100% on exact, reorder and synonym pairs but still falls to 50-73.3% on the heavy variants. Those figures show the word-set check is a floor. [[notes-on-benchmark-contamination-in-llms-detection|The detection source]] separates what the rewrite hides from what it cannot hide: semantics and format recover the paraphrase, structure recovers the code, and perplexity and holdout-split gaps recover the exposure without needing training data. Two checks close the gap the surface check leaves: compare embedding similarity with structural evidence (a document that is both semantically similar and in the same multiple-choice format is more likely contaminated), and compare public-split accuracy against private-split accuracy, which flags contamination as a population effect rather than a per-example one.

Audit every rewritten task at several levels before certifying it: the n-gram floor, the MinHash LSH near-duplicate scan, the embedding comparison against code and format, AST canonicalization for code, and the differential-perplexity and split-gap checks, and state what each layer cannot establish. Treat an n-gram-clean result as a first-pass floor, not a certificate.

## Where it comes from

- [[notes-on-benchmark-contamination-in-llms-detection|Benchmark Contamination in LLMs: Detection]]

## What this builds on

- [[surface-matching-cannot-certify-a-rewritten-benchmark-prompt|Surface matching cannot certify a rewritten benchmark prompt]]
