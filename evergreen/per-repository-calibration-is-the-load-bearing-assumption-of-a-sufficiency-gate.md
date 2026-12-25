---
type: "evergreen"
title: "Per-repository calibration is the load-bearing assumption of a sufficiency gate"
created_at: "2026-12-25T23:10:26Z"
updated_at: "2026-12-25T23:10:26Z"
inputs: ["notes-on-gate-generation-on-retrieval-sufficiency-not-model-confidence-agentpatterns-ai", "a-calibrated-set-level-gate-trades-coverage-for-reliability"]
provenance_urls: ["https://agentpatterns.ai/context-engineering/retrieval-sufficiency-gate/", "https://www.techscience.com/cmc/online/detail/28681", "https://en.wikipedia.org/wiki/Rag", "https://research.google/blog/deeper-insights-into-retrieval-augmented-generation-the-role-of-sufficient-context/", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model", "https://www.techscience.com/cmc/v90n1/70078"]
refutation_status: "untested"
answers_questions: ["What calibration discipline and scorer choice make a sufficiency gate reliable across datasets?"]
---

# Per-repository calibration is the load-bearing assumption of a sufficiency gate

Agent synthesis

A sufficiency gate's threshold is the load-bearing assumption, and it drifts silently: a gate that stops firing looks exactly like a codebase that got easier. According to [[notes-on-gate-generation-on-retrieval-sufficiency-not-model-confidence-agentpatterns-ai|the sufficiency-gate page]], calibration is per repository and per model, the gate reads the repository (which symbols the query touches, which callers and callees appear in the retrieved chunks, and how much of that surface lacks a public analogue) rather than model-internal confidence, and the named proposal RCL pairs a call-graph-derived coverage score with a novelty score estimating how far a query depends on knowledge outside the model's prior.

The calibrated set-level gate [[a-calibrated-set-level-gate-trades-coverage-for-reliability|a calibrated set-level gate]] builds the coverage-for-reliability trade: vanilla RAG is unsupported on 26.2% and 30.8% of answers, the set-level cross-encoder reaches 17.1% unsupported at 57.2% coverage, and the generator-as-judge reaches 27.0% at 71.0% coverage with no sufficient contexts wrongly refused. In [[notes-on-gate-generation-on-retrieval-sufficiency-not-model-confidence-agentpatterns-ai|the sufficiency-gate page]], model-internal confidence (token entropy, logit margins as in TARG) cuts retrieval by 70 to 90 percent while matching EM/F1 across five QA benchmarks, and that signal is enough on public corpora. Where the model has no prior, that signal fails and a structural coverage score reads the repository instead.

The two readings compose into a calibration discipline. Sampling agreement cannot catch the failures that matter: at five samples per question, 42% of KG-RAG errors and 59% of dense-retrieval errors carried zero answer dispersion, so sampling agreement ranked none of them while evidence- and retrieval-state checks flag most of them. Accept only when answer, evidence, and retrieval checks all agree: 91.9% pooled precision against a 69.7% accept-all rate, but the strict gate certifies only 7.7% of answers as low-risk, so where a refused query goes (second retrieval, review queue, or generation) is the design decision, not the threshold. Re-calibrate per repository and per model, watch the firing rate as a calibration health signal, and treat a quiet gate as a calibration failure rather than a codebase that improved (see: [[a-calibrated-set-level-gate-trades-coverage-for-reliability|a calibrated gate trades coverage for reliability]]).

## Where it comes from

- [[notes-on-gate-generation-on-retrieval-sufficiency-not-model-confidence-agentpatterns-ai|Gate Generation on Retrieval Sufficiency, Not Model Confidence — AgentPatterns.ai]]

## What this builds on

- [[a-calibrated-set-level-gate-trades-coverage-for-reliability|A calibrated set-level gate trades coverage for reliability]]
