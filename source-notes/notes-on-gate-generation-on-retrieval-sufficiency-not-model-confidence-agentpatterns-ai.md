---
type: "source-note"
title: "Notes on: Gate Generation on Retrieval Sufficiency, Not Model Confidence — AgentPatterns.ai"
raw: "gate-generation-on-retrieval-sufficiency-not-model-confidence-agentpatterns-ai"
url: "https://agentpatterns.ai/context-engineering/retrieval-sufficiency-gate/"
created_at: "2026-12-25T23:02:25Z"
updated_at: "2026-12-25T23:02:25Z"
---

# Notes on: Gate Generation on Retrieval Sufficiency, Not Model Confidence — AgentPatterns.ai

- Source: [[gate-generation-on-retrieval-sufficiency-not-model-confidence-agentpatterns-ai]]
- Link: <https://agentpatterns.ai/context-engineering/retrieval-sufficiency-gate/>

## What it says

The page argues that a retrieval sufficiency gate should gate generation on whether the retrieved context structurally covers the query, not on model-internal confidence. Where a model has no prior on a private surface, confidence is uninformative and the gate must read the repository (call graphs, symbol coverage, novelty). The named proposal RCL pairs a call-graph-derived coverage score with a novelty score, but the page is explicit that RCL is a design, not a measured result. It also lays out the conditions where the gate earns its cost, the cases where it backfires, and the key takeaways for deciding when and how to gate.

## Claims drawn from this source

- **A sufficiency gate fires below a calibrated threshold.** Where a structural gate earns its cost, the gate fires below a calibrated threshold; calibration is per repository and per model, and a gate that has stopped firing looks exactly like a codebase that got easier.
- **Calibration is per repository and per model.** Thresholds drift silently; the gate must be re-calibrated per repository and per model, and silencing the gate is indistinguishable from the codebase getting easier.
- **Model confidence and structural coverage answer different questions.** Model-internal uncertainty (token entropy, logit margins as in TARG) and structural coverage (which symbols the query touches and how much of that surface has a public analogue) fail on different queries; only structural coverage works where the model has no prior.
- **Models do not abstain when context is insufficient.** Joren et al. stratified RAG errors by context sufficiency and found Gemini 1.5 Pro, GPT-4o, and Claude 3.5 excel at sufficient context but often output incorrect answers instead of abstaining when context is not sufficient (arxiv 2411.06037v3).
- **Structural checks catch zero-dispersion errors that sampling cannot.** Julka measured the blind spot separating the answer surface, the retrieved evidence, and the retrieval state. At five samples per question, 42% of KG-RAG errors and 59% of dense-retrieval errors carried zero answer dispersion, so sampling agreement ranked none of them, while evidence- and retrieval-state checks flag most of them (arxiv 2606.22728v1).
- **The strictest agreement-based gate certifies only a small fraction as low-risk.** Accepting an answer only when the answer, evidence, and retrieval checks all agree reached 91.9% pooled precision against a 69.7% accept-all rate, but it certifies only 7.7% of answers as low-risk (arxiv 2606.22728v1).
- **Thin retrieval is not where most failures live.** In ReCUBE's full-context setting, GPT-5 reached only 37.57% strict pass rate (arxiv 2603.25770v1); a gate that catches only insufficient context leaves the larger share untouched.
- **A compiler is a sufficiency oracle that needs no calibration.** A fast type-checker answers 'did you call an API that does not exist' exactly after generation, with no threshold to calibrate and no graph to keep current; reach for the gate when the failure is silent, not when a type error would have caught it.
