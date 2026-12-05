---
title: "GSM8K"
---

GSM8K is a benchmark for arithmetic reasoning used to measure large-language-model performance, including chain-of-thought and multi-path reasoning results.

**Type:** Dataset  
**Mentioned in:** 6 notes

## Notes that mention it

- [[Evergreen Notes/capability-dependent-judge-leniency-calls-for-calibrated-multi-judge-ensembles|Capability-dependent judge leniency calls for calibrated multi-judge ensembles]] — "94.4% vs 97.2% on GSM8K"
- [[Evergreen Notes/diversity-of-reasoning-paths-beats-deeper-search-in-one-tree|Diversity of reasoning paths beats deeper search in one tree]] — "GSM8K reaches 97.33% with 4 subtrees at QwQ"
- [[Evergreen Notes/multi-path-reasoning-extends-chain-of-thought-to-planning|Multi-path reasoning extends chain-of-thought to planning]] — "strong GSM8K results"
- [[Source Notes/notes-on-can-we-trust-llm-judges-a-study-of-capability-dependent-biases-and-multi-judge-ensemble|Notes on: Can We Trust LLM Judges: A Study of Capability-Dependent Biases and Multi-Judge Ensemble for Bias Calibration]] — "On GSM8K and QuALITY"
- [[Source Notes/notes-on-chain-of-thought-prompting-elicits-reasoning-in-large-language-models-wei-et-al|Notes on: Chain-of-Thought Prompting Elicits Reasoning in Large Language Models (Wei et al., Google, 2022)]] — "with striking gains on benchmarks such as GSM8K"
- [[Source Notes/notes-on-forest-of-thought-scaling-test-time-compute-for-enhancing-llm-reasoning|Notes on: Forest-of-Thought: Scaling Test-Time Compute for Enhancing LLM Reasoning]] — "a threshold of 0.5 performed best on GSM8K"

## Relations

- used to evaluate [[Entities/Method/chain-of-thought-prompting|Chain-of-thought prompting]] — "Prompting a 540B-parameter language model with just eight chain-of-thought exemplars achieves state-of-the-art accuracy on the GSM8K benchmark of math word problems." ([[Source Notes/notes-on-chain-of-thought-prompting-elicits-reasoning-in-large-language-models-wei-et-al|Notes on: Chain-of-Thought Prompting Elicits Reasoning in Large Language Models (Wei et al., Google, 2022)]])
- used to evaluate [[Entities/Paper/chain-of-thought-prompting-elicits-reasoning-in-large-language-models|Chain-of-Thought Prompting Elicits Reasoning in Large Language Models (Wei et al., Google, 2022)]] — "In "Chain-of-Thought Prompting Elicits Reasoning in Large Language Models (Wei et al., Google, 2022)", generating a chain of thought significantly improves large language models on arithmetic, commonsense, and symbolic reasoning, with reasoning emerging naturally in sufficiently large models and strong GSM8K results." ([[Evergreen Notes/multi-path-reasoning-extends-chain-of-thought-to-planning|Multi-path reasoning extends chain-of-thought to planning]])
- used to evaluate [[Entities/Tool/qwq|QwQ]] — "GSM8K reaches 97.33% with 4 subtrees at QwQ" ([[Evergreen Notes/diversity-of-reasoning-paths-beats-deeper-search-in-one-tree|Diversity of reasoning paths beats deeper search in one tree]])
- used to evaluate [[Entities/Concept/self-preference|Self-preference]] — "On GSM8K and QuALITY, self-preference FPR gap increases with easier questions" ([[Source Notes/notes-on-can-we-trust-llm-judges-a-study-of-capability-dependent-biases-and-multi-judge-ensemble|Notes on: Can We Trust LLM Judges: A Study of Capability-Dependent Biases and Multi-Judge Ensemble for Bias Calibration]])
- used to evaluate [[Entities/Method/static-unweighted-majority-voting|static unweighted majority voting]] — "Static unweighted majority voting already lifts accuracy 5-14 points and cuts leniency 15-22 points, but it outvotes the best single judge when the crowd is weaker than the examinee, 94.4% vs 97.2% on GSM8K." ([[Evergreen Notes/capability-dependent-judge-leniency-calls-for-calibrated-multi-judge-ensembles|Capability-dependent judge leniency calls for calibrated multi-judge ensembles]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
