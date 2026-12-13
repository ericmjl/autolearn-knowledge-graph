---
type: "evergreen"
title: "Self-consistency flags uncertainty, not confident false beliefs"
created_at: "2026-12-13T06:16:50Z"
updated_at: "2026-12-13T06:16:50Z"
inputs: ["notes-on-hallucination-detection-nli-self-consistency", "token-level-detection-with-nli-explanation-beats-sentence-level-judging-at-production"]
provenance_urls: ["https://mbrenndoerfer.com/writing/hallucination-detection", "https://vllm.ai/blog/2025-12-14-halugate", "https://aws.amazon.com/blogs/machine-learning/detect-hallucinations-for-rag-based-systems/", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model"]
refutation_status: "untested"
answers_questions: ["How do production hallucination pipelines handle intrinsic hallucinations with no tool context to verify against?"]
---

# Self-consistency flags uncertainty, not confident false beliefs

Agent synthesis

Self-consistency flags uncertainty-driven claims and stays blind to confidently encoded false beliefs, because its only reference is the model's own sampling variance. Where tool context exists, verification cost goes only where it matters: a prompt classifier throws out non-fact-seeking queries, a token-level detector classifies answer tokens at ~125ms for 4K-token context, and a separate NLI explainer maps flagged spans to ENTAILMENT/NEUTRAL/CONTRADICTION with severity 0/2/4 rather than trusting a single pass (see: [[token-level-detection-with-nli-explanation-beats-sentence-level-judging-at-production|token-level detection with NLI explanation beats sentence-level judging at production volume]]). Where no tool context exists, the only remaining signal comes from [[notes-on-hallucination-detection-nli-self-consistency|the Brenndoerfer source]]: SelfCheckGPT-style self-consistency. That approach samples k independent passages and scores how often a claim contradicts across them, in three ways (NLI, BERTScore, or n-gram overlap), at k+1 generations for k samples, so k=10 costs 11x the generation. A model that has confidently internalized a false belief samples it consistently, and the check rates it highly reliable; systematic errors stay invisible to this signal. FActScore covers the same gap from the other side, decomposing output into atomic facts and scoring each against retrieved Wikipedia passages with an NLI model; it costs roughly 50 to 100x entailment-only scoring, and popular LLMs scored 0.3 to 0.6 FActScore on biographical text, meaning 40 to 70 percent of factual claims went unverified. The production answer is a split: cheap consistency checks at inference for every response, expensive FActScore or knowledge base verification reserved for periodic offline audits, and human review kept for high-stakes open-domain content, since automated detection there is insufficient. Route tool-grounded claims through entailment, open-ended claims through self-consistency, and let offline audits catch the systematic errors that one-pass checks cannot.

## Where it comes from

- [[notes-on-hallucination-detection-nli-self-consistency|Hallucination Detection: NLI, Self-Consistency]]

## What this builds on

- [[token-level-detection-with-nli-explanation-beats-sentence-level-judging-at-production|Token-level detection with NLI explanation beats sentence-level judging at production volume]]
