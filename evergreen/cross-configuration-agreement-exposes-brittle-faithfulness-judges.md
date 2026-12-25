---
type: "evergreen"
title: "Cross-configuration agreement exposes brittle faithfulness judges"
created_at: "2026-12-25T01:09:54Z"
updated_at: "2026-12-25T01:09:54Z"
inputs: ["notes-on-ragvue-a-diagnostic-view-for-explainable-and-automated-evaluation-of-retrieval-augmented", "claim-level-faithfulness-is-the-actionable-check-that-a-grounded-model-used-its-context"]
provenance_urls: ["https://arxiv.org/html/2601.04196", "https://langfuse.com/resources/engineering/rag-faithfulness-evaluation", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model"]
refutation_status: "untested"
answers_questions: ["How does claim-level faithfulness calibration hold up at scale — does the judge stay calibrated as models and context change?"]
---

# Cross-configuration agreement exposes brittle faithfulness judges

Agent synthesis

A judge measured under one configuration can look stable while it is brittle. In [[notes-on-ragvue-a-diagnostic-view-for-explainable-and-automated-evaluation-of-retrieval-augmented|the RAGVue source]], the same metric is run under several (model, temperature) configurations per case, and agreement is scored as 1 minus the standard deviation of the per-configuration scores divided by their mean. A robust metric stays flat across the grid; a brittle one diverges, and the per-configuration explanations name which model or temperature pulls the score.

[[claim-level-faithfulness-is-the-actionable-check-that-a-grounded-model-used-its-context|The claim-level faithfulness note]] supplies the actionable check; RAGVue supplies the stability gate for the judge that runs it. In [[claim-level-faithfulness-is-the-actionable-check-that-a-grounded-model-used-its-context|the claim-level faithfulness note]], the supported-claim share localizes whether a grounded model ignored its context, but that share is only as trustworthy as the judge that read the claims. RAGVue puts the judge's own stability next to that share: the agreement score and the per-configuration disagreements surface which configuration moved the number, so "was the judge consistent?" becomes a reported fact beside "how faithful was the answer?"

The evidence is concrete. Over 100 synthetic StrategyQA-derived triplets, RAGAS faithfulness averaged 0.52 while RAGVue's strict faithfulness averaged 0.40, with retrieval coverage 0.50, retrieval relevance 0.42, answer relevance 0.37, completeness 0.12, and clarity 0.70. The contrast is sharper in the qualitative examples: RAGAS returned high scores on vague answers whose claims the strict diagnostics marked unsupported and flagged retrieval partial. (see: [[claim-level-faithfulness-is-the-actionable-check-that-a-grounded-model-used-its-context|claim-level faithfulness turns grounding into a per-claim number]]) The gap the faithfulness note leaves open is stability across model versions and temperatures, which the claim share alone cannot see.

Run the same metric under a small (model, temperature) grid per case, record the agreement score and the per-configuration explanations beside the faithfulness headline, and treat a low agreement as a stop condition on the evaluation, not a footnote.

## Where it comes from

- [[notes-on-ragvue-a-diagnostic-view-for-explainable-and-automated-evaluation-of-retrieval-augmented|RAGVue: A Diagnostic View for Explainable and Automated Evaluation of Retrieval-Augmented Generation]]

## What this builds on

- [[claim-level-faithfulness-is-the-actionable-check-that-a-grounded-model-used-its-context|Claim-level faithfulness is the actionable check that a grounded model used its context]]
