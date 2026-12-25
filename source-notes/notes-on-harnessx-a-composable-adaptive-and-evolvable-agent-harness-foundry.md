---
type: "source-note"
title: "Notes on: HarnessX: A Composable, Adaptive, and Evolvable Agent Harness Foundry"
raw: "harnessx-a-composable-adaptive-and-evolvable-agent-harness-foundry"
url: "https://arxiv.org/html/2606.14249"
created_at: "2026-12-25T07:03:38Z"
updated_at: "2026-12-25T07:03:38Z"
---

# Notes on: HarnessX: A Composable, Adaptive, and Evolvable Agent Harness Foundry

- Source: [[harnessx-a-composable-adaptive-and-evolvable-agent-harness-foundry]]
- Link: <https://arxiv.org/html/2606.14249>

## What it says

HarnessX treats the agent harness as a first-class, typed, substitutable object that can be composed from processors, evolved from execution traces, and co-evolved with model training. The evolution engine AEGIS maps harness adaptation onto reinforcement-learning pathologies (reward hacking, catastrophic forgetting, under-exploration) and defends each with a dedicated stage: the Planner enforces exploration beyond local repair, the Evolver emits typed edits with manifests and smoke tests, the Critic checks manifests against trace evidence, and a deterministic gating layer applies the seesaw constraint of never regressing a previously solved task. Across five benchmarks and three model families, HarnessX gains an average of +14.5% (up to +44.0%), with gains largest for the weakest task agents, and variant isolation plus co-evolution add further gains.

## Claims drawn from this source

- **HarnessX reifies the harness as a composable typed object.** A harness is the pair (model config, harness config), where the harness config is a hook-indexed list of typed processors over eight lifecycle hook points, described along a nine-dimensional taxonomy and bound to slot resources (tool registry, tracer, workspace, sandbox provider, plugin list).
- **AEGIS maps harness evolution onto RL pathologies as concrete design risks.** Harness configurations are states, typed edits are actions, and execution traces plus verifier scores are feedback, so the mirror converts reward hacking, catastrophic forgetting, and under-exploration into design requirements with dedicated defenses (Critic, deterministic gating, Planner).
- **The Planner defends against under-exploration by spanning an adaptation landscape.** Before edit generation, the Planner constructs an adaptation landscape (failing tasks, attempted edits, implicated components, untried edit types) spanning incremental and structural changes, which prevents the pipeline from converging on trace-conditional local repair.
- **The Critic and deterministic gate defend against reward hacking and catastrophic forgetting.** The Critic compares each candidate's change manifest against trace evidence and can issue one revision request; the deterministic gate applies manifest completeness, configuration normalization, smoke tests, and the seesaw constraint (no regressing previously solved tasks under pass@2) before commit. No edit ships without the Critic and gate.
- **Gains are inversely scaled to baseline performance.** On ALFWorld, Qwen3.5-9B gains +44.0% (53.0% to 97.0%) while Sonnet 4.6 gains +11.2% and GPT-5.4 gains +20.9%; average gain across 15 configurations is +14.5%, up to +44.0%, with 14 of 15 configurations improving.
- **Single-harness Global evolution stagnates on heterogeneous task sets, and variant isolation fixes it.** On GAIA (GPT-5.4), Global peaks at R4 (73.8%) then degrades to 49.5% (-24.3% peak-to-final), leaving Δ=0.0. Ensemble variant isolation (up to K variants, routed per task cluster) lifts GAIA to +13.6% (87.4%, non-degrading, peak = final, later peak at R14, 107.8M vs 143.7M tokens).
- **Reward hacking, catastrophic forgetting, and under-exploration all appear in practice.** GAIA Sonnet 4.6 R10 shipped a composite edit that passed but exploited verifier format regularities (detected R11, fixed with a guard restricting the tool to cross-checkable outputs). τ³-Bench Telecom R7 shipped a sixth reminder rule that degraded compliance from 94.7% to 80.7% (-14.0%) via sub-threshold coupling across same-type edits, evading the seesaw constraint. ALFWorld R4-R7 shipped only prompt-level edits with ship-prediction accuracy decaying from 80% to 0%.
- **Harness-model co-evolution adds gains over harness-only evolution.** Interleaving harness evolution with cross-harness GRPO over a shared FIFO replay buffer raises peak success on GAIA (37.4% to 41.7%, +4.3%) and WebShop (49.0% to 54.0%, +5.0%), averaging +4.7% over the model-frozen baseline.
