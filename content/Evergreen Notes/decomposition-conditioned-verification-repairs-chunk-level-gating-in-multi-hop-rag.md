---
type: "evergreen"
title: "Decomposition-conditioned verification repairs chunk-level gating in multi-hop RAG"
created_at: "2026-12-02T07:02:05Z"
updated_at: "2026-12-06T09:09:56Z"
inputs: ["notes-on-paper-page-verification-without-sufficiency-per-chunk-filtering-fails-on-multi-hop-rag", "set-level-sufficiency-gates-built-from-construction-metadata", "notes-on-multi-hop-rag-when-decomposing-questions-beats-retrieving-once-groundy"]
provenance_urls: ["https://huggingface.co/papers/2608.00585", "https://arxiv.org/html/2605.03534v1", "https://en.wikipedia.org/wiki/Rag", "https://research.google/blog/deeper-insights-into-retrieval-augmented-generation-the-role-of-sufficient-context/", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model", "https://groundy.com/articles/multi-hop-rag-when-decomposing-questions-beats-retrieving-once/"]
refutation_status: "untested"
answers_questions: ["Why do set-level sufficiency gates fail on natural hallucination detection while passing on controlled construction-metadata benchmarks?", "What closes the gap between an off-the-shelf decomposer's 0.637 entailment and the gold decomposition's 0.840 in decomposition-conditioned verification?"]
links: [{"to": "set-level-sufficiency-gates-built-from-construction-metadata", "rel": "extends", "why": "A builds on B's set-level sufficiency gates and adds a hop-level decomposition/verification mechanism for natural text."}]
created: "2026-12-02T07:02:05Z"
date: "2026-12-02"
---
Agent synthesis

Decomposition-conditioned verification restores the accuracy that per-chunk filtering destroys in multi-hop retrieval. Per-chunk verification treats one chunk as a sufficient premise, but a multi-hop answer never has one: the paragraph carrying the answer is the one the question does not name, so entailment drops to 0.643 on HotpotQA, 0.523 on 2WikiMultihopQA and 0.560 on MuSiQue, against 0.951 on single-hop SQuAD. The repair is compositional: decompose the question into hops and verify against each sub-question. With MuSiQue's gold decomposition, entailment on a later hop rises from 0.546, chance, to 0.840, a lift of +0.355 with a bootstrap interval of [0.331, 0.382]. An off-the-shelf Qwen2.5-7B decomposer, given the question and the top retrieved paragraph, reaches 0.637 and captures 31% of that ceiling, and decomposing without retrieval reaches only 0.533, below the original question. Iterative retrieval systems already produce such decompositions and discard them before verifying; keep them and verify per-hop. This complements the set-level gate note: gate on the full set for controlled construction-metadata evaluation, but on natural text the hop-level check is what restores signal. Target the hop, not the query, before any gate can certify an answer.

The residual gap lives in the decomposition, not the verifier. Decomposition fails in two ways (RT-RAG): inaccurate sub-questions that fail to reflect the logical requirements of the original question, and error propagation, where an early bad step poisons every downstream retrieval and the final answer inherits the error with a veneer of rigor. Berry Mingus argues for routing decomposition by question structure: single-hop lookups go direct, comparisons go parallel with self-contained sub-questions, chained questions go sequential with answers feeding the next hop, and suspect decomposition quality falls back to direct retrieval. A shared QA cache stores intermediate answers so later questions reuse them; in a 1,000-question MuSiQue run, 23.1% of sub-questions came from cache and LLM calls dropped 12.9%, author-reported on a benchmark corpus built from shared passages. The cost is real latency, roughly doubled per-question: 2,546 ms without decomposition against 5,642 ms with in the independent local-7B ablation.

Retrieval spend cannot substitute for a good decomposition. A Recall@5 gain from 49.2 to 64.7 translates into only a small answer-accuracy gain, because multi-hop answers are short and reachable from partial evidence. Below that sufficiency threshold, cheaply recalled evidence is the better fix; above it, the remaining errors are structural, and only decomposition-conditioned verification pays. The hop-level gate stays necessary but not sufficient: it upgrades chunk-level verdicts to hop-level verdicts, but it inherits whatever the decomposer hands it, so the gate cannot rescue a garbled plan. Route by question structure, verify each sub-question against its own evidence, fall back to direct retrieval when decomposition quality looks suspect, and track per-question latency and cache hit rate before crediting decomposition with accuracy.

## Where it comes from

- [[notes-on-paper-page-verification-without-sufficiency-per-chunk-filtering-fails-on-multi-hop-rag|Paper page - Verification Without Sufficiency: Per-Chunk Filtering Fails on Multi-Hop RAG, and Decomposition Repairs It]]
- [[notes-on-multi-hop-rag-when-decomposing-questions-beats-retrieving-once-groundy|Multi-Hop RAG: When Decomposing Questions Beats Retrieving Once · Groundy]]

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
