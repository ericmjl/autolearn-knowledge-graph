---
title: "recall"
---

Recall is a metric used to score how much of the relevant cases are caught; it is used for judges, detectors, compaction, localization, and probes, often traded against precision.

**Type:** Metric  
**Mentioned in:** 11 notes

## Notes that mention it

- [[Evergreen Notes/judges-need-recalibration-when-their-model-prompt-or-product-changes|Judges need recalibration when their model, prompt, or product changes]] — "refining the criteria lifted it to 96% accuracy and 92% recall"
- [[Source Notes/notes-on-detect-hallucinations-for-rag-based-systems-amazon-web-services|Notes on: Detect hallucinations for RAG-based systems \| Amazon Web Services]] — "It scored 0.76 accuracy and 0.90 recall at N+1 LLM calls."
- [[Source Notes/notes-on-effective-context-engineering-for-ai-agents|Notes on: Effective context engineering for AI agents]] — "Compaction should maximize recall, then precision."
- [[Source Notes/notes-on-hackbench-detecting-and-localizing-reward-hacking-in-autoresearch-agents|Notes on: HackBench: Detecting and Localizing Reward Hacking in Autoresearch Agents]] — "GPT-5.6 Sol attains the second-highest recall at 68.55 but over-flags, with a precision of only 54.84."
- [[Source Notes/notes-on-how-to-build-agent-evals-from-traces|Notes on: How to build agent evals from traces]] — "calibrates LLM judges against human-labeled reference sets with precision, recall, and coverage"
- [[Source Notes/notes-on-how-we-detect-frontier-model-misalignment|Notes on: How we detect frontier model misalignment]] — "Layer 0 uses lightweight activation probes tuned for high recall"
- [[Source Notes/notes-on-introducing-the-evaluation-engine-build-high-accuracy-evaluators-and-guardrails-fitted-to|Notes on: Introducing the Evaluation Engine: Build High-Accuracy Evaluators and Guardrails Fitted to Your Agents \| Splunk]] — "Gemini 3.8 Flash recall 0.593"
- [[Source Notes/notes-on-llm-judge-groundedness-evaluation-calibration-protocol|Notes on: LLM Judge Groundedness Evaluation Calibration Protocol]] — "its paired same-model recall effect was -0.5 percentage points"
- [[Source Notes/notes-on-verifying-the-verifiers-towards-autonomous-policy-evaluation|Notes on: Verifying the Verifiers: Towards Autonomous Policy Evaluation]] — "Detection recall climbed from 12-14% in July 2024 to 99% in July 2026."
- [[Evergreen Notes/sentence-level-judgments-detect-when-grounded-agents-misread-context|Sentence-level judgments detect when grounded agents misread context]] — "the BERT stochastic checker scored 0.76 accuracy and 0.90 recall at N+1 calls"
- [[Evergreen Notes/small-tuned-evaluators-carry-the-per-call-layer-tolerance-is-a-recall-number|Small tuned evaluators carry the per-call layer; tolerance is a re-measured recall number]] — "On PII, recall is 0.994"

## Relations

- contrasts with [[Entities/Concept/per-error-outcomes|per-error outcomes]] — "Aggregate recall differs by only 0-4 percentage points across two identical runs, yet mid-ranked models flip up to 28% of per-error outcomes" ([[Source Notes/notes-on-verifying-the-verifiers-towards-autonomous-policy-evaluation|Notes on: Verifying the Verifiers: Towards Autonomous Policy Evaluation]])
- contrasts with [[Entities/Concept/confidence|confidence]] — "Confidence is miscalibrated and does not order with recall." ([[Source Notes/notes-on-verifying-the-verifiers-towards-autonomous-policy-evaluation|Notes on: Verifying the Verifiers: Towards Autonomous Policy Evaluation]])
- measures [[Entities/Method/bert-stochastic-checker|BERT stochastic checker]] — "the BERT stochastic checker scored 0.76 accuracy and 0.90 recall at N+1 calls" ([[Evergreen Notes/sentence-level-judgments-detect-when-grounded-agents-misread-context|Sentence-level judgments detect when grounded agents misread context]])
- measures [[Entities/Tool/codex-5.5|Codex 5.5]] — "Codex 5.5 climbs from 88.5% to 96.5% recall across its effort ladder for 1.9x the cost, Sonnet 4.6 from 72% to 83.5% for 2.6x the cost, and Codex 5.6 Sol from 94.5% to 99% for 2.0x the cost" ([[Source Notes/notes-on-verifying-the-verifiers-towards-autonomous-policy-evaluation|Notes on: Verifying the Verifiers: Towards Autonomous Policy Evaluation]])
- measures [[Entities/Tool/codex-5.6-sol|Codex 5.6 Sol]] — "Codex 5.5 climbs from 88.5% to 96.5% recall across its effort ladder for 1.9x the cost, Sonnet 4.6 from 72% to 83.5% for 2.6x the cost, and Codex 5.6 Sol from 94.5% to 99% for 2.0x the cost" ([[Source Notes/notes-on-verifying-the-verifiers-towards-autonomous-policy-evaluation|Notes on: Verifying the Verifiers: Towards Autonomous Policy Evaluation]])
- measures [[Entities/Method/ensembles|Ensembles]] — "A four-member ensemble reaches 99.3% recall at about $0.07 per paper" ([[Source Notes/notes-on-verifying-the-verifiers-towards-autonomous-policy-evaluation|Notes on: Verifying the Verifiers: Towards Autonomous Policy Evaluation]])
- measures [[Entities/Tool/gemini-3.8-flash|Gemini 3.8 Flash]] — "Gemini 3.8 Flash recall 0.593" ([[Source Notes/notes-on-introducing-the-evaluation-engine-build-high-accuracy-evaluators-and-guardrails-fitted-to|Notes on: Introducing the Evaluation Engine: Build High-Accuracy Evaluators and Guardrails Fitted to Your Agents \| Splunk]])
- measures [[Entities/Tool/gpt-5.6-sol|GPT-5.6 Sol]] — "GPT-5.6 Sol attains the second-highest recall at 68.55 but over-flags, with a precision of only 54.84." ([[Source Notes/notes-on-hackbench-detecting-and-localizing-reward-hacking-in-autoresearch-agents|Notes on: HackBench: Detecting and Localizing Reward Hacking in Autoresearch Agents]])
- measures [[Entities/Method/lightweight-activation-probes|lightweight activation probes]] — "Layer 0 uses lightweight activation probes tuned for high recall" ([[Source Notes/notes-on-how-we-detect-frontier-model-misalignment|Notes on: How we detect frontier model misalignment]])
- measures [[Entities/Method/llm-as-a-judge|LLM-as-a-judge]] — "calibrates LLM judges against human-labeled reference sets with precision, recall, and coverage" ([[Source Notes/notes-on-how-to-build-agent-evals-from-traces|Notes on: How to build agent evals from traces]])
- measures [[Entities/Concept/paper-code-inconsistency|paper-code inconsistency]] — "Average per-chapter recall is 99% for execution errors (by design, since the reproduction log is in the input), 80% for data integrity, 64% for prose-table inconsistency, and 48% for paper-code inconsistency" ([[Source Notes/notes-on-verifying-the-verifiers-towards-autonomous-policy-evaluation|Notes on: Verifying the Verifiers: Towards Autonomous Policy Evaluation]])
- measures [[Entities/Tool/sonnet-4.6|Sonnet 4.6]] — "Codex 5.5 climbs from 88.5% to 96.5% recall across its effort ladder for 1.9x the cost, Sonnet 4.6 from 72% to 83.5% for 2.6x the cost, and Codex 5.6 Sol from 94.5% to 99% for 2.0x the cost" ([[Source Notes/notes-on-verifying-the-verifiers-towards-autonomous-policy-evaluation|Notes on: Verifying the Verifiers: Towards Autonomous Policy Evaluation]])
- measures [[Entities/Concept/tolerance|tolerance]] — "the tolerance to set on it is a recall number" ([[Evergreen Notes/small-tuned-evaluators-carry-the-per-call-layer-tolerance-is-a-recall-number|Small tuned evaluators carry the per-call layer; tolerance is a re-measured recall number]])
- measures [[Entities/Concept/tuned-evaluator|tuned evaluator]] — "On PII, recall is 0.994 and the tuned evaluator wins outright." ([[Evergreen Notes/small-tuned-evaluators-carry-the-per-call-layer-tolerance-is-a-recall-number|Small tuned evaluators carry the per-call layer; tolerance is a re-measured recall number]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
