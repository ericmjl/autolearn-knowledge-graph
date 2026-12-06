---
title: "Claude Opus 5.5"
---

Claude Opus 5.5 is a frontier model used as a judge/evaluator, compared with tuned evaluators and cheaper judges on accuracy, recall and cost.

**Type:** Tool  
**Mentioned in:** 5 notes

## Notes that mention it

- [[Evergreen Notes/compaction-timing-is-a-per-model-measurement-not-a-fixed-harness-trigger|Compaction timing is a per-model measurement, not a fixed harness trigger]] — "while Claude Opus 5.5 adopted the API in only 4% of tasks and trailed the harness baseline until the budget was large."
- [[Evergreen Notes/costly-per-call-judges-should-escalate-only-miscalibrated-cases|Costly per-call judges should escalate only miscalibrated cases]] — "to Claude Opus 5.5 reached 98.8% accuracy"
- [[Source Notes/notes-on-introducing-the-evaluation-engine-build-high-accuracy-evaluators-and-guardrails-fitted-to|Notes on: Introducing the Evaluation Engine: Build High-Accuracy Evaluators and Guardrails Fitted to Your Agents \| Splunk]] — "within 1.3 points of Claude Opus 5.5 at 0.884"
- [[Source Notes/notes-on-llm-judge-model-frontier-small-or-decision-model-trueiq|Notes on: LLM Judge Model: Frontier, Small or Decision Model? \| TrueIQ]] — "Hightouch sent only cases where Jev's probability sat between 30% and 90% to Claude Opus 5.5"
- [[Evergreen Notes/small-tuned-evaluators-carry-the-per-call-layer-tolerance-is-a-recall-number|Small tuned evaluators carry the per-call layer; tolerance is a re-measured recall number]] — "coming within 1.3 points of Claude Opus 5.5"

## Relations

- contrasts with [[Entities/Tool/gpt-6.1-sol|GPT-6.1 Sol]] — "GPT-6.1 Sol rose from 21% to 56% on OfficeQA Pro v2, while Claude Opus 5.5 adopted the API in only 4% of tasks" ([[Evergreen Notes/compaction-timing-is-a-per-model-measurement-not-a-fixed-harness-trigger|Compaction timing is a per-model measurement, not a fixed harness trigger]])
- measured by [[Entities/Metric/accuracy|accuracy]] — "sending only cases where Jev's probability sat between 30% and 90% to Claude Opus 5.5 reached 98.8% accuracy" ([[Evergreen Notes/costly-per-call-judges-should-escalate-only-miscalibrated-cases|Costly per-call judges should escalate only miscalibrated cases]])
- contrasts with [[Entities/Tool/eval-g1|Eval-G1]] — "Conciseness on the same 549-word rubric: Eval-G1 0.871, beating three of five frontier judges and within 1.3 points of Claude Opus 5.5 at 0.884." ([[Source Notes/notes-on-introducing-the-evaluation-engine-build-high-accuracy-evaluators-and-guardrails-fitted-to|Notes on: Introducing the Evaluation Engine: Build High-Accuracy Evaluators and Guardrails Fitted to Your Agents \| Splunk]])
- contrasts with [[Entities/Concept/tuned-evaluator|tuned evaluator]] — "On conciseness, the tuned evaluator scores 0.871, beating three of five frontier judges and coming within 1.3 points of Claude Opus 5.5." ([[Evergreen Notes/small-tuned-evaluators-carry-the-per-call-layer-tolerance-is-a-recall-number|Small tuned evaluators carry the per-call layer; tolerance is a re-measured recall number]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
