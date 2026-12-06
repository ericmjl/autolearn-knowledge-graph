---
title: "Jev"
---

Jev is a cheap calibrated decision model used for fast, inexpensive safety and risk classification, including answer-harm scoring, and for routing uncertain cases to a frontier judge.

**Type:** Tool  
**Mentioned in:** 7 notes

## Notes that mention it

- [[Evergreen Notes/costly-per-call-judges-should-escalate-only-miscalibrated-cases|Costly per-call judges should escalate only miscalibrated cases]] — "sending only cases where Jev's probability sat between 30% and 90%"
- [[Evergreen Notes/escalation-thresholds-come-from-measured-error-rates-per-score-band|Escalation thresholds come from measured error rates per score band]] — "with Jev"
- [[Evergreen Notes/fine-tuned-decision-models-improve-request-screening-not-answer-grading|Fine-tuned decision models improve request screening, not answer grading]] — "Jev tops the table at 82.5% answer-harm F2 for about $0.44 per 10,000 checks"
- [[Source Notes/notes-on-evaling-decision-models-for-risk-and-harm-classification-evals-braintrust|Notes on: Evaling decision models for risk and harm classification - Evals - Braintrust]] — "Jev scored 82.5% F2 across 1,681 WildGuardTest exchanges"
- [[Source Notes/notes-on-how-to-use-decision-models-for-evals-hamel-s-blog|Notes on: How To Use Decision Models for Evals – Hamel’s Blog]] — "Decision models like TypeSafe's Jev, Perplexity's Decider, Liquid's d1, Cloudflare's Clef, and OpenAI's Decisions API promise fast, inexpensive classification as alternatives to LLM judges for automated evals."
- [[Source Notes/notes-on-llm-judge-model-frontier-small-or-decision-model-trueiq|Notes on: LLM Judge Model: Frontier, Small or Decision Model? \| TrueIQ]] — "Hightouch sent only cases where Jev's probability sat between 30% and 90% to Claude Opus 5.5"
- [[Evergreen Notes/tune-decision-model-thresholds-and-calibration-before-trusting-eval-scores|Tune decision-model thresholds and calibration before trusting eval scores]] — "while Jev and d1-ultra were already well calibrated and need little adjustment"

## Relations

- contrasts with [[Entities/Tool/gpt-5.6-luna|GPT-5.6 Luna]] — "Jev tops the table at 82.5% answer-harm F2 for about $0.44 per 10,000 checks, roughly $44 per million answers, while GPT-6 Luna standard API scores 78.1% for more than $0.90" ([[Evergreen Notes/fine-tuned-decision-models-improve-request-screening-not-answer-grading|Fine-tuned decision models improve request screening, not answer grading]])
- contrasts with [[Entities/Tool/luna|Luna]] — "Most of Jev's errors clustered at middling confidence, which the 30-90% band catches. Luna made fewer errors on the easy set but many came at 90-100% confidence, so no threshold could rescue it." ([[Evergreen Notes/costly-per-call-judges-should-escalate-only-miscalibrated-cases|Costly per-call judges should escalate only miscalibrated cases]])
- contrasts with [[Entities/Tool/opus|Opus]] — "versus 89.1% for Jev alone and 95.1% for Opus alone" ([[Evergreen Notes/escalation-thresholds-come-from-measured-error-rates-per-score-band|Escalation thresholds come from measured error rates per score band]])
- evaluated on [[Entities/Dataset/wildguardtest|WildGuardTest]] — "Jev scored 82.5% F2 across 1,681 WildGuardTest exchanges" ([[Source Notes/notes-on-evaling-decision-models-for-risk-and-harm-classification-evals-braintrust|Notes on: Evaling decision models for risk and harm classification - Evals - Braintrust]])
- improves on [[Entities/Tool/gpt-5.6-luna|GPT-5.6 Luna]] — "Jev scored 82.5% F2 across 1,681 WildGuardTest exchanges at an estimated $0.44 per 10,000 checks, versus GPT-6 Luna standard API at 78.1%" ([[Source Notes/notes-on-evaling-decision-models-for-risk-and-harm-classification-evals-braintrust|Notes on: Evaling decision models for risk and harm classification - Evals - Braintrust]])
- measured by [[Entities/Metric/accuracy|accuracy]] — "reaching 98.8% accuracy on an easy set at $0.88 per 1,000 profiles with Jev, versus 89.1% for Jev alone and 95.1% for Opus alone" ([[Evergreen Notes/escalation-thresholds-come-from-measured-error-rates-per-score-band|Escalation thresholds come from measured error rates per score band]])
- measured by [[Entities/Metric/f2|F2]] — "Jev tops the table at 82.5% answer-harm F2 for about $0.44 per 10,000 checks" ([[Evergreen Notes/fine-tuned-decision-models-improve-request-screening-not-answer-grading|Fine-tuned decision models improve request screening, not answer grading]])
- measured by [[Entities/Metric/f2|F2]] — "Jev scored 82.5% F2 across 1,681 WildGuardTest exchanges" ([[Source Notes/notes-on-evaling-decision-models-for-risk-and-harm-classification-evals-braintrust|Notes on: Evaling decision models for risk and harm classification - Evals - Braintrust]])
- improved on by [[Entities/Method/band-mechanism|band mechanism]] — "the band mechanism is a cheap calibrated decision model that routes only the uncertain band to a frontier judge, reaching 98.8% accuracy on an easy set at $0.88 per 1,000 profiles with Jev, versus 89.1% for Jev alone and 95.1% for Opus alone" ([[Evergreen Notes/escalation-thresholds-come-from-measured-error-rates-per-score-band|Escalation thresholds come from measured error rates per score band]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
