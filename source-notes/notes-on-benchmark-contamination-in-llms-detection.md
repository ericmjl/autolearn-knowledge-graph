---
type: "source-note"
title: "Notes on: Benchmark Contamination in LLMs: Detection"
raw: "benchmark-contamination-in-llms-detection"
url: "https://mbrenndoerfer.com/writing/benchmark-contamination-llm-detection-mitigation"
created_at: "2026-12-12T03:11:36Z"
updated_at: "2026-12-12T03:11:36Z"
---

# Notes on: Benchmark Contamination in LLMs: Detection

- Source: [[benchmark-contamination-in-llms-detection]]
- Link: <https://mbrenndoerfer.com/writing/benchmark-contamination-llm-detection-mitigation>

## What it says

The chapter on benchmark contamination in LLMs explains how contamination enters training data and how to detect it. Leakage comes in verbatim, paraphrased, and conceptual forms, and internet-scale pretraining, emergent few-shot learning, and memorization capacity make it an inevitability rather than a possibility. Detection is layered: n-gram overlap's C(B,T) ratio as a first-pass filter, MinHash with LSH for near-duplicate screening at trillion-token scale, sentence embedding similarity for paraphrases, perplexity-based and differential perplexity detection against a clean reference model, AST canonicalization for code, membership inference, and statistical holdout-split gap testing. Mitigation combines data filtering, canary insertion, dynamic benchmarks, held-out contamination sets, and private holdouts; perfect detection remains theoretically impossible, so evaluation requires accepting residual uncertainty.

## Claims drawn from this source

- **No single detection method suffices.** Researchers combine several complementary approaches because each has different sensitivity and computational tradeoffs. Verbatim contamination is easy to catch with string matching, paraphrased contamination is pernicious and evades string matching, and conceptual contamination sits in a philosophical gray zone.
- **N-gram overlap is a first-pass filter, not a certifier.** The contamination signal C(B,T) = |N_B n-grams intersecting N_T n-grams| / |N_B|, with thresholds around C > 0.8 for n >= 13 giving reliable detection; the GPT-3 paper marked any evaluation set with more than 13-gram overlap with training data. Short n-grams produce false positives from coincidental phrases; at 13 tokens accidental occurrence is vanishingly unlikely.
- **MinHash and LSH scale near-duplicate detection to trillion-token corpora.** k independent hash functions produce signature vectors whose probability of matching equals the Jaccard similarity of the underlying sets, cutting O(N*M) to O(N+M). With 128 permutations and 5-word n-grams, an LSH threshold of 0.5 catches near-duplicates including light paraphrases; highly abstracted paraphrases sharing no word sequences still slip through.
- **Embedding similarity catches semantic paraphrase that n-grams miss.** Cosine similarity over sentence embeddings flags paraphrases that share no 13-grams; scores above 0.9 suggest contamination, but thresholds need careful tuning against semantically similar distinct sources, and billion-scale screening needs GPU resources and FAISS. Combining semantic similarity with format evidence, for example a document that is both similar and in multiple-choice format, makes contamination more likely.
- **Code contamination needs AST canonicalization.** Parse code to Abstract Syntax Trees, strip comments and whitespace, rename variables systematically (var_1, var_2, ...), and hash the normalized structure. This catches logically identical code with different variable names that share no n-grams beyond generic keywords, which is especially acute for HumanEval and MBPP.
- **Differential perplexity isolates contamination without training data access.** Delta(x) = PPL_reference(x) - PPL_suspect(x) compares a suspect model against an uncontaminated reference of similar scale. Large positive deltas mean the suspect finds the example unexpectedly easy, showing prior exposure; the method requires a trustworthy reference model but needs no access to training data.
- **Statistical holdout-split gaps give population-level evidence.** Comparing accuracy on a public test split against a held-out private split gives contamination signal acc_public - acc_private; a large positive gap cannot come from chance variation and was used in GLUE and SuperGLUE leaderboard designs that kept hidden test labels. This asks whether a model behaves as if the benchmark was in training, not per-example membership.
