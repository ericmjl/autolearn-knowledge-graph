---
type: "evergreen"
title: "Thresholds follow performance, not alarms"
created_at: "2026-12-27T12:09:25Z"
updated_at: "2026-12-27T12:09:25Z"
inputs: ["notes-on-autonomous-concept-drift-threshold-determination", "static-eval-thresholds-decay-self-calibrating-eval-recommends-adjustments-for-human"]
provenance_urls: ["https://www.alphaxiv.org/abs/2511.09953", "https://iris-eval.com/blog/self-calibrating-eval", "https://hamel.dev/blog/posts/decision-model-evals/", "https://hamel.dev/blog/posts/evals/", "https://arxiv.org/abs/2407.01502", "https://agility-at-scale.com/ai/generative/continuous-evaluation-and-drift-monitoring/", "https://www.endorlabs.com/learn/why-evals-are-the-missing-layer-in-integration-testing", "https://eugeneyan.com/writing/public-evals", "https://arxiv.org/abs/2401.07339"]
refutation_status: "untested"
answers_questions: ["What is the practical rule for re-baselining eval thresholds when an endpoint switch shifts the input distribution, and who approves the change fast enough to act on a failure spike?"]
---

# Thresholds follow performance, not alarms

Agent synthesis

Thresholds drift with the input distribution and the model, so a gate set at launch stops meaning what it meant. A fixed alarm is the wrong instrument: the fix is a comparison phase, where a detector runs K parallel candidates after a signal and adopts the threshold whose strategy accumulates the best performance. In [[notes-on-autonomous-concept-drift-threshold-determination|the DTD source]], the early-drift, reactive, and false-alarm candidates set different thresholds (S_{t-1}, the current alarm, S_t + eta) and the winner is picked on performance, not on statistical alarm strength, and the method works as a drop-in on any existing detector in linear cost.

The human still owns the verdict. In [[static-eval-thresholds-decay-self-calibrating-eval-recommends-adjustments-for-human|the threshold note]], the eval advisor recommends threshold changes for human approval, because auto-tuning without approval can mask real quality degradation by silently loosening standards. The synthesis is a division of labor: the comparison phase measures what to do, the human owns the move. When the failure rate changes, ask whether the agent got worse or the instrument moved, attribute the spike with drift evidence such as a model endpoint switch, and approve the move with the accumulated-performance evidence in hand.

Run the comparison phase on every detection signal, ship the recommendation with the performance delta and the drift attribution, and keep a person in the loop before the threshold moves. That closes the gap between a launch-day bar and a live instrument, keeping both halves of the question honest (see: [[notes-on-autonomous-concept-drift-threshold-determination|a dynamic threshold beats a fixed alarm when the distribution moves]]).

## Where it comes from

- [[notes-on-autonomous-concept-drift-threshold-determination|Autonomous Concept Drift Threshold Determination]]

## What this builds on

- [[static-eval-thresholds-decay-self-calibrating-eval-recommends-adjustments-for-human|Static eval thresholds decay; self-calibrating eval recommends adjustments for human approval]]
