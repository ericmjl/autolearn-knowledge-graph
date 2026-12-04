---
type: "evergreen"
title: "Decomposition-conditioned verification repairs chunk-level gating in multi-hop RAG"
created_at: "2026-12-02T07:02:05Z"
updated_at: "2026-12-02T07:02:05Z"
inputs: ["notes-on-paper-page-verification-without-sufficiency-per-chunk-filtering-fails-on-multi-hop-rag", "set-level-sufficiency-gates-built-from-construction-metadata"]
provenance_urls: ["https://huggingface.co/papers/2608.00585", "https://arxiv.org/html/2605.03534v1", "https://en.wikipedia.org/wiki/Rag", "https://research.google/blog/deeper-insights-into-retrieval-augmented-generation-the-role-of-sufficient-context/", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model"]
refutation_status: "untested"
answers_questions: ["Why do set-level sufficiency gates fail on natural hallucination detection while passing on controlled construction-metadata benchmarks?"]
links: [{"to": "set-level-sufficiency-gates-built-from-construction-metadata", "rel": "extends", "why": "A builds on B's set-level sufficiency gates and adds a hop-level decomposition/verification mechanism for natural text."}]
created: "2026-12-02T07:02:05Z"
date: "2026-12-02"
---
Agent synthesis

Decomposition-conditioned verification restores the accuracy that per-chunk filtering destroys in multi-hop retrieval. Per-chunk verification treats one chunk as a sufficient premise, but a multi-hop answer never has one: the paragraph carrying the answer is the one the question does not name, so entailment drops to 0.643 on HotpotQA, 0.523 on 2WikiMultihopQA and 0.560 on MuSiQue, against 0.951 on single-hop SQuAD. Seven controls rule out capacity, premise length, template, threshold, retriever, answer-matching and prompt, so the failure is structural. Set-level gates built from construction metadata pass on controlled benchmarks that mirror the gate's unit, yet still reverse on natural hallucination detection such as HaluBench, where GPT-4o reaches 0.7389 unsafe-F1 against the gate's 0.3343. The repair is compositional: decompose the question into hops and verify against each sub-question. With MuSiQue's gold decomposition, entailment on a later hop rises from 0.546, chance, to 0.840, a lift of +0.355 with a bootstrap interval of [0.331, 0.382]. An off-the-shelf Qwen2.5-7B decomposer, given the question and the top retrieved paragraph, reaches 0.637 and captures 31% of that ceiling, and decomposing without retrieval reaches only 0.533, below the original question. Iterative retrieval systems already produce such decompositions and discard them before verifying; keep them and verify per-hop. This complements the set-level gate note: gate on the full set for controlled construction-metadata evaluation, but on natural text the hop-level check is what restores signal. Target the hop, not the query, before any gate can certify an answer.

## Where it comes from

- [[notes-on-paper-page-verification-without-sufficiency-per-chunk-filtering-fails-on-multi-hop-rag|Paper page - Verification Without Sufficiency: Per-Chunk Filtering Fails on Multi-Hop RAG, and Decomposition Repairs It]]

## What this builds on

- [[set-level-sufficiency-gates-built-from-construction-metadata|Set-level sufficiency gates, built from construction metadata]]

## How it relates

- Extends [[set-level-sufficiency-gates-built-from-construction-metadata|Set-level sufficiency gates, built from construction metadata]]: A builds on B's set-level sufficiency gates and adds a hop-level decomposition/verification mechanism for natural text.

## Entities mentioned

- [[Entities/Concept/decomposition|decomposition]] (Concept)
- [[Entities/Concept/multi-hop-rag|Multi-Hop RAG]] (Concept)
- [[Entities/Method/decomposition-conditioned-verification|Decomposition-conditioned verification]] (Method)
- [[Entities/Method/per-chunk-filtering|Per-Chunk Filtering]] (Method)
- [[Entities/Method/per-chunk-verification|Per-chunk verification]] (Method)
- [[Entities/Method/set-level-gates|Set-level gates]] (Method)
- [[Entities/Tool/gpt-4o|GPT-4o]] (Tool)
- [[Entities/Tool/qwen2.5-7b|Qwen2.5-7B]] (Tool)
- [[Entities/Dataset/2wikimultihopqa|2WikiMultiHopQA]] (Dataset)
- [[Entities/Dataset/halubench|HaluBench]] (Dataset)
- [[Entities/Dataset/hotpotqa|HotpotQA]] (Dataset)
- [[Entities/Dataset/musique|MuSiQue]] (Dataset)
- [[Entities/Dataset/squad|SQuAD]] (Dataset)
- [[Entities/Metric/entailment|entailment]] (Metric)
- [[Entities/Metric/unsafe-f1|unsafe-F1]] (Metric)
