---
type: "evergreen"
title: "Position debiasing and human-anchored calibration turn multi-judge panels into measurements"
created_at: "2026-12-23T22:11:52Z"
updated_at: "2026-12-23T22:11:52Z"
inputs: ["notes-on-dial-position-debiased-llm-judges-with-adaptive-human-preference-calibration", "self-and-other-labels-not-output-quality-drive-llm-judge-bias"]
provenance_urls: ["https://arxiv.org/html/2609.31215", "https://aclanthology.org/2026.findings-emnlp.1571/", "https://aws.amazon.com/blogs/machine-learning/detect-hallucinations-for-rag-based-systems/", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model"]
refutation_status: "untested"
answers_questions: ["How do researchers detect when an LLM judge's score reflects authorship bias rather than output quality, and what controls actually work?"]
---

# Position debiasing and human-anchored calibration turn multi-judge panels into measurements

Agent synthesis

A judge's verdict is a measurement only after its presentation channels are neutralized: display order, authorship labels, and one-shot scoring. Position debiasing recovers the latent preference behind a judge's verdict, and human-anchored calibration ties the recovered structure to a held-out human ranking.

According to [[notes-on-dial-position-debiased-llm-judges-with-adaptive-human-preference-calibration|the DIAL note]], order effects are identified per judge through a graph-cycle criterion, then the position-debiased scores are decomposed into a consensus direction, judge loadings on it, and a rank-r disagreement subspace. Human estimation then collapses from N-1 free coordinates to d calibration coordinates, and the LLM-human weight is tuned by GACV so the fit adapts toward human evidence when the learned LLM representation is imperfect.

According to [[self-and-other-labels-not-output-quality-drive-llm-judge-bias|the self-and-other-labels evergreen]], authorship labels, not output quality, shift judge scores bidirectionally, and the bias is invisible under blind evaluation. Display order is the same class of nuisance in a different channel. Strip the authorship signal, neutralize the display order, and calibrate against a held-out human ranking, or the score is a ritual, not a measurement.

On 21 judges queried in both display orders, over 410K judgments across Chatbot Arena, MT-Bench, and PandaLM, the adaptive estimator reached strong held-out ranking agreement at small human budgets where the unrestricted human-only fit was not finite in every split, while order-agnostic pooling deteriorated. Keep the Q&A call and the judge call distinct, debias the order, and never let a one-shot judge score gate a decision; measure the judge against human labels before it gates anything (see: [[self-and-other-labels-not-output-quality-drive-llm-judge-bias|self- and other-labels, not output quality, drive LLM judge bias]]).

## Where it comes from

- [[notes-on-dial-position-debiased-llm-judges-with-adaptive-human-preference-calibration|DIAL: Position-Debiased LLM Judges with Adaptive Human Preference Calibration]]

## What this builds on

- [[self-and-other-labels-not-output-quality-drive-llm-judge-bias|Self- and other-labels, not output quality, drive LLM judge bias]]
