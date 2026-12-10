---
type: "evergreen"
title: "Decomposition-conditioned verification repairs chunk-level gating in multi-hop RAG"
created_at: "2026-12-02T07:02:05Z"
updated_at: "2026-12-10T18:12:38Z"
inputs: ["notes-on-paper-page-verification-without-sufficiency-per-chunk-filtering-fails-on-multi-hop-rag", "set-level-sufficiency-gates-built-from-construction-metadata", "notes-on-multi-hop-rag-when-decomposing-questions-beats-retrieving-once-groundy", "notes-on-verification-without-sufficiency-per-chunk-filtering-fails-on-multi-hop-rag-and"]
provenance_urls: ["https://huggingface.co/papers/2608.00585", "https://arxiv.org/html/2605.03534v1", "https://en.wikipedia.org/wiki/Rag", "https://research.google/blog/deeper-insights-into-retrieval-augmented-generation-the-role-of-sufficient-context/", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model", "https://groundy.com/articles/multi-hop-rag-when-decomposing-questions-beats-retrieving-once/", "https://arxiv.org/html/2608.00585v1"]
refutation_status: "untested"
answers_questions: ["Why do set-level sufficiency gates fail on natural hallucination detection while passing on controlled construction-metadata benchmarks?", "What closes the gap between an off-the-shelf decomposer's 0.637 entailment and the gold decomposition's 0.840 in decomposition-conditioned verification?", "Does edit-domination of sufficiency gates generalize beyond HotpotQA and MuSiQue to other multi-hop datasets or single-hop retrieval?"]
links: [{"to": "set-level-sufficiency-gates-built-from-construction-metadata", "rel": "extends", "why": "A builds on B's set-level sufficiency gates and adds a hop-level decomposition/verification mechanism for natural text."}]
---

# Decomposition-conditioned verification repairs chunk-level gating in multi-hop RAG

Agent synthesis

Decomposition-conditioned verification restores the accuracy that per-chunk filtering destroys in multi-hop retrieval. The defect is the premise, not the model: per-chunk scoring reads each chunk as a sufficient premise for a question whose answer no single chunk can carry, and the paragraph holding the answer is the one the question does not name. According to [[notes-on-verification-without-sufficiency-per-chunk-filtering-fails-on-multi-hop-rag-and|the verification source]] and [[notes-on-paper-page-verification-without-sufficiency-per-chunk-filtering-fails-on-multi-hop-rag|the HF paper page]], entailment separates gold from distractor at 0.643, 0.523 and 0.560 AUC on HotpotQA, 2WikiMultihopQA and MuSiQue, while the same pipeline reaches 0.951 on single-hop SQuAD. The failure generalizes across multi-hop datasets, and single-hop is the exception, not the scale of the model: every selector prefers the paragraph the question names, the deficit collapses on comparison questions where both entities are named (embedding advantage +0.271 to +0.002, AUC 0.974), and it deepens with hop count, from 0.819 at two hops to 0.677 at four. Sufficiency, not length, drives the score: the gold pair scores 0.881 and the gold-plus-distractor pair scores 0.127 even though it is longer, and no threshold rescues the case, with only 16.1% of answer-bearing gold paragraphs passing at the most permissive cutoff.

The repair is compositional rather than a stronger verifier. With MuSiQue's gold decomposition, entailment on a later hop rises from 0.546, chance, to 0.840, a paired lift of +0.355 with interval [0.331, 0.382], and hop count stops mattering: 0.848, 0.849 and 0.804 at two, three and four hops. An off-the-shelf Qwen2.5-7B decomposer, given the question and the top retrieved paragraph, reaches 0.637 and captures 31% of that ceiling, and only at two hops. Per [[notes-on-multi-hop-rag-when-decomposing-questions-beats-retrieving-once-groundy|the groundy decomposition source]], iterative retrieval already produces these decompositions for retrieval and discards them before verification; feeding them to the verifier costs one string substitution. The cost of a broken gate grows with the generator: per-chunk gating costs 4.6 Exact Match at 0.5B and 19.4 at 3B on HotpotQA, so better generators lose more. Set-level AUC does not reprice that risk: pair AUC of 0.811 still leaves the argmax landing on the correct gold pair only 44.4% of the time, and no deployable selector beats unfiltered retrieval except the oracle, which sits up to 23.6 points above, 7.2 on HotpotQA and 20.1 on MuSiQue.

[[set-level-sufficiency-gates-built-from-construction-metadata|The set-level gate note]] gets the where right for controlled construction-metadata evaluation, and the hop-level check is the complementary control for natural text, not a substitute: each signal works where it should, embedding for the first-hop anchor (0.92 to 0.97 on question-named evidence), entailment for completions given that anchor. The residual gap lives in the decomposer, not the verifier: iterative, anchor-aware decomposition is what closes the remaining two-thirds, since the anchored setting only works when the anchor is gold (0.661) and is exactly the chance baseline when it is not (0.546), and the two-hop result falls to 0.556 at three hops. Do not gate multi-hop retrieval per chunk. Route by question structure, verify each sub-question against its own evidence, keep a direct-retrieval fallback when decomposition quality looks suspect, and track per-question latency and cache hit rate before crediting decomposition with accuracy.

## Where it comes from

- [[notes-on-paper-page-verification-without-sufficiency-per-chunk-filtering-fails-on-multi-hop-rag|Paper page - Verification Without Sufficiency: Per-Chunk Filtering Fails on Multi-Hop RAG, and Decomposition Repairs It]]
- [[notes-on-multi-hop-rag-when-decomposing-questions-beats-retrieving-once-groundy|Multi-Hop RAG: When Decomposing Questions Beats Retrieving Once · Groundy]]
- [[notes-on-verification-without-sufficiency-per-chunk-filtering-fails-on-multi-hop-rag-and|Verification Without Sufficiency: Per-Chunk Filtering Fails on Multi-Hop RAG, and Decomposition Repairs It]]

## What this builds on

- [[set-level-sufficiency-gates-built-from-construction-metadata|Set-level sufficiency gates, built from construction metadata]]

## How it relates

- Extends [[set-level-sufficiency-gates-built-from-construction-metadata|Set-level sufficiency gates, built from construction metadata]]: A builds on B's set-level sufficiency gates and adds a hop-level decomposition/verification mechanism for natural text.
