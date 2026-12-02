---
title: "Paper page - Verification Without Sufficiency: Per-Chunk Filtering Fails on Multi-Hop RAG, and Decomposition Repairs It"
type: "raw-source"
url: "https://huggingface.co/papers/2608.00585"
author: "Randhir Kumar"
publication: "Huggingface"
published: "2026-08-04"
archived: "2026-12-02T07:01:14Z"
created: "2026-12-02T07:01:14Z"
date: "2026-12-02"
---

> [!quote] Original source
> **Author(s):** Randhir Kumar  
> **Title:** Paper page - Verification Without Sufficiency: Per-Chunk Filtering Fails on Multi-Hop RAG, and Decomposition Repairs It  
> **Published in:** Huggingface  
> **Date:** 2026-08-04  
> **Original:** <https://huggingface.co/papers/2608.00585>
>
> This is a plain-text archive kept so the wiki's notes can be checked against the source. Images, scripts and embedded media were removed. All rights stay with the original author(s); read and cite the original at the link above.

Notes on this source: [[notes-on-paper-page-verification-without-sufficiency-per-chunk-filtering-fails-on-multi-hop-rag|Source note]]
Themes: [[Retrieval and agentic data science]]
Why it was archived: Why do set-level sufficiency gates fail on natural hallucination detection while passing on controlled construction-metadata benchmarks?

## Archived text

Verification Without Sufficiency: Per-Chunk Filtering Fails on Multi-Hop RAG, and Decomposition Repairs It

Abstract

Per-chunk verification fails for multi-hop retrieval because no single chunk is sufficient, and conditioning verification on decomposed sub-questions instead restores accuracy.

Verification for retrieval-augmented generation usually scores each retrieved chunk and drops the ones that fail. We show this cannot work for multi-hop questions, and show what does. Per-chunk scoring assumes one chunk is a sufficient premise for the answer. Multi-hop questions are built so that none is, and the paragraph carrying the answer is the one the question does not name. Entailment scoring reaches 0.643, 0.523 and 0.560 AUC on HotpotQA, 2WikiMultihopQA and MuSiQue, against 0.951 on single-hop SQuAD. Seven controls rule out model capacity, premise length, hypothesis template, decision threshold, retriever, answer-matching criterion and prompt. End to end across three datasets, three generator sizes and two prompts, per-chunk gating is significantly worse than not filtering at all in every cell, and its penalty grows with generator capability. The repair is to condition verification on the decomposed sub-question rather than the original query. Using MuSiQue's gold decomposition, entailment on a later hop rises from 0.546, which is chance, to 0.840, a paired lift of +0.355 with a bootstrap interval of [0.331, 0.382]. An off-the-shelf Qwen2.5-7B decomposer, given the question and the top retrieved paragraph, reaches 0.637 and captures 31% of that ceiling; decomposing without retrieval reaches 0.533, below the original question. Iterative retrieval systems already produce such decompositions and discard them before verifying.

Get this paper in your agent:

hf papers read 2608.00585 Don't have the latest CLI?

curl -LsSf https://hf.co/cli/install.sh | bash Models citing this paper 0

No model linking this paper

Datasets citing this paper 0

No dataset linking this paper

Spaces citing this paper 0

No Space linking this paper

Collections including this paper 0

No Collection including this paper
