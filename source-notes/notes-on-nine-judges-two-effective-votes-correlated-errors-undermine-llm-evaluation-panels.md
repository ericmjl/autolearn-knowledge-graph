---
type: "source-note"
title: "Notes on: Nine Judges, Two Effective Votes: Correlated Errors Undermine LLM Evaluation Panels"
raw: "nine-judges-two-effective-votes-correlated-errors-undermine-llm-evaluation-panels"
url: "https://machinelearning.apple.com/research/correlated-llm-evaluation-panels"
created_at: "2026-12-10T16:02:14Z"
updated_at: "2026-12-10T16:02:14Z"
---

# Notes on: Nine Judges, Two Effective Votes: Correlated Errors Undermine LLM Evaluation Panels

- Source: [[nine-judges-two-effective-votes-correlated-errors-undermine-llm-evaluation-panels]]
- Link: <https://machinelearning.apple.com/research/correlated-llm-evaluation-panels>

## What it says

A 2026 Apple Machine Learning Research note on correlated errors in LLM-as-a-judge panels. Testing a panel of 9 frontier LLMs from 7 model families on three NLI datasets with 100 human annotations per item, the work finds that 9 judges deliver only about 2 independent votes of information: roughly three-quarters of the panel's nominal independence is lost because the models make the same mistakes on the same items. Panel accuracy falls 8-22 percentage points short of independent voting, the best single judge matches or beats the full panel, and neither more judges nor better aggregation closes the gap (established methods recover at most 11%, even with access to the correct answers). The deficit is measured with the Kish effective sample size (n_eff) and a Condorcet null model and is robust across prompt variants, temperatures, chain-of-thought, and a pairwise preference task (RewardBench).

## Claims drawn from this source

- **A 9-judge panel from 7 model families delivers only about 2 independent votes of information.** On three NLI datasets with 100 human annotations per item, the 9 judges effectively provide about 2 independent votes' worth of information.
- **Roughly three-quarters of a panel's nominal independence is lost to correlated mistakes.** The models make the same mistakes on the same items, so ~75% of the nominal independence is lost.
- **Panel accuracy falls 8-22 percentage points short of independent voting.** The work quantifies, for the panel of 9, a deficit of 8-22 percentage points versus independent voting.
- **The best single judge matches or beats the full panel across all conditions.** The best single judge outperforms the full panel under every condition tested.
- **More judges and better aggregation do not close the gap.** Established aggregation methods close at most 11% of this gap, even with access to the correct answers.
- **The deficit is measured via Kish effective sample size and a Condorcet null model.** The framework quantifies true informational value using the Kish effective sample size (n_eff) and a Condorcet null model.
- **The deficit is robust across prompt variants, temperatures, chain-of-thought, and pairwise preference.** Results hold across prompt variants, temperatures, chain-of-thought reasoning, and a pairwise preference task (RewardBench).
