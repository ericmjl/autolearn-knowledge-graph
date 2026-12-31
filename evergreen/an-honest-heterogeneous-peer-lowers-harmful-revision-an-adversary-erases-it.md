---
type: "evergreen"
title: "An honest heterogeneous peer lowers harmful revision; an adversary erases it"
created_at: "2026-12-31T05:06:34Z"
updated_at: "2026-12-31T05:06:34Z"
inputs: ["notes-on-heterogeneous-llm-debate-under-adversarial-peers-honest-gains-replacement-costs-and", "debate-separates-ambiguity-from-misinformation-only-when-the-panel-is-independent"]
provenance_urls: ["https://arxiv.org/html/2606.19826", "https://latenteval.ai/research/multi-agent-failure-modes", "https://www.alphaxiv.org/abs/2504.13079", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://arxiv.org/abs/2005.11401"]
refutation_status: "untested"
answers_questions: ["How do you empirically measure agent-panel independence rather than trusting agent count, and what containment patterns keep a correlated panel from ratifying a shared error?"]
---

# An honest heterogeneous peer lowers harmful revision; an adversary erases it

Agent synthesis

An honest heterogeneous peer lowers harmful revision in a debate panel, an adversarial one erases the gain, and the flip rate on initially-correct items exposes the damage that a near-saturated harmful-revision rate hides.

In [[notes-on-heterogeneous-llm-debate-under-adversarial-peers-honest-gains-replacement-costs-and|the debate-under-adversarial-peers source]], the measurement is defender-centered: each honest agent transition is split into keep, corrective revision, and harmful revision, so a panel is priced as an honest bonus and an adversarial penalty rather than as a final-accuracy delta. For Llama-3.1-70B defenders on MATH-hard, the harmful-revision rate moves 89.1% to 35.2% to 90.0% across homogeneous, honest-mixed, and adversarial-mixed panels, and the replacement cost of swapping an honest peer for an adversarial one is 54.8 points, almost all of it the forgone 53.9-point honest bonus rather than the 0.9-point penalty. The sign holds across gpt-4.1 (73.6% to 58.8% to 75.7%) and the small-model GSM8K trio, though the magnitude varies with the defender-benchmark regime.

On weak defenders the conditional rate saturates near its ceiling, so a same-family adversary barely moves it (87.2% against 89.1%) while the flip rate doubles from 13.6% to 30.8%. The flip rate, the share of initially-correct items that regress by the final round, measures end-to-end retention instead of per-step quality, and it is what a contaminated mixed panel repairs: keeping the adversary but replacing one honest same-family defender with an honest heterogeneous peer cuts harmful revision to 43.7% and the flip rate to 6.1% on MATH-hard, with the same direction on gpt-4.1 on MATH-hard (flip 9.1% to 5.4%) and SciBench (flip 7.3% to 2.6%).

This complements [[debate-separates-ambiguity-from-misinformation-only-when-the-panel-is-independent|the independence note]]: the panel must be independent for debate to separate ambiguity from misinformation, and the measurements above show that independence is measured by revision direction, not by agent count. Heterogeneity is net-positive only below a break-even prior on peer malice (q* = bonus/(bonus+penalty)), which stays high across all matched settings, so the peer-integrity assumption is a per-deployment security parameter, not a default improvement. Gate debate panels on measured revision direction and flip rate, not on agent count or final accuracy, and run the contamination control before trusting any heterogeneous panel.

## Where it comes from

- [[notes-on-heterogeneous-llm-debate-under-adversarial-peers-honest-gains-replacement-costs-and|Heterogeneous LLM Debate Under Adversarial Peers: Honest Gains, Replacement Costs, and Resilience]]

## What this builds on

- [[debate-separates-ambiguity-from-misinformation-only-when-the-panel-is-independent|Debate separates ambiguity from misinformation only when the panel is independent]]
