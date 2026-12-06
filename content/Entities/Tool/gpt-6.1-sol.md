---
title: "GPT-6.1 Sol"
---

GPT-6.1 Sol is a model used as an LLM judge and in model-driven compaction experiments.

**Type:** Tool  
**Also called:** GPT 6 Sol  
**Mentioned in:** 4 notes

## Notes that mention it

- [[Evergreen Notes/compaction-timing-is-a-per-model-measurement-not-a-fixed-harness-trigger|Compaction timing is a per-model measurement, not a fixed harness trigger]] — "at a 32K budget, GPT-6.1 Sol rose from 21% to 56% on OfficeQA Pro v2"
- [[Source Notes/notes-on-introducing-the-evaluation-engine-build-high-accuracy-evaluators-and-guardrails-fitted-to|Notes on: Introducing the Evaluation Engine: Build High-Accuracy Evaluators and Guardrails Fitted to Your Agents \| Splunk]] — "the best LLM judge, GPT 6 Sol, reached 0.902"
- [[Source Notes/notes-on-should-the-model-decide-when-to-compact-its-context|Notes on: Should the Model Decide When to Compact Its Context?]] — "GPT-6.1 Sol goes from 21% to 56%"
- [[Evergreen Notes/small-tuned-evaluators-carry-the-per-call-layer-tolerance-is-a-recall-number|Small tuned evaluators carry the per-call layer; tolerance is a re-measured recall number]] — "the tuned evaluator's F1 (0.847) trails GPT 6 Sol's 0.903"

## Relations

- evaluated on [[Entities/Dataset/officeqa-pro-v2|OfficeQA Pro v2]] — "at a 32K budget, GPT-6.1 Sol rose from 21% to 56% on OfficeQA Pro v2" ([[Evergreen Notes/compaction-timing-is-a-per-model-measurement-not-a-fixed-harness-trigger|Compaction timing is a per-model measurement, not a fixed harness trigger]])
- evaluated on [[Entities/Dataset/officeqa-pro-v2|OfficeQA Pro v2]] — "GPT-6.1 Sol goes from 21% to 56% at a 32K budget on OfficeQA Pro v2 (90 questions)." ([[Source Notes/notes-on-should-the-model-decide-when-to-compact-its-context|Notes on: Should the Model Decide When to Compact Its Context?]])
- contrasts with [[Entities/Tool/claude-opus-5.5|Claude Opus 5.5]] — "GPT-6.1 Sol rose from 21% to 56% on OfficeQA Pro v2, while Claude Opus 5.5 adopted the API in only 4% of tasks" ([[Evergreen Notes/compaction-timing-is-a-per-model-measurement-not-a-fixed-harness-trigger|Compaction timing is a per-model measurement, not a fixed harness trigger]])
- contrasts with [[Entities/Tool/eval-g1|Eval-G1]] — "Toxicity F1: Eval-G1 0.847 vs GPT 6 Sol 0.903" ([[Source Notes/notes-on-introducing-the-evaluation-engine-build-high-accuracy-evaluators-and-guardrails-fitted-to|Notes on: Introducing the Evaluation Engine: Build High-Accuracy Evaluators and Guardrails Fitted to Your Agents \| Splunk]])
- contrasts with [[Entities/Concept/tuned-evaluator|tuned evaluator]] — "the tuned evaluator's F1 (0.847) trails GPT 6 Sol's 0.903" ([[Evergreen Notes/small-tuned-evaluators-carry-the-per-call-layer-tolerance-is-a-recall-number|Small tuned evaluators carry the per-call layer; tolerance is a re-measured recall number]])
- improved on by [[Entities/Tool/eval-g1|Eval-G1]] — "The Eval-G1 PII evaluator caught 99.4% of leaked personal data at 0.958 F1 (precision 0.928, recall 0.994), ahead of every model tested; the best LLM judge, GPT 6 Sol, reached 0.902" ([[Source Notes/notes-on-introducing-the-evaluation-engine-build-high-accuracy-evaluators-and-guardrails-fitted-to|Notes on: Introducing the Evaluation Engine: Build High-Accuracy Evaluators and Guardrails Fitted to Your Agents \| Splunk]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
