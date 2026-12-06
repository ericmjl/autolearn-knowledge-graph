---
title: "DPO"
---

DPO is a refinement stage used after SFT to prefer accurate self-reports over plausible-sounding wrong ones, improving verbalization accuracy and suppressing hallucinated behaviors. It is also tracked against fixed judges to measure judge-human correlation.

**Type:** Method  
**Mentioned in:** 3 notes

## Notes that mention it

- [[Source Notes/notes-on-detecting-proxy-gaming-in-rl-and-llm-alignment-via-evaluator-stress-tests|Notes on: Detecting Proxy Gaming in RL and LLM Alignment via Evaluator Stress Tests]] — "Tracking DPO against fixed GPT-4 judges on TL;DR summarization"
- [[Source Notes/notes-on-introspection-adapters-training-llms-to-report-their-learned-behaviors|Notes on: Introspection Adapters: Training LLMs to Report Their Learned Behaviors]] — "using SFT followed by a DPO refinement stage"
- [[Evergreen Notes/self-report-training-generalizes-to-learned-behaviors-but-hallucinates-and-plateaus-out|Self-report training generalizes to learned behaviors but hallucinates and plateaus out of distribution]] — "DPO refinement after SFT substantially improves verbalization accuracy and suppresses the hallucinated behaviors that otherwise inflate the false-positive rate."

## Relations

- evaluated on [[Entities/Dataset/tl-dr|TL;DR]] — "Tracking DPO against fixed GPT-4 judges on TL;DR summarization" ([[Source Notes/notes-on-detecting-proxy-gaming-in-rl-and-llm-alignment-via-evaluator-stress-tests|Notes on: Detecting Proxy Gaming in RL and LLM Alignment via Evaluator Stress Tests]])
- improves on [[Entities/Method/sft|SFT]] — "DPO refinement after SFT substantially improves verbalization accuracy" ([[Source Notes/notes-on-introspection-adapters-training-llms-to-report-their-learned-behaviors|Notes on: Introspection Adapters: Training LLMs to Report Their Learned Behaviors]])
- measured by [[Entities/Metric/accuracy|accuracy]] — "DPO refinement after SFT substantially improves verbalization accuracy and suppresses the hallucinated behaviors that otherwise inflate the false-positive rate." ([[Evergreen Notes/self-report-training-generalizes-to-learned-behaviors-but-hallucinates-and-plateaus-out|Self-report training generalizes to learned behaviors but hallucinates and plateaus out of distribution]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
