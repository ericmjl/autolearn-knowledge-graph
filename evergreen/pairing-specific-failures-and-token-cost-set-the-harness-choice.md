---
type: "evergreen"
title: "Pairing-specific failures and token cost set the harness choice"
created_at: "2026-12-21T03:13:03Z"
updated_at: "2026-12-21T03:13:03Z"
inputs: ["notes-on-pairing-matters-performance-failures-and-efficiency-in-lightweight-coding-agents", "harness-rankings-do-not-transfer-across-models"]
provenance_urls: ["https://arxiv.org/html/2610.32131", "https://composio.dev/bench/research/agent-harness-benchmark", "https://arena.ai/blog/coding-agents-harness-tax", "https://cursor.com/blog/reward-hacking-coding-benchmarks", "https://eugeneyan.com/writing/cybersecurity-evals", "https://eugeneyan.com/writing/public-evals", "https://arxiv.org/abs/2407.01502", "https://arxiv.org/abs/2401.07339", "https://simonwillison.net/2026/Aug/27/breaking-claude-code-opus-5-auto-mode/", "https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/", "https://en.wikipedia.org/wiki/Software_agent"]
refutation_status: "untested"
answers_questions: ["When harness rankings don't transfer across models, how should an operator choose a harness for a new model without re-running the full suite?"]
---

# Pairing-specific failures and token cost set the harness choice

Agent synthesis

A harness is chosen for a pairing, not for a model: for the same lightweight coding model, resolution rates differ by up to 44 percentage points across six open-source harnesses, failure mechanisms shift across pairings, and charged tokens per resolved task vary by more than 20-fold, so no ranking fixed on one model predicts the next.

According to [[notes-on-pairing-matters-performance-failures-and-efficiency-in-lightweight-coding-agents|the Pairing Matters source]], a controlled full-factorial sweep of six harnesses (OpenCode, OpenHands, mini-SWE-agent, SWE-agent, AutoCodeRover, Agentless) across three lightweight coding models ran 1,800 graded runs over the same 100 SWE-bench Verified tasks. The resolution rate moved by up to 44 points across harnesses for a fixed model, and harness rankings did not transfer across models. A taxonomy of five behavioural failure mechanisms applied to 1,100 unsuccessful runs found pairing-dependent failure profiles: a harness can attenuate, amplify, or redirect a model's dominant failure tendency. Charged tokens per resolved task varied by more than 20-fold even among model-directed loop harnesses.

The failure-mechanism dimension and the size of the token swing extend [[harness-rankings-do-not-transfer-across-models|the rankings note]], whose method holds the model fixed and measures cost and success. An audit of 324 August 2026 SWE-bench archive records in [[notes-on-pairing-matters-performance-failures-and-efficiency-in-lightweight-coding-agents|the Pairing Matters source]] found at least 223 proprietary-model submissions and only five off-the-shelf submissions under 100B parameters, all locked to one fixed harness-model configuration.

Pick the harness for the model you actually run, on the tasks you actually ship, and budget against resolved tasks instead of assuming lightweight models are token-efficient (see: [[harness-rankings-do-not-transfer-across-models|harness rankings do not transfer across models]]).

## Where it comes from

- [[notes-on-pairing-matters-performance-failures-and-efficiency-in-lightweight-coding-agents|Pairing Matters: Performance, Failures, and Efficiency in Lightweight Coding Agents]]

## What this builds on

- [[harness-rankings-do-not-transfer-across-models|Harness rankings do not transfer across models]]
