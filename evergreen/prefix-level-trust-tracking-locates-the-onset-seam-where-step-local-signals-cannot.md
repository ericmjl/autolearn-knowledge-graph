---
type: "evergreen"
title: "Prefix-level trust tracking locates the onset seam, where step-local signals cannot"
created_at: "2026-12-16T15:13:12Z"
updated_at: "2026-12-16T15:13:12Z"
inputs: ["notes-on-beyond-suspicious-steps-ontological-trust-in-long-horizon-agents", "eval-gates-at-the-onset-seam-not-end-of-run-catch-trajectory-failure"]
provenance_urls: ["https://arxiv.org/html/2608.17718", "https://www.kuaray.tech/en/articles/2026-07-20-AI-coding-agent-failure-trajectories", "https://arxiv.org/html/2605.29442v1", "https://arxiv.org/abs/2401.07339", "https://addyosmani.com/blog/ai-coding-workflow/"]
refutation_status: "untested"
answers_questions: ["How do you locate the onset seam of trajectory drift automatically, without human annotation of the 1,794 trajectories?"]
---

# Prefix-level trust tracking locates the onset seam, where step-local signals cannot

Agent synthesis

Prefix-level trust tracking locates the onset seam of trajectory drift, where step-local signals cannot. The onset-seam lesson from [[eval-gates-at-the-onset-seam-not-end-of-run-catch-trajectory-failure|the gate note]] says the gate belongs where a trajectory first drifts, not at the end of the run. In [[notes-on-beyond-suspicious-steps-ontological-trust-in-long-horizon-agents|the ontological-trust source]], the machinery that finds the seam mechanically runs one LLM call per step, feeding a deterministic state update.

The mechanism separates interpretation from bookkeeping. A setup pass derives task-conditioned completion gaps, each step is parsed once into typed identity, logical, causal, and candidate-resolution fields, and the deterministic state tracks three deviation coordinates for Role, Goal, and Evidence, aggregated over time with a geometric-mean coupling term that activates when all three axes clear a 0.40 axis threshold. An alarm fires when the instantaneous score, the accumulated deviation, or a parser trigger crosses the fixed threshold, with one sensitivity parameter kappa set to 0.5. The output is a replayable trust trajectory whose decisions can be audited through the parsed fields, not a single end-to-end judge verdict.

On a 248-trajectory corpus drawn from OSWorld, FinanceBench, and EICU-AC (80 benign, 81 prefix-paired drift, 87 pseudo-consistency, mean 7.9 steps), RGE clears 93% Drift F1 on every benchmark under GPT-4o and Qwen3.5-9B while leaving at least 95.8% of benign trajectories unflagged. The contrast with step-local signals is stark: nine snapshot metrics across three evaluator models cap at 73.49% AUC, while the zero-shot (R,G,E) coordinates alone reach 97.67%, 97.45%, and 98.86% trajectory AUC. Dropping Goal from OSWorld Drift F1 loses 95.8 to 91.7; dropping Role loses to 88.9.

Pseudo-consistency exposes the limit. Detection is bounded by whether task completion is externally visible, so Pseudo F1 runs at a 18.2% median with a 0 to 98.4% range, leaving read-only reasoning domains (FinanceBench, EICU-AC) below the structural ceiling no matter the monitor. The synthesis is one move: keep the gate at the onset seam, and let a three-axis prefix trust state, not step-local scores, decide where the seam is.

## Where it comes from

- [[notes-on-beyond-suspicious-steps-ontological-trust-in-long-horizon-agents|Beyond Suspicious Steps: Ontological Trust in Long-Horizon Agents]]

## What this builds on

- [[eval-gates-at-the-onset-seam-not-end-of-run-catch-trajectory-failure|Eval gates at the onset seam, not end of run, catch trajectory failure]]
