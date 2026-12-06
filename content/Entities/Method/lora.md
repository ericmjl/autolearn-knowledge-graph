---
title: "LoRA"
---

LoRA is a fine-tuning method used to adapt models, including small LoRA fine-tunes, a shared adapter trained across many fine-tuned model organisms, and adapters on classifiers.

**Type:** Method  
**Mentioned in:** 4 notes

## Notes that mention it

- [[Evergreen Notes/fine-tuned-decision-models-improve-request-screening-not-answer-grading|Fine-tuned decision models improve request screening, not answer grading]] — "small LoRA fine-tunes move one without moving the other"
- [[Source Notes/notes-on-introspection-adapters-training-llms-to-report-their-learned-behaviors|Notes on: Introspection Adapters: Training LLMs to Report Their Learned Behaviors]] — "a single shared LoRA adapter trained across many deliberately fine-tuned model organisms"
- [[Source Notes/notes-on-token-level-truth-real-time-hallucination-detection-for-production-llms|Notes on: Token-Level Truth: Real-Time Hallucination Detection for Production LLMs]] — "HaluGate Sentinel is a ModernBERT-base + LoRA adapter"
- [[Evergreen Notes/self-report-training-generalizes-to-learned-behaviors-but-hallucinates-and-plateaus-out|Self-report training generalizes to learned behaviors but hallucinates and plateaus out of distribution]] — "a single shared LoRA trained across many deliberately fine-tuned model organisms"

## Relations

- measured by [[Entities/Metric/accuracy|accuracy]] — "a rank-1 LoRA moves accuracy from under 10% at baseline to 50-77% depending on scale" ([[Evergreen Notes/self-report-training-generalizes-to-learned-behaviors-but-hallucinates-and-plateaus-out|Self-report training generalizes to learned behaviors but hallucinates and plateaus out of distribution]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
