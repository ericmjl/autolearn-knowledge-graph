---
type: "source-note"
title: "Notes on: The Marathon of Scientific Reasoning: Robustness of Scientific Agents to Perturbations in Multi-Turn Interactions"
raw: "the-marathon-of-scientific-reasoning-robustness-of-scientific-agents-to-perturbations-in"
url: "https://arxiv.org/html/2609.34537"
created_at: "2026-12-24T13:04:03Z"
updated_at: "2026-12-24T13:04:03Z"
---

# Notes on: The Marathon of Scientific Reasoning: Robustness of Scientific Agents to Perturbations in Multi-Turn Interactions

- Source: [[the-marathon-of-scientific-reasoning-robustness-of-scientific-agents-to-perturbations-in]]
- Link: <https://arxiv.org/html/2609.34537>

## What it says

SciARP converts 620 verified scientific problems from GPQA, SciBench, OlympiadBench, and BixBench v1.5 into interdependent 3-to-13-turn tasks and injects 13 scientifically plausible perturbation types across problem understanding (U), evidence processing (E), reasoning (R), and conclusion formation (C). Clean and perturbed versions of each task are executed as paired live trajectories, and agents are judged on task accuracy (TACC) plus process reliability (information correctness, task progression, reasoning validity). Experiments across eight LLMs from four model families show that perturbations decouple progression from reliability, that clean-task strength does not buy robustness, and that failures often stay latent, propagate, and resist recovery.

## Claims drawn from this source

- **Evidence perturbations decouple task progression from scientific reliability.** Across eight models, evidence perturbations cut TACC by 21.73% on average while task progression fell only 1.23%; under Data and Statistical Evidence Perturbation (E3) all eight models showed TACC degradation of 34.43%-52.66% while TP degraded only 0.85%-3.82%, a silent-failure pattern where the agent keeps advancing despite degraded scientific reliability.
- **Higher clean-task accuracy can mean larger robustness degradation.** GPT-5.6 achieves higher clean TACC than GPT-5.5 (96.41% vs 94.82%) yet degrades more under Invalid Premise Perturbation (E1, 31.06% vs 21.29%), and GPT-5.6 (96.41%) beats Claude Opus 5 (89.07%) clean yet degrades more (31.06% vs 16.91%).
- **Perturbation effects can stay latent across turns.** 74% of E2 and 58% of E3 failures emerge only after at least two subsequent turns, while U1, R1, and R2 manifest immediately in 94%, 82%, and 84% of cases.
- **Self-correction after perturbation-induced failure is rare.** Among effects extending beyond the onset turn, only 17.1% recover while 82.9% persist to the final turn.
- **Reasoning perturbations hurt task success most; conclusion perturbations hurt reliability most.** Reasoning perturbations produce the largest average degradation in TACC (50.69%) and TP (22.81%), whereas conclusion perturbations produce the largest degradation in IC (22.35%) and RV (31.69%).
- **Late and repeated perturbations amplify degradation.** From early to late insertion, average Delta TACC rises for U1 (~3.4% to ~9.6%), U2 (3.7% to 10.9%), and R3 (30.6% to 37.3%); from n=1 to n=3, R1 grows from 59.20% to 76.20% and R3 from 44.78% to 72.47%, while R2 is already severe at n=1 (87.71%).
- **Different perturbation families enter through different dimensions.** IC is affected first for U4 (80%), E1 (76%), and E3 (82%), while R2 first affects RV in 62% of cases, R3 affects TP in 66%, and C1 affects RV in 84%.
