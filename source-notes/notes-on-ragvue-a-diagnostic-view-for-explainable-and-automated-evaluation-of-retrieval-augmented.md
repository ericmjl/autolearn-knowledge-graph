---
type: "source-note"
title: "Notes on: RAGVue: A Diagnostic View for Explainable and Automated Evaluation of Retrieval-Augmented Generation"
raw: "ragvue-a-diagnostic-view-for-explainable-and-automated-evaluation-of-retrieval-augmented"
url: "https://arxiv.org/html/2601.04196"
created_at: "2026-12-25T01:02:33Z"
updated_at: "2026-12-25T01:02:33Z"
---

# Notes on: RAGVue: A Diagnostic View for Explainable and Automated Evaluation of Retrieval-Augmented Generation

- Source: [[ragvue-a-diagnostic-view-for-explainable-and-automated-evaluation-of-retrieval-augmented]]
- Link: <https://arxiv.org/html/2601.04196>

## What it says

RAGVue is a reference-free, explainable evaluation framework for RAG pipelines that decomposes behavior into retrieval relevance and coverage, answer relevance and completeness, clarity, strict claim-level faithfulness, and a cross-configuration judge-calibration score. Claims are verified against the retrieved context with exact surface-form matches for entities and temporal expressions, and each metric carries structured explanations rather than a single scalar. Two operational modes, manual and agentic, plus a Python API, CLI, and local Streamlit UI expose the framework; evaluated against RAGAS on 100 synthetic StrategyQA-derived triplets, RAGVue reports similar latency with finer failure-localization that RAGAS misses.

## Claims drawn from this source

- **RAGVue decomposes RAG evaluation into seven metrics across retrieval, answer quality, and grounding and stability.** Retrieval relevance (per-chunk scores, tau=0.7 threshold), retrieval coverage (atomic question aspects supported by at least one document), clarity, answer relevance, answer completeness (aspect-level coverage), strict faithfulness, and generic calibration; the agentic orchestrator aggregates retrieval as harmonic mean of relevance and coverage and answer quality as a weighted blend of faithfulness, relevance, completeness, and clarity.
- **Strict faithfulness verifies each atomic claim against the retrieved context with exact surface-form matches.** A single-pass LLM call decomposes the answer into minimal factual claims and labels each supported, partially hallucinated, or fully hallucinated; key entities require exact surface-form matches and temporal expressions (years, dates) require exact agreement, and unsupported or contradictory claims are labeled hallucinated. Faithfulness score = C_supported / (C_supported + C_hallucinated).
- **Generic calibration quantifies agreement across judge configurations to expose metric brittleness.** The same metric is run under several (model, temperature) configurations, scores s_1..s_k are produced, and calibration agreement = 1 - std(s_i)/mean(s_i); high values mean judges behave consistently, low values expose cross-model uncertainty, and per-judge explanations surface which configurations disagree and on what basis.
- **RAGVue evaluation runs on 100 synthetic StrategyQA-derived triplets with five answer variants each.** The dataset contains question, reference yes/no label, supporting facts, decomposition steps, and evidence titles; five synthetic answer variants per question (ideal, partial, unclear, off-topic, hallucinated) are generated to capture common RAG failure modes.
- **RAGVue adds only 3.4% per-item latency over RAGAS.** RAGAS averaged 18.26 seconds per query and RAGVue averaged 18.87 seconds over 100 queries; latency distributions are nearly identical with similar medians, inter-quartile ranges, and outliers.
- **RAGVue separates retrieval failure from generation failure where RAGAS conflates them.** RAGAS scored vague or unsupported answers near 1.0 because it only checks for direct contradictions; RAGVue scored those the same answers strict-faithfulness 0.0, completeness 0.0, retrieval coverage 0.33, and flagged retrieval as partly matched while identifying the error as generation. RAGAS retrieval metrics correlate only weakly with RAGVue's coverage and relevance.
- **RAGVue reports finer, more actionable statistics than RAGAS over the same 100 queries.** RAGAS mean faithfulness 0.52 with answer relevance 0.24 and groundedness 0.39; RAGVue reports strict faithfulness mean 0.40, retrieval coverage 0.50, retrieval relevance 0.42, answer relevance 0.37, completeness 0.12, clarity 0.70.
- **RAGVue provides manual and agentic operational modes plus a Python API, CLI, and local Streamlit UI.** Manual mode lets users choose which metrics run and how results aggregate; agentic mode is an internal orchestration agent that auto-selects metrics from the presence of context and answer, executes them in a single pass, and synthesizes structured reports. The Streamlit interface runs locally with keys and data kept on the machine; CI/export formats include a RAGAS-compatible JSON and RAGVue-ready JSONL.
