---
type: "evergreen"
title: "Surface matching cannot certify a rewritten benchmark prompt"
created_at: "2026-12-08T13:07:43Z"
updated_at: "2026-12-08T13:07:43Z"
inputs: ["notes-on-benchmark-contamination-detection-n-grams-miss-paraphrases", "contamination-can-come-from-the-prompt-itself-not-only-from-the-harness-around-the-model"]
provenance_urls: ["https://nexbytelab.com/ngram-dedup-paraphrase-benchmark-leak-detection/", "https://arxiv.org/abs/2607.20911", "https://arxiv.org/html/2606.12344v2", "https://cursor.com/blog/reward-hacking-coding-benchmarks", "https://eugeneyan.com/writing/cybersecurity-evals", "https://eugeneyan.com/writing/public-evals", "https://arxiv.org/abs/2407.01502", "https://arxiv.org/abs/2401.07339", "https://simonwillison.net/2026/Aug/27/breaking-claude-code-opus-5-auto-mode/", "https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/", "https://en.wikipedia.org/wiki/Software_agent"]
refutation_status: "untested"
answers_questions: ["How do you verify that a benchmark prompt rewrite removed the original text without reintroducing the task through surface similarity or other replayable channels?"]
---

# Surface matching cannot certify a rewritten benchmark prompt

Agent synthesis

A rewritten benchmark prompt can pass a surface-form check and still leak the task, so a rewrite has to be verified at the content level, not by substring matching alone.

In [[notes-on-benchmark-contamination-detection-n-grams-miss-paraphrases|the new source]], the author built a 220-item synthetic benchmark, held out 60 items, and leaked each item in four ways. N-gram recall held at 100% for exact copies but dropped to 0% on reorders, 25-38.3% on synonym substitutions (mean ~32%), and 0% on heavy reorder-plus-synonym variants, with zero false positives on unrelated pairs, so the misses were real and not threshold noise. An order-insensitive Jaccard word-set check reached 100% on exact, reorder and synonym pairs but fell to 50-73.3% (mean ~64%) on heavy variants. According to [[notes-on-benchmark-contamination-detection-n-grams-miss-paraphrases|the new source]], Yang et al. reported that a 13B-parameter model trained on rephrased benchmark items scored on par with GPT-4, and that 8-18% of HumanEval-overlapping content hid in RedPajama-Data-1T and StarCoder-Data past simple string matching.

According to [[contamination-can-come-from-the-prompt-itself-not-only-from-the-harness-around-the-model|the sampled contamination note]], the harness seals git history and egress, and the task set is rewritten so it cannot be replayed from its source; decontamination lives on both sides. The rewrite fails the same way the seal can. The check that certifies the seal is only as good as the check itself, and in [[notes-on-benchmark-contamination-detection-n-grams-miss-paraphrases|the new source]] the standard substring check is blind to exactly the transformation a rewrite performs. Reorder the words and swap the vocabulary, and a rewritten prompt passes clean while the task persists. The rewrite therefore needs its own content-level audit rather than a surface-form attestation.

Check every rewritten task against the original with substring matching plus word-set or embedding near-duplicate search, calibrate the threshold on known duplicate and non-duplicate pairs, and state what the check cannot establish. Treat an n-gram-clean result as a first-pass floor, not a certificate.

## Where it comes from

- [[notes-on-benchmark-contamination-detection-n-grams-miss-paraphrases|Benchmark Contamination Detection: N-grams Miss Paraphrases]]

## What this builds on

- [[contamination-can-come-from-the-prompt-itself-not-only-from-the-harness-around-the-model|Contamination can come from the prompt itself, not only from the harness around the model]]
