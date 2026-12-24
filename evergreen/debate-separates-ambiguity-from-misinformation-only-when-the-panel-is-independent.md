---
type: "evergreen"
title: "Debate separates ambiguity from misinformation only when the panel is independent"
created_at: "2026-12-24T11:17:19Z"
updated_at: "2026-12-24T11:17:19Z"
inputs: ["notes-on-multi-agent-llm-failure-modes-and-how-to-contain-error-propagation-latenteval", "multi-agent-debate-separates-ambiguity-from-misinformation-in-rag"]
provenance_urls: ["https://latenteval.ai/research/multi-agent-failure-modes", "https://www.alphaxiv.org/abs/2504.13079", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://arxiv.org/abs/2005.11401"]
refutation_status: "untested"
answers_questions: ["How does multi-agent debate (MADAM-RAG) separate legitimate ambiguity from misinformation in RAG, and what happens when debate rounds disagree with the evidence?"]
---

# Debate separates ambiguity from misinformation only when the panel is independent

Agent synthesis

Debate only separates ambiguity from misinformation when the panel is genuinely independent, and no round count fixes a panel that is not. The MADAM-RAG recipe in [[multi-agent-debate-separates-ambiguity-from-misinformation-in-rag|the MADAM-RAG note]] builds the structure to try: one independent agent per retrieved document, a shuffled aggregator to strip position bias, and multi-round debate until the aggregator can collate valid answers for ambiguous queries while discarding misinformation. That mechanism assumes independence; the condition is explicit in [[notes-on-multi-agent-llm-failure-modes-and-how-to-contain-error-propagation-latenteval|the LatentEval source]]: three agents seeded from the same context and prompt give one opinion sampled three times, so a majority vote over correlated samples reports agreement, not correctness.

The distinction matters most when the debate rounds disagree with the evidence. A correlated panel ratifies a shared error and returns it as consensus, and the transcript cannot tell that result from a correct one. The propagation map comes from [[notes-on-multi-agent-llm-failure-modes-and-how-to-contain-error-propagation-latenteval|the LatentEval source]]: system-design and specification faults and inter-agent misalignment spread across hops and need containment at the source, while verification failures escape at the exit and need a gate, and a hub-and-spoke chain compounds while a shared-state blackboard inherits one poisoned write globally. A twenty-hop workflow at 95% per-step reliability succeeds only about one time in three, and that arithmetic is why containment reshapes the reliability curve while per-step hardening only shifts it.

The synthesis is that the debate claim holds, but only inside a containment envelope: independence gives the panel separation, containment bounds how far a fault travels, and rounds alone cannot substitute for either. The worked numbers in [[notes-on-multi-agent-llm-failure-modes-and-how-to-contain-error-propagation-latenteval|the LatentEval source]] put it on a scale: at 80% of injected faults quarantined at the first hop the containment rate is 80% and the mean propagation depth is 1.25 hops, and the same discipline keeps the MADAM-RAG gain honest, since the RAMDocs benchmark still leaves Llama3.3-70B-Instruct at 32.60 exact match against MADAM-RAG's 34.40 and a 57.70 FaithEval ceiling.

Size an agent panel for independence rather than agent count: give debating agents distinct evidence or context, gate the output behind an independent verifier the producing agents cannot overrule, and measure propagation radius and containment rate with fault injection instead of trusting a round count.

## Where it comes from

- [[notes-on-multi-agent-llm-failure-modes-and-how-to-contain-error-propagation-latenteval|Multi-agent LLM failure modes, and how to contain error propagation | LatentEval]]

## What this builds on

- [[multi-agent-debate-separates-ambiguity-from-misinformation-in-rag|Multi-agent debate separates ambiguity from misinformation in RAG]]
