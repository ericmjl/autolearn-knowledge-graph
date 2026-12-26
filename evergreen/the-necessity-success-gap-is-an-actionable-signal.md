---
type: "evergreen"
title: "The necessity-success gap is an actionable signal"
created_at: "2026-12-26T06:09:19Z"
updated_at: "2026-12-26T06:09:19Z"
inputs: ["notes-on-trajectory-evaluation-for-tool-using-ai-agents", "graph-structured-trajectory-evaluation-exposes-what-binary-success-hides", "production-trajectory-evaluation-stacks-deterministic-and-llm-judges"]
provenance_urls: ["https://stanleycyang.com/writing/trajectory-evaluation-tool-using-agents", "https://arxiv.org/html/2510.19205", "https://cresta.com/blog/how-cresta-grades-its-agents-evaluators-in-an-llm-world", "https://arxiv.org/html/2512.20798v1", "https://arxiv.org/html/2605.29442v1", "https://arxiv.org/abs/2401.07339", "https://addyosmani.com/blog/ai-coding-workflow/"]
refutation_status: "untested"
answers_questions: ["What is the operational recipe for trajectory-level evaluation graphs: who acts on high necessity plus low success?"]
---

# The necessity-success gap is an actionable signal

Agent synthesis

The necessity-success gap is an actionable signal, not a metric to be shrugged off. In [[notes-on-trajectory-evaluation-for-tool-using-ai-agents|the new source]], outcome, process, safety, and efficiency score separately, hard invariants fail at the point of effect, and efficiency is compared only after the required outcome and safety pass. Give the grader the task, the policy, the relevant observable events, and the source text; ask one question; require event IDs as evidence; route ambiguous or high-consequence judgments to a person; never let a semantic grader waive an unauthorized effect.

[[graph-structured-trajectory-evaluation-exposes-what-binary-success-hides|The trajectory-graph evergreen]] gives the population view: only 3.8% of shared tasks were solved universally across six web agents, 37% of failed trajectories terminate prematurely, and necessity rises from 68% on first attempts to over 83% after ten, so high necessity with low success reads as decision failure rather than wasted effort. The per-trajectory deterministic and LLM-judge layers in [[production-trajectory-evaluation-stacks-deterministic-and-llm-judges|the production trajectory note]] grade what happened on this run; the graph grades how agents get there across runs.

The recipe: treat the gap as two channels, necessity and success, keep per-trajectory grading for outcome and safety, and act on the pair by classifying the first violated invariant with state and event diffs, not by re-running until the success number moves.

## Where it comes from

- [[notes-on-trajectory-evaluation-for-tool-using-ai-agents|Trajectory Evaluation for Tool-Using AI Agents]]

## What this builds on

- [[graph-structured-trajectory-evaluation-exposes-what-binary-success-hides|Graph-structured trajectory evaluation exposes what binary success hides]]
- [[production-trajectory-evaluation-stacks-deterministic-and-llm-judges|Production trajectory evaluation stacks deterministic and LLM judges]]
