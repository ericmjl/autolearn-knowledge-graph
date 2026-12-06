---
title: "GPT-5.6 Luna"
---

GPT-5.6 Luna is a GPT-family model used as a weaker sibling decoder and as a judge/decision model; it scores 78.1% answer-harm F2 via the standard API and is slower than GPT 6 Sol at similar cost.

**Type:** Tool  
**Also called:** GPT 6 Luna, GPT-6 Luna  
**Mentioned in:** 7 notes

## Notes that mention it

- [[Evergreen Notes/fine-tuned-decision-models-improve-request-screening-not-answer-grading|Fine-tuned decision models improve request screening, not answer grading]] — "while GPT-6 Luna standard API scores 78.1% for more than $0.90"
- [[Evergreen Notes/leak-detection-must-live-at-the-decoder-and-gateway-not-the-conversation|Leak detection must live at the decoder and gateway, not the conversation]] — "a weaker sibling (Claude Haiku 4.5, GPT-5.6 Luna, Gemini Robotics 1.6) is then coerced to transcribe the injected trace verbatim"
- [[Source Notes/notes-on-ai-security-incident-case-encrypted-reasoning-blocks-of-proprietary-llms-can-be-stolen|Notes on: AI Security Incident Case: Encrypted Reasoning Blocks of Proprietary LLMs Can Be Stolen via Cross-Model Replay - NSFOCUS]] — "GPT-5.6 Luna in the GPT family"
- [[Source Notes/notes-on-evaling-decision-models-for-risk-and-harm-classification-evals-braintrust|Notes on: Evaling decision models for risk and harm classification - Evals - Braintrust]] — "GPT-6 Luna standard API beat its Decisions API counterpart by 5.52 points on answer-harm F2"
- [[Source Notes/notes-on-how-to-use-decision-models-for-evals-hamel-s-blog|Notes on: How To Use Decision Models for Evals – Hamel’s Blog]] — "OpenAI Decisions uses GPT-6 Luna and delivered the highest F1 at the highest cost"
- [[Source Notes/notes-on-introducing-the-evaluation-engine-build-high-accuracy-evaluators-and-guardrails-fitted-to|Notes on: Introducing the Evaluation Engine: Build High-Accuracy Evaluators and Guardrails Fitted to Your Agents \| Splunk]] — "GPT 6 Luna at a similar cost but eight times slower"
- [[Evergreen Notes/shared-key-reasoning-blocks-turn-weak-siblings-into-decryption-oracles|Shared-key reasoning blocks turn weak siblings into decryption oracles]] — "Haiku 4.5, GPT-5.6 Luna, and Gemini Robotics ER-1.6 served as decoders for the Claude, GPT, and Gemini ecosystems"

## Relations

- measured by [[Entities/Metric/f2|F2]] — "Jev tops the table at 82.5% answer-harm F2 for about $0.44 per 10,000 checks, roughly $44 per million answers, while GPT-6 Luna standard API scores 78.1% for more than $0.90" ([[Evergreen Notes/fine-tuned-decision-models-improve-request-screening-not-answer-grading|Fine-tuned decision models improve request screening, not answer grading]])
- measured by [[Entities/Metric/f2|F2]] — "GPT-6 Luna standard API beat its Decisions API counterpart by 5.52 points on answer-harm F2" ([[Source Notes/notes-on-evaling-decision-models-for-risk-and-harm-classification-evals-braintrust|Notes on: Evaling decision models for risk and harm classification - Evals - Braintrust]])
- part of [[Entities/Organization/gpt-family|GPT family]] — "GPT-5.6 Luna in the GPT family" ([[Source Notes/notes-on-ai-security-incident-case-encrypted-reasoning-blocks-of-proprietary-llms-can-be-stolen|Notes on: AI Security Incident Case: Encrypted Reasoning Blocks of Proprietary LLMs Can Be Stolen via Cross-Model Replay - NSFOCUS]])
- contrasts with [[Entities/Tool/jev|Jev]] — "Jev tops the table at 82.5% answer-harm F2 for about $0.44 per 10,000 checks, roughly $44 per million answers, while GPT-6 Luna standard API scores 78.1% for more than $0.90" ([[Evergreen Notes/fine-tuned-decision-models-improve-request-screening-not-answer-grading|Fine-tuned decision models improve request screening, not answer grading]])
- improved on by [[Entities/Tool/eval-g1|Eval-G1]] — "Only GPT 6 Sol matched the tuned evaluator's accuracy on PII and toxicity, at about 16 times the cost per evaluation, and GPT 6 Luna at a similar cost but eight times slower; that makes Eval-G1 cheap enough to score up to 100% of production traffic." ([[Source Notes/notes-on-introducing-the-evaluation-engine-build-high-accuracy-evaluators-and-guardrails-fitted-to|Notes on: Introducing the Evaluation Engine: Build High-Accuracy Evaluators and Guardrails Fitted to Your Agents \| Splunk]])
- improved on by [[Entities/Tool/jev|Jev]] — "Jev scored 82.5% F2 across 1,681 WildGuardTest exchanges at an estimated $0.44 per 10,000 checks, versus GPT-6 Luna standard API at 78.1%" ([[Source Notes/notes-on-evaling-decision-models-for-risk-and-harm-classification-evals-braintrust|Notes on: Evaling decision models for risk and harm classification - Evals - Braintrust]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
