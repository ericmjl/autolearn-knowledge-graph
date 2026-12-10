---
type: "evergreen"
title: "Nine correlated judges carry about two votes of information"
created_at: "2026-12-10T16:10:27Z"
updated_at: "2026-12-10T16:10:27Z"
inputs: ["notes-on-nine-judges-two-effective-votes-correlated-errors-undermine-llm-evaluation-panels", "a-live-production-judge-needs-calibration-stress-testing-and-family-separation"]
provenance_urls: ["https://machinelearning.apple.com/research/correlated-llm-evaluation-panels", "https://www.adaline.ai/blog/llm-as-a-judge-reliability-bias", "https://arxiv.org/html/2604.22891v4", "https://langfuse.com/resources/engineering/rag-faithfulness-evaluation", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model"]
refutation_status: "untested"
answers_questions: ["How do you detect two judges that share a correlated failure mode, when both pass deterministic checks?"]
---

# Nine correlated judges carry about two votes of information

Agent synthesis

Nine judges from seven model families deliver about two independent votes of information. The loss comes from correlated errors, not from the averaging rule: judges trained on overlapping text and objectives make the same mistakes on the same items, so roughly three-quarters of the panel's nominal independence is gone before any aggregation step sees the votes. According to [[notes-on-nine-judges-two-effective-votes-correlated-errors-undermine-llm-evaluation-panels|the Apple source]], the 9-judge panel across 7 families on three NLI datasets with 100 human annotations per item landed 8-22 percentage points below independent voting, the best single judge matched or beat the full panel in every condition, and the deficit held across prompt variants, temperatures, chain-of-thought, and a pairwise preference task (RewardBench).

The measurement uses the Kish effective sample size against a Condorcet null model: the framework asks how many independent votes the panel really carries, and the answer stays low even with access to the correct answers, because established aggregation methods close at most 11% of the gap. Adding more judges cannot buy independence that the families do not carry; neither can smarter averaging.

According to [[a-live-production-judge-needs-calibration-stress-testing-and-family-separation|the family-separation note]], the judge stays in a different family from the generator at launch. That rule is a heuristic, not a guarantee: family separation lowers correlation but leaves three-quarters of the votes lost, and a panel needs a measured effective-vote count, not a family check, before it gates a decision. When independence cannot be bought, the strongest single judge wins, so pick that judge on its own measured precision rather than by trusting the panel to average it out. Read the panel's n_eff and the best single judge's agreement against the human-annotated items before the next gate, and treat any agreement measured across the same family or overlapping base as advisory, not authoritative.

## Where it comes from

- [[notes-on-nine-judges-two-effective-votes-correlated-errors-undermine-llm-evaluation-panels|Nine Judges, Two Effective Votes: Correlated Errors Undermine LLM Evaluation Panels]]

## What this builds on

- [[a-live-production-judge-needs-calibration-stress-testing-and-family-separation|A live production judge needs calibration, stress-testing, and family separation]]
