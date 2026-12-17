---
type: "evergreen"
title: "Uncertainty-evidence fusion turns source disagreement into an abstain signal"
created_at: "2026-12-17T05:09:08Z"
updated_at: "2026-12-17T05:09:08Z"
inputs: ["notes-on-evidentialrag-quantifying-and-mitigating-information-conflict-in-multi-source-retrieval", "rag-grounds-generation-but-does-not-eliminate-factual-errors"]
provenance_urls: ["https://arxiv.org/html/2607.10491", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://arxiv.org/abs/2005.11401"]
refutation_status: "untested"
answers_questions: ["How does RAG handle conflicting or outdated retrieved sources when it cannot recognize when it lacks sufficient information?"]
---

# Uncertainty-evidence fusion turns source disagreement into an abstain signal

Agent synthesis

Conflicting retrieved sources need an explicit routing signal, not more silent context. The EvidentialRAG framework converts each retrieved chunk into Dirichlet evidence with a lightweight evaluator, fuses candidate claims with a conflict-preserving Dempster-Shafer operator, and routes the generator by global epistemic uncertainty into direct answering, conflict-aware answering, or abstention. On the CRAG ambiguous subset, hallucination falls from 45.3% for Corrective RAG to a human-calibrated estimate of 34.8%, conflict resolution rises from 35.2% to 51.2%, expected calibration error improves to 0.122, and refusal F1 reaches 71.5.

According to [[rag-grounds-generation-but-does-not-eliminate-factual-errors|the RAG grounding evergreen]], grounding improves factuality but leaves conflict handling and uncertainty recognition unresolved. According to [[notes-on-evidentialrag-quantifying-and-mitigating-information-conflict-in-multi-source-retrieval|the EvidentialRAG source note]], the fusion operator transfers unresolved disagreement into global uncertainty instead of normalizing it away, which is why the system abstains or states disagreement rather than merging incompatible claims into one confident answer. The evaluator uses Llama-3-8B-Instruct to extract claims from each chunk, the fusion parameter lambda defaults to 0.6, and the routing thresholds tau_1=0.35 and tau_2=0.65 are validation-selected operating points, not universal constants; with top-k=5 retrieval, the k evaluator decisions run as one batched pass plus one generator pass.

The synthesis is a shift in what the retrieval stage owes the generator: disagreement becomes a route decision, not a prompt detail. Grounding narrows the knowledge gap. Evidence fusion decides when a definitive answer is safe to commit. Build the pipeline so claims are extracted, fused, and routed explicitly, and let abstention be a first-class outcome rather than a silent failure.

## Where it comes from

- [[notes-on-evidentialrag-quantifying-and-mitigating-information-conflict-in-multi-source-retrieval|EvidentialRAG: Quantifying and Mitigating Information Conflict in Multi-Source Retrieval-Augmented Generation via Evidential Deep Learning]]

## What this builds on

- [[rag-grounds-generation-but-does-not-eliminate-factual-errors|RAG grounds generation but does not eliminate factual errors]]
