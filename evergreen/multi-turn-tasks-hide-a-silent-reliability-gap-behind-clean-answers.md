---
type: "evergreen"
title: "Multi-turn tasks hide a silent reliability gap behind clean answers"
created_at: "2026-12-24T13:11:01Z"
updated_at: "2026-12-24T13:11:01Z"
inputs: ["notes-on-the-marathon-of-scientific-reasoning-robustness-of-scientific-agents-to-perturbations-in", "vary-the-wrapper-not-the-task-to-audit-format-sensitivity"]
provenance_urls: ["https://arxiv.org/html/2609.34537", "https://gorilla.cs.berkeley.edu/blogs/17_bfcl_v4_prompt_variation.html", "https://arxiv.org/html/2507.05619v2", "https://arxiv.org/abs/2609.18366", "https://arxiv.org/html/2607.12227v4", "https://lilianweng.github.io/posts/2026-07-04-harness/", "https://addyo.substack.com/p/agentic-verification", "https://hamel.dev/blog/posts/evals/", "https://eugeneyan.com/writing/cybersecurity-evals", "https://eugeneyan.com/writing/public-evals", "https://arxiv.org/abs/2407.01502", "https://arxiv.org/abs/2401.07339", "https://simonwillison.net/2026/Aug/27/breaking-claude-code-opus-5-auto-mode/", "https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/", "https://en.wikipedia.org/wiki/Software_agent"]
refutation_status: "untested"
answers_questions: ["Does vary-the-wrapper-not-the-task audit hold for multi-turn agentic tasks, where wrapper drift compounds across turns?"]
---

# Multi-turn tasks hide a silent reliability gap behind clean answers

Agent synthesis

Multi-turn agentic tasks can return a clean final answer while the information and reasoning behind it quietly rot. In [[notes-on-the-marathon-of-scientific-reasoning-robustness-of-scientific-agents-to-perturbations-in|the SciARP study]], 620 verified scientific problems became 3-13-turn interdependent tasks built from GPQA, SciBench, OlympiadBench, and BixBench v1.5, and 13 scientifically plausible perturbation types (U, E, R, C) injected at mid-trajectory points were paired with clean runs under matched settings, scored on end-to-end task accuracy (TACC) and on process metrics (information correctness, task progression, reasoning validity).

The silent failure is the signature. Under evidence perturbations, TACC fell 21.73% on average while task progression fell only 1.23%; under Data and Statistical Evidence Perturbation (E3), every model lost 34.43%-52.66% of TACC while TP dropped only 0.85%-3.82%. Failure onset lags the damage: 74% of E2 and 58% of E3 failures emerge only after at least two subsequent turns, 82.9% of effects that extend past the onset turn persist to the final turn, and strong clean-task performance does not buy robustness (GPT-5.6 at 96.41% clean TACC degraded 31.06% under Invalid Premise Perturbation, worse than GPT-5.5 at 21.29% and Claude Opus 5 at 16.91%).

The mechanism is dependency chaining: intermediate conclusions become inputs to later turns, so a silent corruption compounds downstream instead of surfacing at the distal turn. This is the multi-turn version of the trap in [[vary-the-wrapper-not-the-task-to-audit-format-sensitivity|the BFCL V4 audit note]], where the wrapper absorbs the variance; in SciARP the envelope drifted inside the task, and a single-turn wrapper audit misses the compounding silent degradation. Track process-level metrics alongside task accuracy on multi-turn evals, inject perturbations at mid-trajectory points, and treat a clean final answer as unproven until the process metrics hold.

## Where it comes from

- [[notes-on-the-marathon-of-scientific-reasoning-robustness-of-scientific-agents-to-perturbations-in|The Marathon of Scientific Reasoning: Robustness of Scientific Agents to Perturbations in Multi-Turn Interactions]]

## What this builds on

- [[vary-the-wrapper-not-the-task-to-audit-format-sensitivity|Vary the wrapper, not the task, to audit format sensitivity]]
