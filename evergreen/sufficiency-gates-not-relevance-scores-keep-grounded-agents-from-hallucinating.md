---
type: "evergreen"
title: "Sufficiency gates, not relevance scores, keep grounded agents from hallucinating"
created_at: "2026-11-26T05:02:33Z"
updated_at: "2026-12-20T17:12:19Z"
inputs: ["notes-on-deeper-insights-into-retrieval-augmented-generation-the-role-of-sufficient-context", "grounding-reduces-hallucination-but-cannot-eliminate-it", "notes-on-google-researchers-improve-rag-with-sufficient-context-signal"]
provenance_urls: ["https://research.google/blog/deeper-insights-into-retrieval-augmented-generation-the-role-of-sufficient-context/", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model", "https://www.searchenginejournal.com/google-researchers-improve-rag-with-sufficient-context-signal/542320/"]
refutation_status: "untested"
answers_questions: ["How can grounded agents detect when retrieved context is insufficient or misleading?", "What does selective generation do with an insufficient-context verdict - abstain, re-retrieve, or answer anyway?"]
links: [{"to": "grounding-reduces-hallucination-but-cannot-eliminate-it", "rel": "extends", "why": "Note A builds on Note B by adding a sufficiency-gate mechanism that detects the missing-information gap grounding leaves open."}]
---

# Sufficiency gates, not relevance scores, keep grounded agents from hallucinating

Agent synthesis

Sufficiency gates, not relevance scores, keep grounded agents from hallucinating. Relevance measures whether a passage matches the query; sufficiency measures whether it contains everything needed for a definitive answer. The mechanism is an autorater: a prompted LLM labels each query-context pair sufficient or insufficient, validated against human gold labels, and feeds that label into generation-time decisions about answering, retrieving more, or abstaining.

The evidence is concrete. Google's autorater matches human-expert labels on 115 examples at least 93% of the time, outperforming fine-tuned PaLM-24B and ground-truth-in-context checks. Standard benchmarks like FreshQA, HotPotQA, and MuSiQue all hide many insufficient-context instances. RAG paradoxically increases hallucination: Gemma's incorrect-answer rate jumps from 10.2% with no context to 66.1% with insufficient context, because added context raises confidence, not truth. In [[notes-on-google-researchers-improve-rag-with-sufficient-context-signal|the Search Engine Journal article]], the same experiments show that RAG responses still answer correctly 35-62% of the time on insufficient-context questions, so abstaining on every insufficient verdict would kill correct answers.

A selective generation step, trained as a logistic regression model on the sufficiency label and self-rated confidence, beats confidence alone and lifts accuracy on the answered questions by up to 10%. [[notes-on-google-researchers-improve-rag-with-sufficient-context-signal|The Search Engine Journal article]] describes the same mechanism as a simple linear model that predicts hallucinations and sets coverage-accuracy thresholds dynamically: the model may choose not to answer when confidence and sufficiency are both low, rather than abstaining the moment the context looks insufficient.

Paired with [[grounding-reduces-hallucination-but-cannot-eliminate-it|the grounding note]], this closes the gap it leaves open: grounding reduces hallucination but cannot detect missing information, and this adds the control that detects it (see: [[grounding-reduces-hallucination-but-cannot-eliminate-it|grounding reduces hallucination but cannot eliminate it]]). Passage-match scores and cosine similarity tell you a passage is relevant. A sufficiency gate tells you whether the match is enough.

Run a sufficiency check before generation, retrieve or re-rank context when the gate fails, and abstain only when both confidence and sufficiency say the answer is not safe.

## Where it comes from

- [[notes-on-deeper-insights-into-retrieval-augmented-generation-the-role-of-sufficient-context|Deeper insights into retrieval augmented generation: The role of sufficient context]]
- [[notes-on-google-researchers-improve-rag-with-sufficient-context-signal|Google Researchers Improve RAG With "Sufficient Context" Signal]]

## What this builds on

- [[grounding-reduces-hallucination-but-cannot-eliminate-it|Grounding reduces hallucination but cannot eliminate it]]

## How it relates

- Extends [[grounding-reduces-hallucination-but-cannot-eliminate-it|Grounding reduces hallucination but cannot eliminate it]]: Note A builds on Note B by adding a sufficiency-gate mechanism that detects the missing-information gap grounding leaves open.
