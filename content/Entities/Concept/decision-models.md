---
title: "Decision models"
---

Decision models are low-cost alternatives to guardrail models for safety classification and to LLM judges for automated evals.

**Type:** Concept  
**Mentioned in:** 2 notes

## Notes that mention it

- [[Source Notes/notes-on-evaling-decision-models-for-risk-and-harm-classification-evals-braintrust|Notes on: Evaling decision models for risk and harm classification - Evals - Braintrust]] — "Decision models offer a cheap, repeated alternative to guardrail models for safety classification."
- [[Source Notes/notes-on-how-to-use-decision-models-for-evals-hamel-s-blog|Notes on: How To Use Decision Models for Evals – Hamel’s Blog]] — "evaluate decision models (TypeSafe Jev, Perplexity Decider, Liquid d1/d1-ultra, Cloudflare Clef Flash, OpenAI Decisions) as low-cost alternatives"

## Relations

- contrasts with [[Entities/Concept/guardrail-models|Guardrail models]] — "Decision models offer a cheap, repeated alternative to guardrail models for safety classification." ([[Source Notes/notes-on-evaling-decision-models-for-risk-and-harm-classification-evals-braintrust|Notes on: Evaling decision models for risk and harm classification - Evals - Braintrust]])
- contrasts with [[Entities/Method/llm-as-a-judge|LLM-as-a-judge]] — "evaluate decision models (TypeSafe Jev, Perplexity Decider, Liquid d1/d1-ultra, Cloudflare Clef Flash, OpenAI Decisions) as low-cost alternatives to LLM judges" ([[Source Notes/notes-on-how-to-use-decision-models-for-evals-hamel-s-blog|Notes on: How To Use Decision Models for Evals – Hamel’s Blog]])
- contrasts with [[Entities/Tool/llms|LLMs]] — "decision models match LLMs on classification and routing but LLMs pull ahead on knowledge and reasoning tasks" ([[Source Notes/notes-on-how-to-use-decision-models-for-evals-hamel-s-blog|Notes on: How To Use Decision Models for Evals – Hamel’s Blog]])
- evaluated on [[Entities/Dataset/aegis-v2|Aegis V2]] — "Braintrust's eval of decision models for risk and harm classification compares Jev, Mammoth-1, Clef, GPT-6 Luna (Decisions and standard API), Tev1, Qwen3.5-4B configurations, and dedicated safety classifiers against human labels on Aegis V2, WildGuardTest, and XSTest." ([[Source Notes/notes-on-evaling-decision-models-for-risk-and-harm-classification-evals-braintrust|Notes on: Evaling decision models for risk and harm classification - Evals - Braintrust]])
- evaluated on [[Entities/Dataset/apartment-leasing-traces|apartment-leasing traces]] — "Hamel Husain and Antaripa Saha evaluate decision models (TypeSafe Jev, Perplexity Decider, Liquid d1/d1-ultra, Cloudflare Clef Flash, OpenAI Decisions) as low-cost alternatives to LLM judges for automated evals. Using 100 apartment-leasing traces labeled pass/fail" ([[Source Notes/notes-on-how-to-use-decision-models-for-evals-hamel-s-blog|Notes on: How To Use Decision Models for Evals – Hamel’s Blog]])
- evaluated on [[Entities/Dataset/wildguardtest|WildGuardTest]] — "Braintrust's eval of decision models for risk and harm classification compares Jev, Mammoth-1, Clef, GPT-6 Luna (Decisions and standard API), Tev1, Qwen3.5-4B configurations, and dedicated safety classifiers against human labels on Aegis V2, WildGuardTest, and XSTest." ([[Source Notes/notes-on-evaling-decision-models-for-risk-and-harm-classification-evals-braintrust|Notes on: Evaling decision models for risk and harm classification - Evals - Braintrust]])
- evaluated on [[Entities/Dataset/xstest|XSTest]] — "Braintrust's eval of decision models for risk and harm classification compares Jev, Mammoth-1, Clef, GPT-6 Luna (Decisions and standard API), Tev1, Qwen3.5-4B configurations, and dedicated safety classifiers against human labels on Aegis V2, WildGuardTest, and XSTest." ([[Source Notes/notes-on-evaling-decision-models-for-risk-and-harm-classification-evals-braintrust|Notes on: Evaling decision models for risk and harm classification - Evals - Braintrust]])
- measured by [[Entities/Metric/f1|F1]] — "evaluate decision models (TypeSafe Jev, Perplexity Decider, Liquid d1/d1-ultra, Cloudflare Clef Flash, OpenAI Decisions) as low-cost alternatives to LLM judges for automated evals. Using 100 apartment-leasing traces labeled pass/fail, they compare F1" ([[Source Notes/notes-on-how-to-use-decision-models-for-evals-hamel-s-blog|Notes on: How To Use Decision Models for Evals – Hamel’s Blog]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
