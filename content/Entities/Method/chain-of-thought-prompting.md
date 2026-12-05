---
title: "Chain-of-thought prompting"
---

Chain-of-thought prompting is a technique that provides a few chain-of-thought demonstrations as exemplars in the prompt to elicit intermediate reasoning steps; it can improve complex reasoning but may raise judge self-preference.

**Type:** Method  
**Mentioned in:** 5 notes

## Notes that mention it

- [[Evergreen Notes/judge-selection-needs-discriminability-and-low-self-preference-not-reputation|Judge selection needs discriminability and low self-preference, not reputation]] — "Chain-of-thought prompting of the judge can sometimes raise SPB rather than lower it."
- [[Evergreen Notes/calibrated-judges-not-trusted-ones-keep-evaluation-honest|Judges need calibration against human labels and re-calibration after upgrades]] — "chain-of-thought prompting can raise it"
- [[Source Notes/notes-on-chain-of-thought-prompting-elicits-reasoning-in-large-language-models-wei-et-al|Notes on: Chain-of-Thought Prompting Elicits Reasoning in Large Language Models (Wei et al., Google, 2022)]] — "It introduces chain-of-thought prompting, where a few chain-of-thought demonstrations are provided as exemplars in the prompt"
- [[Source Notes/notes-on-deeper-insights-into-retrieval-augmented-generation-the-role-of-sufficient-context|Notes on: Deeper insights into retrieval augmented generation: The role of sufficient context]] — "optimized with chain-of-thought prompting and 1-shot examples"
- [[Source Notes/notes-on-large-language-model-wikipedia|Notes on: Large language model (Wikipedia)]] — "Chain-of-thought prompting improves correctness."

## Relations

- evaluated on [[Entities/Dataset/gsm8k|GSM8K]] — "Prompting a 540B-parameter language model with just eight chain-of-thought exemplars achieves state-of-the-art accuracy on the GSM8K benchmark of math word problems." ([[Source Notes/notes-on-chain-of-thought-prompting-elicits-reasoning-in-large-language-models-wei-et-al|Notes on: Chain-of-Thought Prompting Elicits Reasoning in Large Language Models (Wei et al., Google, 2022)]])
- measured by [[Entities/Metric/accuracy|accuracy]] — "Prompting a 540B-parameter language model with just eight chain-of-thought exemplars achieves state-of-the-art accuracy on the GSM8K benchmark of math word problems." ([[Source Notes/notes-on-chain-of-thought-prompting-elicits-reasoning-in-large-language-models-wei-et-al|Notes on: Chain-of-Thought Prompting Elicits Reasoning in Large Language Models (Wei et al., Google, 2022)]])
- contrasts with [[Entities/Method/structured-multi-dimensional-forced-choice-evaluation|Structured multi-dimensional forced-choice evaluation]] — "Structured multi-dimensional forced-choice evaluation reduces self-preference by 31.5% on average, and chain-of-thought prompting can raise it." ([[Evergreen Notes/calibrated-judges-not-trusted-ones-keep-evaluation-honest|Judges need calibration against human labels and re-calibration after upgrades]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
