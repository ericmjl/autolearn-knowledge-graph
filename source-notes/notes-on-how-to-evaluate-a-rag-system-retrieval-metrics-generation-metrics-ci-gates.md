---
type: "source-note"
title: "Notes on: How to Evaluate a RAG System (Retrieval Metrics, Generation Metrics, CI Gates)"
raw: "how-to-evaluate-a-rag-system-retrieval-metrics-generation-metrics-ci-gates"
url: "https://changegamer.ai/articles/evaluating-rag-systems"
created_at: "2026-12-28T16:01:43Z"
updated_at: "2026-12-28T16:01:43Z"
---

# Notes on: How to Evaluate a RAG System (Retrieval Metrics, Generation Metrics, CI Gates)

- Source: [[how-to-evaluate-a-rag-system-retrieval-metrics-generation-metrics-ci-gates]]
- Link: <https://changegamer.ai/articles/evaluating-rag-systems>

## What it says

The article describes a RAG evaluation harness that keeps a pipeline changeable: a version-controlled golden set, retrieval metrics kept separate from generation metrics, LLM-as-judge screening with human acceptance, CI regression gates on every change, and a logged-query flywheel that promotes production failures into the set.

## Claims drawn from this source

- **A RAG system without evaluation cannot be safely changed; every knob moves quality in ways nobody can eyeball.** The harness converts chunking, embeddings, fusion, reranking, and prompts from acts of faith into measured engineering decisions.
- **Build a version-controlled golden set with real questions annotated with required passages and reference answers.** Cover exact-identifier lookups, paraphrases, multi-hop questions, empty-result cases, and permission-negative cases. Thirty disciplined cases outperform three thousand sloppy ones.
- **Retrieval metrics are deterministic, fast, and model-free, and belong in every PR check.** Recall@k, MRR, and nDCG score whether the needed passage ranked high enough; judges belong to the generation side only.
- **Judges inherit language-model instability and need procedural countermeasures.** Rewording shifts scores, model swaps re-base history, verbosity and position bias favor long answers, and same-family judges self-prefer; the countermeasures are human-label calibration each cycle, tracking agreement as its own metric, and routing disagreements to humans.
- **Golden sets rot through leakage, overfitting, and drift; countermeasures are a holdout rotation slice, periodic rephrasing with stable annotations, and a strict no-training-on-the-set rule.** Keep a slice never used during development and evolve additions through pull-request review.
- **The per-change loop runs in CI on every PR touching chunking, models, prompts, or retrieval parameters, rebuilding a sample index and failing the build beyond thresholds.** A scheduled full pass over production data, weekly or monthly, catches environmental drift that per-change runs cannot see.
- **Gate thresholds are reviewed configuration with history; never quietly lower a bar.** When a metric improves, tighten thoughtfully; when it regresses, revert or fix the change rather than lowering the threshold.
- **The logged-query flywheel: sample production queries, cluster by intent, promote instructive failures into the golden set.** Failures with no clicks, negative feedback, or escalations become fixtures that sharpen future decisions.
