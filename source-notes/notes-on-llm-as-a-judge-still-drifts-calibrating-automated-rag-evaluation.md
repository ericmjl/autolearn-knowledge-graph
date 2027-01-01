---
type: "source-note"
title: "Notes on: LLM-as-a-Judge Still Drifts: Calibrating Automated RAG Evaluation"
raw: "llm-as-a-judge-still-drifts-calibrating-automated-rag-evaluation"
url: "https://algorithmine.com/learn/llm-judge-calibration-rag-eval"
created_at: "2027-01-01T07:01:34Z"
updated_at: "2027-01-01T07:01:34Z"
---

# Notes on: LLM-as-a-Judge Still Drifts: Calibrating Automated RAG Evaluation

- Source: [[llm-as-a-judge-still-drifts-calibrating-automated-rag-evaluation]]
- Link: <https://algorithmine.com/learn/llm-judge-calibration-rag-eval>

## What it says

A practical calibration tutorial for LLM-as-a-judge RAG evaluation. It separates variance (sampling temperature, prompt order, model version, context length) from bias (deterministic, systematic preference), names three bias families (position, verbosity, self-preference), adds two RAG-specific failure modes (noisy retrieved chunks and unanswerable queries that reward hallucination over refusal), then lays out a five-step process: build a human-labeled stratified golden set (100-300 examples, binary pass/fail plus ordinal score, inter-annotator alpha >= 0.7), measure discrimination and agreement separately, diagnose the failure pattern by query type/length/position/retrieval source, fix with explicit refusal criteria, evidence citation, task decomposition, length normalization, and order-swapping, then put the judge under version control with CI gates and monthly sampled-trace monitoring.

## Claims drawn from this source

- **Judge drift is silent and separates from variance: sampling temperature, prompt order, model version, and context length cause variance, while position/verbosity/self-preference bias is deterministic and systematic, and a judge can have zero variance yet be badly biased.** Algorithmine distinguishes variance from bias across the judge's model call, and notes stable-but-biased scores are the dangerous case because they look trustworthy.
- **Position, verbosity, and self-preference are the recurring bias families.** Position bias over-weights the top-ranked context chunk; verbosity bias rewards longer answers over terse correct ones; self-preference inflates scores when the same model family generates and grades.
- **RAG-specific drift comes from noisy retrieved chunks and unanswerable queries.** A judge reading five chunks rewards answers that sound supported by any passage, and frequently scores hallucinated answers above honest refusals, which rewards exactly the behavior to eliminate.
- **Calibration must measure discrimination and agreement separately.** Discrimination asks whether the judge ranks known-good over known-bad (>= 85% pairwise accuracy as a working floor); agreement asks whether its score matches human labels (Cohen's kappa on binary, Spearman on ordinal); they fail independently.
- **The golden set needs to be stratified, not random.** 100-300 examples covering straightforward queries, multi-hop synthesis, partial or contradictory retrieval, unanswerable queries (oversampled), and adversarial queries; binary pass/fail plus a 1-5 ordinal score, with inter-annotator alpha >= 0.7 on a 20-30 example subset.
- **The biggest fixes come from refusal criteria and evidence citation, not from a bigger judge.** Targeted fixes in typical order of payoff: explicit refusal criteria, evidence citation, task decomposition, length normalization, and order-swap averaging; re-measure after every change.
- **Drift is prevented by version control, CI gating, and monthly production sampling.** Pin the judge model version string, version the prompt, run the golden set in CI on every generation-stack/retrieval/prompt change with a tolerance gate, and sample production traces monthly to label and compare against human labels; calibration up front takes two to three days and a few hours a month after.
