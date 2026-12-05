---
title: "Chatbot Arena"
---

Chatbot Arena is a benchmark used to evaluate LLM judges and validate corrections and coverage; in a subset, GPT-4 almost never reached 80% agreement.

**Type:** Dataset  
**Mentioned in:** 3 notes

## Notes that mention it

- [[Evergreen Notes/costly-per-call-judges-should-escalate-only-miscalibrated-cases|Costly per-call judges should escalate only miscalibrated cases]] — "in a Chatbot Arena subset where GPT-4 almost never reached 80% agreement"
- [[Source Notes/notes-on-how-to-correctly-report-llm-as-a-judge-evaluations|Notes on: How to Correctly Report LLM-as-a-Judge Evaluations]] — "on Chatbot Arena no current judge reaches the favorable region, but Claude-Opus-4.6 approaches it"
- [[Source Notes/notes-on-llm-judge-model-frontier-small-or-decision-model-trueiq|Notes on: LLM Judge Model: Frontier, Small or Decision Model? \| TrueIQ]] — "On a Chatbot Arena subset it guaranteed over 80% agreement with almost 80% coverage using models as small as Mistral-7B."

## Relations

- used to evaluate [[Entities/Method/cascaded-selective-evaluation|Cascaded Selective Evaluation]] — "The 2024 'Trust or Escalate' paper proposed Cascaded Selective Evaluation: cheaper judges go first, stronger ones only when needed, with a statistical guarantee of agreement with human raters. On a Chatbot Arena subset it guaranteed over 80% agreement with almost 80% coverage using models as small as Mistral-7B." ([[Source Notes/notes-on-llm-judge-model-frontier-small-or-decision-model-trueiq|Notes on: LLM Judge Model: Frontier, Small or Decision Model? \| TrueIQ]])
- used to evaluate [[Entities/Tool/claude-opus-4.5|Claude-Opus-4.5]] — "on Chatbot Arena no current judge reaches the favorable region, but Claude-Opus-4.6 approaches it" ([[Source Notes/notes-on-how-to-correctly-report-llm-as-a-judge-evaluations|Notes on: How to Correctly Report LLM-as-a-Judge Evaluations]])
- used to evaluate [[Entities/Concept/corrected-estimator|corrected estimator]] — "on Chatbot Arena, the corrected estimator reduces bias toward zero for six models and improves ranking recovery." ([[Source Notes/notes-on-how-to-correctly-report-llm-as-a-judge-evaluations|Notes on: How to Correctly Report LLM-as-a-Judge Evaluations]])
- used to evaluate [[Entities/Paper/trust-or-escalate|Trust or Escalate]] — "The 2024 "Trust or Escalate" paper generalizes the pattern: cheaper judges first, stronger ones only when needed, with statistical guarantees of human agreement, in a Chatbot Arena subset where GPT-4 almost never reached 80% agreement." ([[Evergreen Notes/costly-per-call-judges-should-escalate-only-miscalibrated-cases|Costly per-call judges should escalate only miscalibrated cases]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
