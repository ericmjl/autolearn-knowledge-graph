---
type: "evergreen"
title: "Correlated judge bias hides inside the dispersion gate"
created_at: "2026-12-27T23:10:15Z"
updated_at: "2026-12-27T23:10:15Z"
inputs: ["notes-on-care-confounder-aware-aggregation-for-reliable-llm-evaluation", "coupled-consensus-turns-disagreement-into-a-verification-signal", "nine-correlated-judges-carry-about-two-votes-of-information"]
provenance_urls: ["https://arxiv.org/abs/2603.00039", "https://arxiv.org/html/2608.10665", "https://www.alphaxiv.org/abs/2610.00972", "https://ai.info/literacy/ai-agents/verifiers-tests-critics-outcomes", "https://stackoverflow.blog/2026/11/13/your-coding-agent-shouldn-t-grade-its-own-homework/", "https://en.wikipedia.org/wiki/Oversight", "https://en.wikipedia.org/wiki/Multi-agent_system", "https://blog.langchain.dev/langgraph-multi-agent-workflows/", "https://machinelearning.apple.com/research/correlated-llm-evaluation-panels", "https://www.adaline.ai/blog/llm-as-a-judge-reliability-bias", "https://arxiv.org/html/2604.22891v4", "https://langfuse.com/resources/engineering/rag-faithfulness-evaluation", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model"]
refutation_status: "untested"
answers_questions: ["How does coupled consensus-adjusted ranking hold up when the three frozen judges share a correlated failure mode, and can a dispersion metric separate correlated bias from real disagreement?"]
---

# Correlated judge bias hides inside the dispersion gate

Agent synthesis

Correlated judge bias hides inside the dispersion gate that coupled consensus implements. The coupled-consensus approach couples three frozen judges' scores to where the other judges landed and accepts a step only when mean confidence clears 0.6 and dispersion stays below 0.1; a panel that shares a bias lands low on dispersion and clears the gate. In [[notes-on-care-confounder-aware-aggregation-for-reliable-llm-evaluation|the CARE source]], judge scores arise from a latent true-quality signal plus shared confounding factors such as verbosity, stylistic preferences, and training artifacts, and standard aggregation rules like majority vote or averaging give little gain or amplify mistakes. Confounder-aware aggregation separates quality from confounders without ground-truth labels, quantifies the systematic bias omitted by aggregation that ignores confounding latent factors, and reduces error by up to 26.8% across 12 public benchmarks spanning continuous scoring, binary classification, and pairwise preference settings.

That is the piece dispersion cannot see. According to [[nine-correlated-judges-carry-about-two-votes-of-information|the nine-correlated-judges note]], nine judges from seven families carry about two votes of information because their errors are correlated, not because the averaging rule is bad. According to [[coupled-consensus-turns-disagreement-into-a-verification-signal|the coupled-consensus note]], the dispersion metric turns disagreement into a measurable signal; shared bias produces no disagreement to measure. A unanimous panel clears the dual criterion while carrying the same systematic error that averaging hides, and treating the acceptance as earned would rest on the wrong kind of signal.

Operate the two together: keep the coupled-consensus dual criterion as the acceptance gate, remove the shared-confounder component before trusting an acceptance, and read the panel's effective vote count beside the dispersion metric (see: [[nine-correlated-judges-carry-about-two-votes-of-information|nine correlated judges carry about two votes of information]]). A unanimous panel is evidence of agreement, never of independence.

## Where it comes from

- [[notes-on-care-confounder-aware-aggregation-for-reliable-llm-evaluation|CARE: Confounder-Aware Aggregation for Reliable LLM Evaluation]]

## What this builds on

- [[coupled-consensus-turns-disagreement-into-a-verification-signal|Coupled consensus turns disagreement into a verification signal]]
- [[nine-correlated-judges-carry-about-two-votes-of-information|Nine correlated judges carry about two votes of information]]
