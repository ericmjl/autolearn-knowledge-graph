---
title: "Eval-G1"
---

Eval-G1 is a purpose-built small language model used for evaluations and guardrails, scoring and protecting production traffic at a fraction of frontier-judge cost.

**Type:** Tool  
**Mentioned in:** 5 notes

## Notes that mention it

- [[Source Notes/notes-on-agent-observability-splunk-ca1da2|Notes on: Agent Observability \| Splunk]] — "Evaluations and guardrails run on purpose-built small language models called Eval-G1 instead of frontier models, which makes it economically viable to score and protect 100% of production traffic rather than a small sample."
- [[Source Notes/notes-on-agent-observability-splunk|Notes on: Agent Observability \| Splunk]] — "Eval-G1, a purpose-built small language model, scores and protects traffic"
- [[Source Notes/notes-on-introducing-the-evaluation-engine-build-high-accuracy-evaluators-and-guardrails-fitted-to|Notes on: Introducing the Evaluation Engine: Build High-Accuracy Evaluators and Guardrails Fitted to Your Agents \| Splunk]] — "Its Eval-G1 models are small tuned adapters predicting one token per verdict, built from a team's traces and expert labels in an afternoon"
- [[Evergreen Notes/purpose-built-small-evaluators-make-product-specific-evals-run-on-every-transaction|Purpose-built small evaluators make product-specific evals run on every transaction]] — "with purpose-built Eval-G1 small models at a fraction of frontier-judge cost"
- [[Evergreen Notes/small-tuned-evaluators-carry-the-per-call-layer-tolerance-is-a-recall-number|Small tuned evaluators carry the per-call layer; tolerance is a re-measured recall number]] — "Splunk's Evaluation Engine tunes Eval-G1 models"

## Relations

- contrasts with [[Entities/Tool/claude-opus-5.5|Claude Opus 5.5]] — "Conciseness on the same 549-word rubric: Eval-G1 0.871, beating three of five frontier judges and within 1.3 points of Claude Opus 5.5 at 0.884." ([[Source Notes/notes-on-introducing-the-evaluation-engine-build-high-accuracy-evaluators-and-guardrails-fitted-to|Notes on: Introducing the Evaluation Engine: Build High-Accuracy Evaluators and Guardrails Fitted to Your Agents \| Splunk]])
- contrasts with [[Entities/Tool/frontier-models|frontier models]] — "Evaluations and guardrails run on purpose-built small language models called Eval-G1 instead of frontier models, which makes it economically viable to score and protect 100% of production traffic rather than a small sample." ([[Source Notes/notes-on-agent-observability-splunk-ca1da2|Notes on: Agent Observability \| Splunk]])
- contrasts with [[Entities/Tool/gpt-6.1-sol|GPT-6.1 Sol]] — "Toxicity F1: Eval-G1 0.847 vs GPT 6 Sol 0.903" ([[Source Notes/notes-on-introducing-the-evaluation-engine-build-high-accuracy-evaluators-and-guardrails-fitted-to|Notes on: Introducing the Evaluation Engine: Build High-Accuracy Evaluators and Guardrails Fitted to Your Agents \| Splunk]])
- improves on [[Entities/Tool/frontier-judge|Frontier judge]] — "Eval-G1, a purpose-built small language model, scores and protects traffic at a fraction of the cost of a frontier judge" ([[Source Notes/notes-on-agent-observability-splunk|Notes on: Agent Observability \| Splunk]])
- improves on [[Entities/Metric/frontier-judge-cost|frontier-judge cost]] — "with purpose-built Eval-G1 small models at a fraction of frontier-judge cost" ([[Evergreen Notes/purpose-built-small-evaluators-make-product-specific-evals-run-on-every-transaction|Purpose-built small evaluators make product-specific evals run on every transaction]])
- improves on [[Entities/Tool/gpt-5.6-luna|GPT-5.6 Luna]] — "Only GPT 6 Sol matched the tuned evaluator's accuracy on PII and toxicity, at about 16 times the cost per evaluation, and GPT 6 Luna at a similar cost but eight times slower; that makes Eval-G1 cheap enough to score up to 100% of production traffic." ([[Source Notes/notes-on-introducing-the-evaluation-engine-build-high-accuracy-evaluators-and-guardrails-fitted-to|Notes on: Introducing the Evaluation Engine: Build High-Accuracy Evaluators and Guardrails Fitted to Your Agents \| Splunk]])
- improves on [[Entities/Tool/gpt-6.1-sol|GPT-6.1 Sol]] — "The Eval-G1 PII evaluator caught 99.4% of leaked personal data at 0.958 F1 (precision 0.928, recall 0.994), ahead of every model tested; the best LLM judge, GPT 6 Sol, reached 0.902" ([[Source Notes/notes-on-introducing-the-evaluation-engine-build-high-accuracy-evaluators-and-guardrails-fitted-to|Notes on: Introducing the Evaluation Engine: Build High-Accuracy Evaluators and Guardrails Fitted to Your Agents \| Splunk]])
- measured by [[Entities/Metric/conciseness|conciseness]] — "Conciseness on the same 549-word rubric: Eval-G1 0.871, beating three of five frontier judges and within 1.3 points of Claude Opus 5.5 at 0.884." ([[Source Notes/notes-on-introducing-the-evaluation-engine-build-high-accuracy-evaluators-and-guardrails-fitted-to|Notes on: Introducing the Evaluation Engine: Build High-Accuracy Evaluators and Guardrails Fitted to Your Agents \| Splunk]])
- measured by [[Entities/Metric/f1|F1]] — "The Eval-G1 PII evaluator caught 99.4% of leaked personal data at 0.958 F1" ([[Source Notes/notes-on-introducing-the-evaluation-engine-build-high-accuracy-evaluators-and-guardrails-fitted-to|Notes on: Introducing the Evaluation Engine: Build High-Accuracy Evaluators and Guardrails Fitted to Your Agents \| Splunk]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
