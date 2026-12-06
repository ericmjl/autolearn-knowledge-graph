---
title: "precision"
---

Precision is a metric used to score how often a flagged or predicted case is correct; it is reported for probes, judges, detectors, and localization, and is traded against recall.

**Type:** Metric  
**Mentioned in:** 9 notes

## Notes that mention it

- [[Evergreen Notes/activation-probes-detect-proxy-reward-hacking-before-gold-outcomes-degrade|Activation probes detect proxy reward hacking before gold outcomes degrade]] — "with only a ~1% precision drop"
- [[Source Notes/notes-on-detect-hallucinations-for-rag-based-systems-amazon-web-services|Notes on: Detect hallucinations for RAG-based systems \| Amazon Web Services]] — "It scored 0.75 accuracy and 0.94 precision with 1 LLM call."
- [[Source Notes/notes-on-effective-context-engineering-for-ai-agents|Notes on: Effective context engineering for AI agents]] — "Compaction should maximize recall, then precision."
- [[Source Notes/notes-on-hackbench-detecting-and-localizing-reward-hacking-in-autoresearch-agents|Notes on: HackBench: Detecting and Localizing Reward Hacking in Autoresearch Agents]] — "GPT-5.6 Sol attains the second-highest recall at 68.55 but over-flags, with a precision of only 54.84."
- [[Source Notes/notes-on-how-coding-agents-fail-their-users-a-large-scale-analysis-of-developer-agent-misalignment|Notes on: How Coding Agents Fail Their Users: A Large-Scale Analysis of Developer-Agent Misalignment in 20,574 Real-World Sessions]] — "16,118 evidence-grounded episodes (precision 0.93)"
- [[Source Notes/notes-on-how-to-build-agent-evals-from-traces|Notes on: How to build agent evals from traces]] — "calibrates LLM judges against human-labeled reference sets with precision, recall, and coverage"
- [[Evergreen Notes/sentence-level-judgments-detect-when-grounded-agents-misread-context|Sentence-level judgments detect when grounded agents misread context]] — "The LLM prompt-based detector scored 0.75 accuracy and 0.94 precision at one LLM call"
- [[Evergreen Notes/token-level-detection-with-nli-explanation-beats-sentence-level-judging-at-production|Token-level detection with NLI explanation beats sentence-level judging at production volume]] — "a separate LLM judge (0.75 accuracy, 0.94 precision at one call) catching the harder ones"
- [[Evergreen Notes/trajectory-monitors-catch-hack-presence-but-localize-it-poorly-in-long-rollouts|Trajectory monitors catch hack presence but localize it poorly in long rollouts]] — "the recall leader over-flagged at 54.84 precision"

## Relations

- measures [[Entities/Tool/gpt-5.6-sol|GPT-5.6 Sol]] — "GPT-5.6 Sol attains the second-highest recall at 68.55 but over-flags, with a precision of only 54.84." ([[Source Notes/notes-on-hackbench-detecting-and-localizing-reward-hacking-in-autoresearch-agents|Notes on: HackBench: Detecting and Localizing Reward Hacking in Autoresearch Agents]])
- measures [[Entities/Method/llm-extraction|LLM extraction]] — "After LLM extraction with a second-stage evidence filter, 16,118 evidence-grounded episodes (precision 0.93)" ([[Source Notes/notes-on-how-coding-agents-fail-their-users-a-large-scale-analysis-of-developer-agent-misalignment|Notes on: How Coding Agents Fail Their Users: A Large-Scale Analysis of Developer-Agent Misalignment in 20,574 Real-World Sessions]])
- measures [[Entities/Method/llm-prompt-based-detector|LLM prompt-based detector]] — "An LLM prompt-based detector scores each sentence 0 to 1 for context-grounding and beats other methods on precision within one LLM call." ([[Source Notes/notes-on-detect-hallucinations-for-rag-based-systems-amazon-web-services|Notes on: Detect hallucinations for RAG-based systems \| Amazon Web Services]])
- measures [[Entities/Method/llm-prompt-based-detector|LLM prompt-based detector]] — "The LLM prompt-based detector scored 0.75 accuracy and 0.94 precision at one LLM call" ([[Evergreen Notes/sentence-level-judgments-detect-when-grounded-agents-misread-context|Sentence-level judgments detect when grounded agents misread context]])
- measures [[Entities/Method/llm-as-a-judge|LLM-as-a-judge]] — "calibrates LLM judges against human-labeled reference sets with precision, recall, and coverage" ([[Source Notes/notes-on-how-to-build-agent-evals-from-traces|Notes on: How to build agent evals from traces]])
- measures [[Entities/Method/llm-as-a-judge|LLM-as-a-judge]] — "a separate LLM judge (0.75 accuracy, 0.94 precision at one call) catching the harder ones" ([[Evergreen Notes/token-level-detection-with-nli-explanation-beats-sentence-level-judging-at-production|Token-level detection with NLI explanation beats sentence-level judging at production volume]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
