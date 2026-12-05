---
title: "accuracy"
---

Accuracy is a measure used to score how well a model, judge, or configuration performs, reported as a percentage.

**Type:** Metric  
**Mentioned in:** 17 notes

## Notes that mention it

- [[Evergreen Notes/capability-dependent-judge-leniency-calls-for-calibrated-multi-judge-ensembles|Capability-dependent judge leniency calls for calibrated multi-judge ensembles]] — "Static unweighted majority voting already lifts accuracy 5-14 points"
- [[Evergreen Notes/cost-per-accepted-unit-not-per-token-is-the-number-to-manage|Cost per accepted unit, not per token, is the number to manage]] — "frontier-only cost $11.45 at 86% accuracy"
- [[Evergreen Notes/costly-per-call-judges-should-escalate-only-miscalibrated-cases|Costly per-call judges should escalate only miscalibrated cases]] — "reached 98.8% accuracy"
- [[Evergreen Notes/escalation-thresholds-come-from-measured-error-rates-per-score-band|Escalation thresholds come from measured error rates per score band]] — "reaching 98.8% accuracy"
- [[Evergreen Notes/eval-baselines-need-a-re-baseline-cadence-matched-to-the-domain-not-a-one-time-validation|Eval baselines need a re-baseline cadence matched to the domain, not a one-time validation]] — "A model whose accuracy quietly erodes still returns plausible outputs"
- [[Evergreen Notes/eval-driven-model-routing-keeps-agents-on-the-cost-accuracy-frontier|Eval-driven model routing keeps agents on the cost-accuracy frontier]] — "which lowers accuracy while raising cost"
- [[Evergreen Notes/extreme-fidelity-loss-not-average-accuracy-exposes-degraded-hosted-routing|Extreme fidelity loss, not average accuracy, exposes degraded hosted routing]] — "GPQA-Diamond accuracy"
- [[Evergreen Notes/judges-need-recalibration-when-their-model-prompt-or-product-changes|Judges need recalibration when their model, prompt, or product changes]] — "refining the criteria lifted it to 96% accuracy and 92% recall"
- [[Source Notes/notes-on-a-token-is-not-a-unit-of-work|Notes on: A token is not a unit of work]] — "Running the whole suite on a frontier model cost $11.45 at 86% accuracy; a routed configuration cost $3.00 at 80%; the efficient model alone cost $0.72 at 77.7%."
- [[Source Notes/notes-on-ai-agents-that-matter-kapoor-stroebl-siegel-nadgir-narayanan|Notes on: AI Agents That Matter (Kapoor, Stroebl, Siegel, Nadgir, Narayanan)]] — "Current agent benchmarks and evaluation practices narrowly focus on accuracy without attention to other metrics."
- [[Source Notes/notes-on-bad-genius-counterfactual-guided-harness-evolution-beyond-task-specific-shortcuts|Notes on: Bad Genius: Counterfactual-Guided Harness Evolution Beyond Task-Specific Shortcuts]] — "removing the known shortcuts yields 38.30% accuracy for CHASE and 18.27% for HarnessEvolve."
- [[Source Notes/notes-on-chain-of-thought-prompting-elicits-reasoning-in-large-language-models-wei-et-al|Notes on: Chain-of-Thought Prompting Elicits Reasoning in Large Language Models (Wei et al., Google, 2022)]] — "reaches state-of-the-art accuracy on GSM8K"
- [[Source Notes/notes-on-detect-hallucinations-for-rag-based-systems-amazon-web-services|Notes on: Detect hallucinations for RAG-based systems \| Amazon Web Services]] — "It scored 0.75 accuracy and 0.94 precision with 1 LLM call."
- [[Source Notes/notes-on-does-rag-know-when-retrieval-is-wrong-diagnosing-context-compliance-under-knowledge|Notes on: Does RAG Know When Retrieval Is Wrong? Diagnosing Context Compliance under Knowledge Conflict]] — "Standard RAG reaches only 15.0% accuracy"
- [[Source Notes/notes-on-eval-drift-why-your-llm-evaluations-stop-working-and-how-to-detect-it-composo-blog|Notes on: Eval Drift: Why Your LLM Evaluations Stop Working (And How to Detect It) \| Composo Blog]] — "track accuracy on it over time"
- [[Source Notes/notes-on-from-delegation-to-coordination-learning-efficient-multi-agent-deep-research|Notes on: From Delegation to Coordination: Learning Efficient Multi-Agent Deep Research]] — "LEAD-RL reaches 73.49% accuracy versus 71.00% for joint RL with shared team credit"
- [[Source Notes/notes-on-github-paradime-io-dbt-llm-evals-the-warehouse-native-llm-evaluation-package-for-dbt|Notes on: GitHub - paradime-io/dbt-llm-evals: The warehouse-native LLM evaluation package for dbt™ - monitor AI quality without data egress]] — "scores across criteria such as accuracy, relevance, tone, completeness and consistency"

## Relations

- measures [[Entities/Method/band-mechanism|band mechanism]] — "the band mechanism is a cheap calibrated decision model that routes only the uncertain band to a frontier judge, reaching 98.8% accuracy on an easy set at $0.88 per 1,000 profiles with Jev, versus 89.1% for Jev alone and 95.1% for Opus alone" ([[Evergreen Notes/escalation-thresholds-come-from-measured-error-rates-per-score-band|Escalation thresholds come from measured error rates per score band]])
- measures [[Entities/Method/chain-of-thought-prompting|Chain-of-thought prompting]] — "Prompting a 540B-parameter language model with just eight chain-of-thought exemplars achieves state-of-the-art accuracy on the GSM8K benchmark of math word problems." ([[Source Notes/notes-on-chain-of-thought-prompting-elicits-reasoning-in-large-language-models-wei-et-al|Notes on: Chain-of-Thought Prompting Elicits Reasoning in Large Language Models (Wei et al., Google, 2022)]])
- measures [[Entities/Method/chase|CHASE]] — "removing the known shortcuts yields 38.30% accuracy for CHASE and 18.27% for HarnessEvolve." ([[Source Notes/notes-on-bad-genius-counterfactual-guided-harness-evolution-beyond-task-specific-shortcuts|Notes on: Bad Genius: Counterfactual-Guided Harness Evolution Beyond Task-Specific Shortcuts]])
- measures [[Entities/Tool/claude-opus-5.5|Claude Opus 5.5]] — "sending only cases where Jev's probability sat between 30% and 90% to Claude Opus 5.5 reached 98.8% accuracy" ([[Evergreen Notes/costly-per-call-judges-should-escalate-only-miscalibrated-cases|Costly per-call judges should escalate only miscalibrated cases]])
- measures [[Entities/Dataset/gpqa-diamond|GPQA-Diamond]] — "GPQA-Diamond accuracy" ([[Evergreen Notes/extreme-fidelity-loss-not-average-accuracy-exposes-degraded-hosted-routing|Extreme fidelity loss, not average accuracy, exposes degraded hosted routing]])
- measures [[Entities/Method/harnessevolve|HarnessEvolve]] — "removing the known shortcuts yields 38.30% accuracy for CHASE and 18.27% for HarnessEvolve." ([[Source Notes/notes-on-bad-genius-counterfactual-guided-harness-evolution-beyond-task-specific-shortcuts|Notes on: Bad Genius: Counterfactual-Guided Harness Evolution Beyond Task-Specific Shortcuts]])
- measures [[Entities/Tool/jev|Jev]] — "reaching 98.8% accuracy on an easy set at $0.88 per 1,000 profiles with Jev, versus 89.1% for Jev alone and 95.1% for Opus alone" ([[Evergreen Notes/escalation-thresholds-come-from-measured-error-rates-per-score-band|Escalation thresholds come from measured error rates per score band]])
- measures [[Entities/Method/lead-rl|LEAD-RL]] — "LEAD-RL reaches 73.49% accuracy versus 71.00% for joint RL with shared team credit" ([[Source Notes/notes-on-from-delegation-to-coordination-learning-efficient-multi-agent-deep-research|Notes on: From Delegation to Coordination: Learning Efficient Multi-Agent Deep Research]])
- measures [[Entities/Tool/opus|Opus]] — "reaching 98.8% accuracy on an easy set at $0.88 per 1,000 profiles with Jev, versus 89.1% for Jev alone and 95.1% for Opus alone" ([[Evergreen Notes/escalation-thresholds-come-from-measured-error-rates-per-score-band|Escalation thresholds come from measured error rates per score band]])
- measures [[Entities/Method/standard-rag|Standard RAG]] — "Under worst-case misconception injection, Standard RAG reaches only 15.0% accuracy." ([[Source Notes/notes-on-does-rag-know-when-retrieval-is-wrong-diagnosing-context-compliance-under-knowledge|Notes on: Does RAG Know When Retrieval Is Wrong? Diagnosing Context Compliance under Knowledge Conflict]])
- measures [[Entities/Method/static-unweighted-majority-voting|static unweighted majority voting]] — "Static unweighted majority voting already lifts accuracy 5-14 points" ([[Evergreen Notes/capability-dependent-judge-leniency-calls-for-calibrated-multi-judge-ensembles|Capability-dependent judge leniency calls for calibrated multi-judge ensembles]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
