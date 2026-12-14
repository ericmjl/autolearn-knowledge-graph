---
type: "source-note"
title: "Notes on: DRACO: Fine-Grained Credit Assignment with Dynamic Rubrics for Long-Horizon Agent Training"
raw: "draco-fine-grained-credit-assignment-with-dynamic-rubrics-for-long-horizon-agent-training"
url: "https://arxiv.org/html/2609.04094"
created_at: "2026-12-14T04:03:27Z"
updated_at: "2026-12-14T04:03:27Z"
---

# Notes on: DRACO: Fine-Grained Credit Assignment with Dynamic Rubrics for Long-Horizon Agent Training

- Source: [[draco-fine-grained-credit-assignment-with-dynamic-rubrics-for-long-horizon-agent-training]]
- Link: <https://arxiv.org/html/2609.04094>

## What it says

DRACO trains long-horizon tool-using agents in an outcome-blind regime, where no verifier or ground-truth success signal exists. It generates a per-trajectory rubric from the task instruction and the rollouts, scores each trajectory against that rubric with a frozen judge, and redistributes the trajectory-level advantage across the steps the judge implicates, all in closed form with no learned attribution module. It reports AppWorld TGC gains of 15.9 points at p^1 (69.4 to 85.3, zero-shot transfer to tau-bench at 15.8 to 20.4), and shows that step credit only pays off on top of per-trajectory rubrics, not fixed ones.

## Claims drawn from this source

- **Outcome-blind rubrics replace verifier rewards for long-horizon agents.** The method drops ground-truth success signals entirely; the reward comes from process criteria, generated dynamically per trajectory and scored by a frozen judge once per completed rollout.
- **Rubrics adapt to what the trajectory reveals.** A judge proposes criteria from the task instruction alone, then extends them once per sampled rollout, adding the sub-goals the rollout reveals and the ways the policy fails; proposals merge into one group-wide set with duplicates removed, and discriminative dropout keeps only criteria some member failed.
- **Step credit redistributes trajectory advantage in closed form.** Each criterion's verdict cites the steps responsible; step quality is the pass fraction of criteria citing a step, weights are sign-correct, and gap tokens receive no credit. Total push is conserved exactly as baseline GRPO, so reward never inflates or deflates across a trajectory.
- **DRACO gains 15.9 TGC points on AppWorld with zero verifier use.** On Qwen3.6-27B, AppWorld_TN TGC rises 69.4 to 85.3 (+15.9) and SGC 41.1 to 70.6 (+29.5); out-of-domain tau-bench SR rises 15.8 to 20.4 with no training on that benchmark.
- **Step credit only helps on per-trajectory rubrics.** Adding step credit to per-trajectory rubrics is worth +3.2 TGC on AppWorld_TN, but step credit on a fixed rubric costs 3.7 TGC at p^3 on the harder AppWorld_TC split, showing the two components interact.
- **Consistency gains exceed discovery gains.** On AppWorld_TN, TGC p^3 improves by 25.2 points while pass@3 rises only 3.9, and DRACO achieves the highest retention (p^3/p^1) on both TGC and SGC.
- **Self-judge cuts judge cost 5.1x without losing performance.** Replacing the frontier judge with the policy model judging its own rollouts (thinking enabled, k=3 passes required) cuts judge cost per 100 training steps from $1607 to $316 while reaching 81.1/62.7 TGC/SGC on AppWorld_TN, exceeding the outcome-aware baseline.
- **Dynamic rubrics resist saturation; static ones saturate.** Static rubrics saturate in the mid-90s within about 25 steps, while dynamic settings stay at 66.9-74.2% and keep moving, with per-trajectory rubrics subsuming the static criteria (91.3% recovery when re-scored against statics).
