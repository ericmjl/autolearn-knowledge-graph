---
type: "evergreen"
title: "Claim-level faithfulness is the actionable check that a grounded model used its context"
created_at: "2026-11-22T18:03:39Z"
updated_at: "2026-11-22T18:03:39Z"
inputs: ["notes-on-how-to-evaluate-rag-faithfulness-with-llm-as-a-judge-langfuse", "grounding-reduces-hallucination-but-cannot-eliminate-it"]
provenance_urls: ["https://langfuse.com/resources/engineering/rag-faithfulness-evaluation", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model"]
refutation_status: "untested"
answers_questions: ["How can you verify that a grounded model actually used the retrieved context rather than blending it with prior knowledge?"]
links: [{"to": "grounding-reduces-hallucination-but-cannot-eliminate-it", "rel": "extends", "why": "Note A takes the grounding note’s partial-mitigation claim and adds a new mechanism/scope: claim-level faithfulness scoring against retrieved context."}]
created: "2026-11-22T18:03:39Z"
date: "2026-11-22"
---
Agent synthesis

Claim-level faithfulness is the actionable check that a grounded model used its context. According to the linked note, grounding anchors a model in external documents and lowers hallucination, yet cannot guarantee it: the model can still misread, blend, or ignore the retrieved context. Faithfulness closes that gap by scoring the answer against the exact documents retrieved for it, not against a ground-truth answer or world knowledge. The mechanism is claim decomposition: the answer is split into atomic factual statements, an LLM judge labels each claim supported or unsupported by the retrieved context, and the share of supported claims is the score, with the unsupported-claim list localizing whether the failure is in generation (the context contained the fact and the model ignored it) or retrieval (the context never contained it).
The Langfuse evidence makes the judge concrete: claim extraction beats holistic 1-to-5 ratings, binary decisions beat graded scales, the judge must be forbidden outside knowledge explicitly, allow paraphrase, demand structured output, and pin the judge at temperature 0. Calibration against 20-50 human-labeled answers catches rubric ambiguity, which is the more common failure than a weak judge. Faithfulness runs offline as an experiment with a CI gate that fails a pull request when scores regress, and online as a managed evaluator sampling 5-10% of production traffic, alerting when the average drops and routing low-scoring traces to review. Crucially, the retrieved documents must survive past generation: if the context was thrown away, nothing can be verified against.
Read together with the grounding note, the two sources show that grounding is a partial mitigation whose failures are now measurable: hallucination persists, but faithfulness turns vague trust in the documents into a per-claim number with a where-to-fix payload. (see: grounding reduces hallucination but cannot eliminate it) Start with a claim-extraction judge on sampled traces before trusting any grounding claim, and block releases on faithfulness regression.

## Where it comes from

- [[notes-on-how-to-evaluate-rag-faithfulness-with-llm-as-a-judge-langfuse|How to evaluate RAG faithfulness with LLM-as-a-judge - Langfuse]]

## What this builds on

- [[grounding-reduces-hallucination-but-cannot-eliminate-it|Grounding reduces hallucination but cannot eliminate it]]

## How it relates

- Extends [[grounding-reduces-hallucination-but-cannot-eliminate-it|Grounding reduces hallucination but cannot eliminate it]]: Note A takes the grounding note’s partial-mitigation claim and adds a new mechanism/scope: claim-level faithfulness scoring against retrieved context.

## Referenced by

- Extended by [[agent-faithfulness-is-trace-level-the-last-turn-is-judged-against-the-whole-history|Agent faithfulness is trace-level: the last turn is judged against the whole history]]: Note A builds on Note B’s claim-level faithfulness approach and adds the agent-specific trace-level unit of evaluation.
- Extended by [[claim-level-judges-need-repeated-re-validation-not-one-time-calibration|Claim-level judges need repeated re-validation, not one-time calibration]]: Note A builds on Note B's claim-level faithfulness/calibration idea and adds a new condition: repeated re-validation and release gating on validation evidence rather than one-time calibration.
- Extended by [[faithfulness-judges-inflate-familiar-outputs-regardless-of-which-model-wrote-them|Faithfulness judges inflate familiar outputs regardless of which model wrote them]]: Note A builds on Note B by adding the perplexity/familiarity mechanism and a familiarity probe to the claim-level faithfulness check.
- Extended by [[freshness-is-a-governance-layer-that-grounding-and-faithfulness-cannot-see|Freshness is a governance layer that grounding and faithfulness cannot see]]: A explicitly takes the grounding/faithfulness framing and adds a temporal freshness layer that those checks cannot see.
- Extended by [[judge-selection-needs-discriminability-and-low-self-preference-not-reputation|Judge selection needs discriminability and low self-preference, not reputation]]: A builds on B's claim-level faithfulness mechanism by adding judge discriminability, self-preference bias, and a structured-evaluation fix.

## Entities mentioned

- [[Entities/Concept/faithfulness|faithfulness]] (Concept)
- [[Entities/Concept/grounding|grounding]] (Concept)
- [[Entities/Concept/hallucination|hallucination]] (Concept)
- [[Entities/Method/ci-gate|CI gate]] (Method)
- [[Entities/Method/claim-decomposition|claim decomposition]] (Method)
- [[Entities/Method/llm-as-a-judge|LLM-as-a-judge]] (Method)
- [[Entities/Tool/managed-evaluator|managed evaluator]] (Tool)
- [[Entities/Metric/share-of-supported-claims|share of supported claims]] (Metric)
- [[Entities/Paper/how-to-evaluate-rag-faithfulness-with-llm-as-a-judge---langfuse|How to evaluate RAG faithfulness with LLM-as-a-judge - Langfuse]] (Paper)
- [[Entities/Organization/langfuse|Langfuse]] (Organization)
