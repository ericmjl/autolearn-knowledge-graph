---
type: "evergreen"
title: "Topology-weighted severity ranks hub-concentrated errors above peripheral ones"
created_at: "2026-12-14T23:14:09Z"
updated_at: "2026-12-14T23:14:09Z"
inputs: ["notes-on-tracing-the-cascade-a-topology-aware-evaluation-framework-for-scientific-agent", "token-level-reference-deltas-localize-misreads-sentence-level-judges-only-flag"]
provenance_urls: ["https://arxiv.org/html/2608.00711", "https://arxiv.org/html/2606.31033v1", "https://aws.amazon.com/blogs/machine-learning/detect-hallucinations-for-rag-based-systems/", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model"]
refutation_status: "untested"
answers_questions: ["How does token-level reference-delta detection behave for multi-turn agent trajectories where references change across turns?"]
---

# Topology-weighted severity ranks hub-concentrated errors above peripheral ones

Agent synthesis

Topology-weighted severity ranks errors that sit on highly connected concept hubs above errors on peripheral concepts, and that ordering is invisible to terminal accuracy. The mechanism comes from [[notes-on-tracing-the-cascade-a-topology-aware-evaluation-framework-for-scientific-agent|the Schema source]]: it builds a scientific concept graph from benchmark seeds and literature, then weighs each verified claim by its structural role, adding a log-scaled bonus that grows with node degree while keeping any one hub from dominating, and letting claims off the graph fall back to a baseline weight of one. An error at a hub propagates through every downstream chain that passes it; an error on a peripheral concept stays localized, so severity is a property of where a mistake lands rather than of how often it fires.

According to [[notes-on-tracing-the-cascade-a-topology-aware-evaluation-framework-for-scientific-agent|the Schema source]], roughly 67% of failures trace back to flawed domain knowledge, and Enzymatic/Catalysis alone drives nearly half of all hallucinations while the long tail contributes fewer than five cases each. Accuracy decouples from trajectory honesty: DeepSeek-V4-Flash and GPT-5.4-mini tie on Protein-domain accuracy (0.59) yet differ sharply in topology-weighted severity, HS^w 0.362 versus 0.268.

The layer from [[token-level-reference-deltas-localize-misreads-sentence-level-judges-only-flag|the token-level note]] answers a different question about the same agent output: which exact spans in an answer are ungrounded. Span-shaped labels carry that answer for a single generation, while [[notes-on-tracing-the-cascade-a-topology-aware-evaluation-framework-for-scientific-agent|the Schema source]] audits every intermediate claim across a whole trajectory, cascading evidence from gold chunks to the 1-hop neighborhood and literature retrieval, and freezing upstream state before replaying an edited step so the downstream impact is isolated to the step that caused it. Across multi-turn trajectories where references change step to step, the two layers cover different gaps: the token-level delta localizes the ungrounded span in one answer, and the graph-weighted severity quantifies what the error costs if it propagates through a chain that depends on it. Token-level detection stays fast and per-answer; topology-weighted severity stays full-trajectory but pays for graph construction and a judge pass.

Use token-level localization to find the ungrounded spans in a single answer, then report the trajectory-level topology-weighted severity alongside its terminal accuracy, so a clean final answer never hides a hub-concentrated failure.

## Where it comes from

- [[notes-on-tracing-the-cascade-a-topology-aware-evaluation-framework-for-scientific-agent|Tracing the Cascade: A Topology-Aware Evaluation Framework for Scientific Agent Hallucinations]]

## What this builds on

- [[token-level-reference-deltas-localize-misreads-sentence-level-judges-only-flag|Token-level reference deltas localize misreads sentence-level judges only flag]]
