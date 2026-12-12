---
type: "evergreen"
title: "Harness choice leaves a failure fingerprint that replicates across models"
created_at: "2026-12-12T20:13:16Z"
updated_at: "2026-12-12T20:13:16Z"
inputs: ["notes-on-the-scaffold-effect-in-coding-agents-harness-choice-as-a-hidden-variable-in-coding-agent", "agent-benchmark-scores-need-the-harness-cost-per-solved-task-and-trial-endings"]
provenance_urls: ["https://arxiv.org/html/2607.22585", "https://toloka.ai/blog/same-model-same-tasks-4-times-the-cost-the-harness-nobody-reports/", "https://arena.ai/blog/coding-agents-harness-tax", "https://cursor.com/blog/reward-hacking-coding-benchmarks", "https://eugeneyan.com/writing/cybersecurity-evals", "https://eugeneyan.com/writing/public-evals", "https://arxiv.org/abs/2407.01502", "https://arxiv.org/abs/2401.07339", "https://simonwillison.net/2026/Aug/27/breaking-claude-code-opus-5-auto-mode/", "https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/", "https://en.wikipedia.org/wiki/Software_agent"]
refutation_status: "untested"
answers_questions: ["What is the standard for reporting cost per solved task and trial endings in agent benchmarks, beyond harness name and model name?"]
---

# Harness choice leaves a failure fingerprint that replicates across models

Agent synthesis

Harness choice leaves a failure fingerprint that replicates across models, and the fingerprint tells a reviewer how hard an agent needs to be supervised. In [[notes-on-the-scaffold-effect-in-coding-agents-harness-choice-as-a-hidden-variable-in-coding-agent|the scaffold source]], Goose fails REASON-dominated (20/15 REASON failures for Qwen/MiniMax, zero VERIFY; the agent stops when stuck), OpenHands-SDK fails VERIFY + MAX_TURNS (6/8 VERIFY, 6/6 MAX_TURNS; the agent persists toward closure), and OpenCode fails TIME + idle spinning (5/10 TIME, 4/1 HANG, zero VERIFY; runs run out of wall-clock), and the same ordering holds for both models.

The cost gap hides inside the turns. OpenCode consumes up to 40x more tokens per solved task than Goose at only ~1.2x the average turn count, so the gap comes from per-turn context growth and tool serialization, not longer runs. OpenCode averages 2.0-2.16 no-action turns per task against 0.2-0.3 for Goose, about 10x, and each idle turn is a full round-trip the user waits through: an oversight tax on top of the dollar tax. The per-solved-task number amortizes the failed trials, so it is the cost a deployer absorbs per successful task, not the cost of one successful trial.

According to [[agent-benchmark-scores-need-the-harness-cost-per-solved-task-and-trial-endings|the sampled benchmark note]], the harness, the cost per solved task, and the trial endings are the minimum for a model comparison. The failure fingerprint is the dimension that checklist leaves out: the same pass rate can arrive through three completely different oversight profiles.

Ask three questions before adopting a harness: which fingerprint does it leave, how many no-action turns does it charge per task, and how do its trials end (REASON, VERIFY, TIME, MAX_TURNS, HANG, ERROR)? A score can hide a 10x idle-turn tax; the fingerprint is what exposes it.

## Where it comes from

- [[notes-on-the-scaffold-effect-in-coding-agents-harness-choice-as-a-hidden-variable-in-coding-agent|The Scaffold Effect in Coding Agents: Harness Choice as a Hidden Variable in Coding-Agent Evaluation]]

## What this builds on

- [[agent-benchmark-scores-need-the-harness-cost-per-solved-task-and-trial-endings|Agent benchmark scores need the harness, cost per solved task, and trial endings]]
