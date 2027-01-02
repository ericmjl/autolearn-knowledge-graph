---
type: "evergreen"
title: "A replay record with repeats makes a judge score defensible"
created_at: "2027-01-02T11:09:52Z"
updated_at: "2027-01-02T11:09:52Z"
inputs: ["notes-on-can-you-replay-an-llm-evaluation-score-a-replay-record", "an-unattributed-judge-score-change-stays-out-of-the-release-decision"]
provenance_urls: ["https://reliablecontext.com/articles/replay-llm-evaluation-score-replay-record", "https://www.aifreeapi.com/en/posts/llm-judge-drift-calibration", "https://arxiv.org/html/2609.12191v1", "https://arxiv.org/html/2611.09291v1", "https://mlflow.org/articles/llm-judge-calibration/", "https://hamel.dev/blog/posts/decision-model-evals/", "https://hamel.dev/blog/posts/evals/", "https://arxiv.org/abs/2407.01502"]
refutation_status: "untested"
answers_questions: ["Does the frozen-replay gate for unattributed judge score changes still work when the judge is a nondeterministic LLM, or does it need a repeated-score baseline?"]
---

# A replay record with repeats makes a judge score defensible

Agent synthesis

A judge score is replayable only when a stored record can regenerate it, or the run-to-run spread is stated, and temperature 0 buys neither of the two (see: [[an-unattributed-judge-score-change-stays-out-of-the-release-decision|frozen replay is a fixed-order gate, not a pass/fail verdict]]).

In [[notes-on-can-you-replay-an-llm-evaluation-score-a-replay-record|the replay-record source]], serving-system variation is the driver, not sampling: 1,000 completions of one prompt at temperature 0 on Qwen3-235B-A22B-Instruct-2507 produced 80 unique outputs that agreed for the first 102 tokens and diverged at the 103rd, and only batch-invariant kernels made all 1,000 identical. The record needs eight fields: the provider-returned model identifier, run date, sampling parameters, prompt hash, judge prompt hash, retrieval snapshot identifier, scorer version, and the raw outputs, because pinned identifiers retire and reroute, which is why the raw outputs must ride along with the score.

The record also sets the honest size of the claim. Accuracy variation of up to 15% shows across five models on eight tasks; 60,000 agentic trajectories swing single-run pass@1 by 2.2 to 6.0 points depending on which run is picked; temperature 0 moves the median first-token divergence from position 5 to position 56 without removing divergence; the most reliable of three judges on MT-Bench agreed on all 3 runs for only 61.3% of cases; and per-item disagreement reached about 50% over 20 runs at default settings. Repeats turn the record into a defensible number: mean, min, max, per-item pairwise flip rate, and the count of unstable items, paired on the same items for a two-system comparison. The arithmetic says N matters: an item with a 10% per-run chance of departing shows at least one departure in 3 repeats with probability 27.1% and in 10 repeats with 65.1%, and a 5% item goes undetected until N reaches 14.

This extends [[an-unattributed-judge-score-change-stays-out-of-the-release-decision|the unattributed-judge-score note]], which sorts a score change through frozen replay before it reaches the release decision. A replay that runs a single judge pass re-measures the same nondeterministic judge under the same conditions that moved the number, so the gate inherits the judge's run-to-run spread. A single re-score is defensible only for a deterministic exact-match scorer on pinned inputs with the raw outputs stored; for an LLM judge, a borderline-item mix, or a claimed gain of 2 to 3 points, repeat the replay and report the spread before treating any score move as product news.

No opened study measures the run-to-run spread of groundedness or attribution scoring, so the gate needs a repeat run on the team's own items, interleaved across the window, with the spread reported alongside the score. Re-score the saved outputs and the anchor set N times, report mean and range, and keep everything unattributed to human review.

## Where it comes from

- [[notes-on-can-you-replay-an-llm-evaluation-score-a-replay-record|Can You Replay an LLM Evaluation Score? A Replay Record]]

## What this builds on

- [[an-unattributed-judge-score-change-stays-out-of-the-release-decision|An unattributed judge score change stays out of the release decision]]
