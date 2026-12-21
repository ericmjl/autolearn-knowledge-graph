---
type: "source-note"
title: "Notes on: Pairing Matters: Performance, Failures, and Efficiency in Lightweight Coding Agents"
raw: "pairing-matters-performance-failures-and-efficiency-in-lightweight-coding-agents"
url: "https://arxiv.org/html/2610.32131"
created_at: "2026-12-21T03:02:58Z"
updated_at: "2026-12-21T03:02:58Z"
---

# Notes on: Pairing Matters: Performance, Failures, and Efficiency in Lightweight Coding Agents

- Source: [[pairing-matters-performance-failures-and-efficiency-in-lightweight-coding-agents]]
- Link: <https://arxiv.org/html/2610.32131>

## What it says

Pairing Matters investigates how harness and model choice interact for lightweight, self-hosted coding agents. The authors run a controlled full-factorial evaluation of six open-source harnesses (OpenCode, OpenHands, mini-SWE-agent, SWE-agent, AutoCodeRover, Agentless) across three lightweight coding models (Qwen3-Coder-Next, GLM-4.7-Flash, Devstral-Small), attempting the same 100 SWE-bench Verified tasks under common serving, metering, and grading conditions for 1,800 graded runs. The key finding: for the same model, resolution rates differ by up to 44 percentage points across harnesses, harness rankings do not transfer consistently across models, failure mechanisms vary across pairings, and charged tokens per resolved task vary by more than 20-fold even among model-directed loop harnesses.

## Claims drawn from this source

- **Harness selection moves resolution rate by up to 44 percentage points for the same model.** Across 18 pairings of six harnesses with three lightweight models over 100 SWE-bench Verified tasks (1,800 graded runs), resolution rates differ by up to 44 percentage points across harnesses for a fixed model.
- **Harness rankings do not transfer across models.** The harness that wins for one lightweight model does not win for another, so selection on a single model mispredicts the ranking on any other.
- **Failures are pairing-dependent, not model-intrinsic.** The authors apply a taxonomy of five behavioural failure mechanisms to 1,100 unsuccessful runs and find substantial differences across harness-model pairings; a model's dominant failure modes under one harness need not dominate under another.
- **Token efficiency varies more than 20-fold across pairings.** Even among model-directed loop harnesses, charged tokens per resolved task vary by more than 20-fold.
- **Existing leaderboards barely report lightweight self-hosted pairings.** An audit of 324 submissions across six tracks of the August 2026 SWE-bench archive found at least 223 reporting proprietary models and only five reporting off-the-shelf models under 100B total parameters with established agent harnesses, all fixing a single harness-model configuration.
- **Practitioners should test alternative harnesses before ruling out a model and alternative models before ruling out a harness.** The authors recommend using both resolution rate and the tasks resolved on the intended workload to guide selection, budgeting against resolved tasks, assessing token efficiency empirically, and using pairing-specific failure evidence to prioritize improvements to progress control, fault localization, and validation.
