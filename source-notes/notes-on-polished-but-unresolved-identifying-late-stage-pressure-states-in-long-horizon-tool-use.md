---
type: "source-note"
title: "Notes on: Polished but Unresolved: Identifying Late-Stage Pressure States in Long-Horizon Tool-Use Agents"
raw: "polished-but-unresolved-identifying-late-stage-pressure-states-in-long-horizon-tool-use"
url: "https://arxiv.org/html/2609.00823"
created_at: "2026-12-30T07:01:57Z"
updated_at: "2026-12-30T07:01:57Z"
---

# Notes on: Polished but Unresolved: Identifying Late-Stage Pressure States in Long-Horizon Tool-Use Agents

- Source: [[polished-but-unresolved-identifying-late-stage-pressure-states-in-long-horizon-tool-use]]
- Link: <https://arxiv.org/html/2609.00823>

## What it says

The authors of the paper introduce late-stage pressure, an internal state that arises near final submission and biases long-horizon tool-use agents toward polished, fluent closure while key hard constraints remain unresolved. They train a linear probe that separates pressure states from healthy commits and productive continuations at action boundaries, then use activation steering along the pressure direction and context interventions to relieve it, and build PSPR, a plugin that reads the pressure probe online and applies either lightweight activation relief or explicit state organization.

## Claims drawn from this source

- **Late-stage pressure is linearly separable in hidden space.** A linear probe on first-token hidden states at action boundaries reaches AUROC 0.916 and PR-AUC 0.921 on 80 PresC vs 80 low-pressure states, and stays strong against the targeted contrasts (AUROC 0.890 against healthy commits, 0.929 against productive continuations).
- **Pressure is separable across model scales and benchmarks.** On Qwen3-32B with DeepPlanning-Travel the probe reaches 0.841 AUROC and 0.823 PR-AUC; on TravelPlanner with Qwen3-14B it reaches 0.921 AUROC and 0.954 PR-AUC.
- **Pressure is behaviorally meaningful under activation intervention.** Subtracting the pressure direction v_PresC-HealC improves CS from 0.21 to 0.25, reduces Valid p_next on pressure-risk nodes from 0.67 to 0.53, and raises continuation, while adding the direction degrades CS.
- **Constraint clarity and action mapping relieve pressure.** Appending an explicit-constraint span and an action map to the prefill reduces mean pressure on pressure-risk nodes to 0.13 and raises targeted repair to 0.85, with combined-condition ProdC pressure at 0.02; the appended block receives about 19.1% of attention over its 11.9% token share.
- **PSPR is a lightweight online controller.** PSPR probes every boundary, leaves low-risk boundaries (s < 0.4) unchanged, applies the relief direction at moderate pressure (0.4 <= s < 0.65), and triggers explicit state organization once (at most twice) under high pressure.
- **PSPR improves results on DeepPlanning-Travel and generalizes.** On Qwen3-32B PSPR lifts CoT CP from 25.2 to 28.1 and ReAct CP from 29.3 to 33.2; on DeepPlanning-Shop, ReAct Match rises from 65.9 to 68.0 and Acc from 19.0 to 23.0; TravelPlanner shows improved DR and CS and HC.
- **PSPR sustains execution rather than budget inflation.** PSPR raises average turns from 4.62 to 7.94 under CoT, with mostly continued verification and repair, and both intervention branches reduce the next-boundary pressure score.
- **PSPR depends on inspectable models and offline annotation.** The method assumes hidden-state access and offline probe/direction construction on open-weight or otherwise inspectable models, and the study is limited to textual, structured, verifiable long-horizon tool-use settings.
