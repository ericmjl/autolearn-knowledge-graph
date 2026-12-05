---
title: "HaluGate"
---

HaluGate is a conditional, two-stage, token-level hallucination detection pipeline for production LLM deployments, built for the vLLM Semantic Router, that reuses function-calling tool results as ground truth instead of calling another LLM as a judge.

**Type:** Tool  
**Mentioned in:** 1 note

## Notes that mention it

- [[Source Notes/notes-on-token-level-truth-real-time-hallucination-detection-for-production-llms|Notes on: Token-Level Truth: Real-Time Hallucination Detection for Production LLMs]] — "HaluGate is a conditional, two-stage, token-level hallucination detection pipeline for production LLM deployments"

## Relations

- contrasts with [[Entities/Method/llm-as-a-judge|LLM-as-a-judge]] — "LLM-as-judge has production flaws HaluGate replaces" ([[Source Notes/notes-on-token-level-truth-real-time-hallucination-detection-for-production-llms|Notes on: Token-Level Truth: Real-Time Hallucination Detection for Production LLMs]])
- improves on [[Entities/Tool/gpt-4|GPT-4]] — "GPT-4 as judge costs 2-5 seconds and $0.01-0.03 per request with low explainability, plus position bias, verbosity bias, self-preference, and inconsistency; HaluGate runs 76-162ms on CPU with high explainability." ([[Source Notes/notes-on-token-level-truth-real-time-hallucination-detection-for-production-llms|Notes on: Token-Level Truth: Real-Time Hallucination Detection for Production LLMs]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
