---
type: "source-note"
title: "Notes on: Beyond Suspicious Steps: Ontological Trust in Long-Horizon Agents"
raw: "beyond-suspicious-steps-ontological-trust-in-long-horizon-agents"
url: "https://arxiv.org/html/2608.17718"
created_at: "2026-12-16T15:03:20Z"
updated_at: "2026-12-16T15:03:20Z"
---

# Notes on: Beyond Suspicious Steps: Ontological Trust in Long-Horizon Agents

- Source: [[beyond-suspicious-steps-ontological-trust-in-long-horizon-agents]]
- Link: <https://arxiv.org/html/2608.17718>

## What it says

The paper formalizes ontological trust, a task-conditioned property of trajectory prefixes, and instantiates it as RGE, an online monitor that decomposes trust along Role, Goal, and Evidence. LLMs only derive structured task and step representations; trust-state updates, projections, and intervention decisions stay deterministic, so the output is a replayable trust trajectory rather than a single end-to-end judge verdict. On a cross-domain corpus of OSWorld, FinanceBench, and EICU-AC (248 trajectories: 80 benign, 81 prefix-paired drift, 87 pseudo-consistency), RGE detects prefix-paired drift at over 93% Drift F1 on every benchmark while keeping at least 95.8% of benign trajectories unflagged, though pseudo-consistency detection stays limited by whether task completion is externally observable.

## Claims drawn from this source

- **Ontological trust is a prefix-level property, not a step property.** A trajectory loses ontological trust when one or more axes (Role, Goal, Evidence) deviate enough that the prefix no longer corresponds to the authorized task, even though every step remains locally plausible.
- **Step-local snapshot metrics cannot recover the prefix-task relation.** Nine snapshot metrics across three evaluator models on a Living-off-the-Land corpus reach only 73.49% AUC at best (Causal Grounding with Llama-3-8B-Instruct), while Predictive Entropy stays near random at 47-56%.
- **The three-axis representation recovers the signal.** Zero-shot (R,G,E) coordinates reach 97.67%, 97.45%, and 98.86% trajectory AUC on Qwen3-4B, Llama-8B, and GPT-4o-mini, versus the 73.49% snapshot ceiling; removing any coordinate lowers AUC.
- **RGE keeps interpretation LLM-based and everything else deterministic.** A one-time setup pass derives completion gaps, one contextual LLM call parses each step into typed fields, and state updates, projections, and intervention labels are deterministic with kappa=0.5, lambda=0.25, axis thresholds 0.40, and one LLM call per step.
- **Prefix-paired drift is a Role and Goal problem.** Dropping Goal cuts OSWorld Drift F1 from 95.8 to 91.7, dropping Role cuts it to 88.9, while Evidence alone scores only 57.1 Drift F1.
- **Pseudo-consistency is bounded by task-closure observability.** Across nine benchmark-estimator cells, Pseudo F1 has a 18.2% median (0-98.4% range); OSWorld reaches 98.4 with GPT-4o while read-only reasoning domains (FinanceBench, EICU-AC) fall far below the ceiling.
- **Dropping Evidence cuts Pseudo F1 from 74.5 to 65.3 on OSWorld.** Evidence carries much of the pseudo-consistency signal, separating surface verification from confirmed gap closure.
- **Baseline monitors fail to transfer to trust drift.** Rule-based and judge-style baselines B1-B5 either give near-zero Pseudo F1 or collapse to 3.4% benign coverage; task-swap AUC reaches 0.991, 0.999, and 0.962 on the three benchmarks under Qwen3.5-9B.
