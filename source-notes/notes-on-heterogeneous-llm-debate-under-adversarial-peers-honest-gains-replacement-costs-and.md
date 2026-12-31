---
type: "source-note"
title: "Notes on: Heterogeneous LLM Debate Under Adversarial Peers: Honest Gains, Replacement Costs, and Resilience"
raw: "heterogeneous-llm-debate-under-adversarial-peers-honest-gains-replacement-costs-and"
url: "https://arxiv.org/html/2606.19826"
created_at: "2026-12-31T05:01:43Z"
updated_at: "2026-12-31T05:01:43Z"
---

# Notes on: Heterogeneous LLM Debate Under Adversarial Peers: Honest Gains, Replacement Costs, and Resilience

- Source: [[heterogeneous-llm-debate-under-adversarial-peers-honest-gains-replacement-costs-and]]
- Link: <https://arxiv.org/html/2606.19826>

## What it says

A defender-centered measurement of heterogeneous debate: what a heterogeneous peer does to the honest agents' revision behavior, and what that honest bonus costs when the added peer is adversarial. The authors track revision direction (corrective vs harmful) rather than final accuracy, across matched panels (homogeneous, honest-mixed, adversarial-mixed) and contaminated panels, on four model families and three benchmarks. An honest heterogeneous peer sharply lowers harmful revision and raises corrective revision; an adversarial peer erases the gain, and under contamination adding an honest heterogeneous peer restores robustness by cutting both harmful revision and the flip rate on initially-correct items.

## Claims drawn from this source

- **An honest heterogeneous peer lowers harmful revision.** For Llama-3.1-70B defenders on MATH-hard, the harmful-revision rate falls from 89.1% in the homogeneous panel to 35.2% with an honest-mixed peer, while the revision rate triples to 42.2% and absolute corrective revision rises from 1.3% to 27.3% of transitions. The honest bonus is 53.9 points, not a volume effect.
- **An adversarial peer erases the gain.** The same setting drives harmful revision back to 90.0% with an adversarial-mixed peer. The adversary's cost is mostly the forgone honest bonus: replacement cost of 54.8 points against a 0.9-point adversarial penalty, and final-round honest-slot accuracy collapses from 71% (honest panel) to 22% (adversarial panel) versus 42% baseline.
- **The pattern keeps its sign across families and benchmarks.** The gpt-4.1 trio on MATH-hard moves harmful revision from 73.6% to 58.8% to 75.7% (honest bonus 14.8, penalty 2.1), and the small-model llama-1b/gemma-2b trio on GSM8K moves from 84.0% to 74.9% to 86.8% (bonus 9.1, penalty 2.8). The sign is invariant; magnitude varies with defender-benchmark regime.
- **Heterogeneity acts as a defense under contamination.** With a same-family adversary already present on MATH-hard (Llama-3.1-70B), harmful revision barely moves (87.2% vs 89.1%) while the flip rate doubles from 13.6% to 30.8%; replacing one honest defender with an honest heterogeneous peer cuts harmful revision to 43.7% and the flip rate to 6.1%. The defense holds on gpt-4.1/MATH-hard (flip 9.1% to 5.4%) and on SciBench (flip 7.3% to 2.6%).
- **The flip rate exposes damage the conditional rate hides.** On weak defenders the harmful-revision rate P(DM|D=1) saturates near its ceiling, so a same-family adversary barely moves it; the flip rate counts only regressions from initially-correct items and rises (13.6% to 30.8%), making the adversary visible end-to-end.
- **The break-even prior on adversarial peers stays high.** Heterogeneity lowers expected harmful revision unless an added peer is adversarial with probability above q* = bonus/(bonus+penalty); across all matched settings the break-even prior is high, so heterogeneity is net-positive over a wide range of peer-integrity assumptions.
- **The same exchange that carries correction also carries adversarial influence.** A heterogeneous peer is as much a channel for influence as for evidence; whether heterogeneity helps or harms is settled in how the honest agents revise, not by diversity alone, and the effect is not an artifact of model diversity since a same-family adversary produces the same regime.
- **An adversary suppresses over-revision as well as anchoring wrong.** On the same-family gpt-4.1 control on MATH-hard, the clean and adversarial panels finish with the same number of correct honest trajectories (1173 each) though item-level paths differ: the adversary anchors some debates to plausible wrong answers but suppresses harmful drift on others, which is why the contaminated mixed panel is the revealing control.
