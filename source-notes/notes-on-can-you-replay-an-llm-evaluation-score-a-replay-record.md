---
type: "source-note"
title: "Notes on: Can You Replay an LLM Evaluation Score? A Replay Record"
raw: "can-you-replay-an-llm-evaluation-score-a-replay-record"
url: "https://reliablecontext.com/articles/replay-llm-evaluation-score-replay-record"
created_at: "2027-01-02T11:03:05Z"
updated_at: "2027-01-02T11:03:05Z"
---

# Notes on: Can You Replay an LLM Evaluation Score? A Replay Record

- Source: [[can-you-replay-an-llm-evaluation-score-a-replay-record]]
- Link: <https://reliablecontext.com/articles/replay-llm-evaluation-score-replay-record>

## What it says

A replayable evaluation score is one that can be regenerated from a stored record, or reported with a run-to-run spread when regeneration is impossible. Setting temperature to 0 delivers neither property on its own: batch-size-dependent numerical variation in the serving stack survives the removal of sampling randomness. The article lays out a replay-record field set, a repeat protocol with mean, range, per-item flip rate, and unstable-item count, and the arithmetic for choosing how many repeats to run and when a single run is defensible.

## Claims drawn from this source

- **Temperature 0 does not make a score replayable.** In the Thinking Machines Lab experiment, 1,000 completions of one prompt at temperature 0 on Qwen3-235B-A22B-Instruct-2507 produced 80 unique outputs; the completions agreed for the first 102 tokens and first diverged at the 103rd. Batch-invariant kernels made all 1,000 identical, and the post attributes the variation to serving load setting the batch size.
- **Run-to-run variation is measured and large.** Atil et al. report accuracy variation of up to 15% across naturally occurring runs of five models on eight tasks. Bjarnason, Silva and Monperrus collected 60,000 agentic trajectories and found single-run pass@1 varies by 2.2 to 6.0 percentage points depending on which run is picked. Temperature 0 moves the median first-token divergence position from 5 to 56 but does not remove divergence.
- **The replay record has eight load-bearing fields.** Store the provider-returned model identifier, run date, sampling parameters, prompt hash, judge prompt hash, retrieval snapshot identifier, scorer version, and the raw outputs. Pinned identifiers stop being replayable when retired or rerouted, which is the reason the raw outputs must be stored alongside the score.
- **Re-scoring from stored raw outputs survives model retirement.** A score recomputed from stored raw outputs is a re-scoring, reproducible even when the generating model has been retired. A score that must be regenerated from the live model is only as replayable as the provider's identifier is stable; seeds are documented as best effort and some model families accept only default sampling values.
- **Repeat runs report the mean, the range, the flip rate, and the unstable count.** The pairwise per-item flip rate is f_i = 2 k_i (N - k_i) / (N (N - 1)), the share of run pairs that disagree; unstable items are those with 0 < k_i < N. The arithmetic shows that an item with a 10% per-run chance of departing shows at least one departure in 3 repeats with probability 27.1% and in 10 repeats with 65.1%; an item with a 5% chance goes undetected until N reaches 14, and an item with a 20% chance has a 32.8% chance of looking stable at N = 5.
- **A single run is defensible only for deterministic exact-match scoring on pinned inputs.** Repeats are required for LLM judges, for borderline items, and for small claimed gains; reported improvements of 2 to 3 points may reflect evaluation noise. For two-system comparisons, paired repeats on the same items with a paired standard error SE = sqrt((s_b^2 + s_w^2 / N) / M); at M = 200 the floor is 1.41 points and only more items lower it. McNemar's test is the standard check on paired binary verdict comparisons.
- **Published harnesses leave the spread out.** lm-evaluation-harness accepts a seed argument; Inspect defaults to 1 epoch, so the out-of-the-box record has no spread; HELM re-ran all experiments 3 times. Yuan et al. note that many researchers report benchmark performance from a single inference run with a fixed seed, and the report treats a single number as the field's default, which a defensible record has to exceed.
- **No opened study measures the run-to-run spread of groundedness or attribution scoring.** Every cited figure comes from code generation, multiple-choice accuracy, agentic software tasks, or safety grading. The report's honest answer is that the spread for such metrics is an empirical question for each evaluation owner, and interleaving the N repeats across the run window is a cheap partial control against correlated runs.
