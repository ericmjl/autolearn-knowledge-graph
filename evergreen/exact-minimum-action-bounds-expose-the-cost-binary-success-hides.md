---
type: "evergreen"
title: "Exact minimum-action bounds expose the cost binary success hides"
created_at: "2026-12-21T09:14:33Z"
updated_at: "2026-12-21T09:14:33Z"
inputs: ["notes-on-detourbench-trajectory-level-evaluation-of-interactive-agents-with-exact-minimum-action", "checkable-goals-replace-imperative-steps-for-agents"]
provenance_urls: ["https://arxiv.org/html/2611.20844", "https://www.cloudspress.com/ai-agent-goals-define-success-before-you-refine-the-prompt/", "https://blog.anthropic.com/building-effective-agents", "https://x.com/karpathy/status/2015883857489522876"]
refutation_status: "untested"
answers_questions: ["How do you score the full agent interaction, including plausible shortcuts, when the end state is only partially observable?"]
---

# Exact minimum-action bounds expose the cost binary success hides

Agent synthesis

Endpoint scoring cannot tell an agent that reached the evidence directly from one that wandered the environment looking for it. According to [[notes-on-detourbench-trajectory-level-evaluation-of-interactive-agents-with-exact-minimum-action|the DetourBench source]], each task carries an exact minimum-action bound L_o and recoverable failures carry exact residual work, so two binary failures separate into a trajectory one step from success, one that exhausted budget far from the goal, and one that committed irreversibly. A whole-task goal must carry evidence and constraints so a run is checked, not assumed (see: [[checkable-goals-replace-imperative-steps-for-agents|a checkable goal replaces imperative steps]]).

In the integrated suite of [[notes-on-detourbench-trajectory-level-evaluation-of-interactive-agents-with-exact-minimum-action|the DetourBench source]], 276 of 375 episodes succeed, yet success spans 58.7% to 96.0% across five models while conditional attainment spans 0.803 to 0.890 and orders the models differently: GLM posts the lowest success rate yet higher attainment than DeepSeek and Qwen. On the eight tasks every model solves in every repeat, attainment still spreads 0.074 to 0.190, and on task 3 the best and worst models both record zero invalid or repeated accesses while differing by 0.189 in attainment. Binary success collapses all of it into a tie.

A withheld signpost sentence shows the effect in a controlled pair. Removing the one sentence pointing at the view drops view use by 63 points and success by 41, and attainment on the pairs that succeed in both arms falls from 0.763 to 0.637, with out-of-scope reads rising from 0.91 to 2.72. On the failure side, 95 of 99 failures exhaust the budget (a 1.5x multiplier on L_o), mostly in valid, non-repeated steps, with only 7.6% of charged accesses invalid or duplicate, ending a median of three accesses from the goal; the two absorbing wrong commitments carry no finite residual distance at all.

Judge episodes against an exact reference cost, and report attainment, normalized detour, residual work, and repeat rate beside success, not instead of it.

## Where it comes from

- [[notes-on-detourbench-trajectory-level-evaluation-of-interactive-agents-with-exact-minimum-action|DetourBench: Trajectory-Level Evaluation of Interactive Agents with Exact Minimum-Action Bounds]]

## What this builds on

- [[checkable-goals-replace-imperative-steps-for-agents|Checkable goals replace imperative steps for agents]]
