---
type: "evergreen"
title: "Prepare the reward-hacking monitor before the update, not after"
created_at: "2026-12-01T05:02:22Z"
updated_at: "2026-12-01T05:02:22Z"
inputs: ["notes-on-proactive-monitoring-and-mitigation-of-reward-hacking-in-recursively-improving-ai-via", "source-stratified-validation-exposes-the-false-positive-gap-in-reward-hacking-monitors"]
provenance_urls: ["https://arxiv.org/html/2611.37159v1", "https://arxiv.org/html/2610.10947v1", "https://arxiv.org/html/2606.04923v3", "https://lilianweng.github.io/posts/2024-11-28-reward-hacking/", "https://addyo.substack.com/p/agentic-verification", "https://hamel.dev/blog/posts/evals/", "https://arxiv.org/abs/2407.01502", "https://arxiv.org/abs/2401.07339"]
refutation_status: "mixed"
answers_questions: ["How should reward-hacking monitors be validated on multi-turn tool-use traces with only ~43 examples?"]
links: [{"to": "source-stratified-validation-exposes-the-false-positive-gap-in-reward-hacking-monitors", "rel": "extends", "why": "Note A builds on Note B’s stratified-validation requirement and adds a pre-update, fixed-monitor preparation path plus an earlier behavioral tripwire."}]
status: "disputed"
status_reason: "A says synthetic-trained/proactive monitors inherit a distribution gap and answer the wrong question, while B says pre-update preparation is the strongest/right posture."
status_at: "2026-12-08T08:41:44Z"
disputed_with: ["synthetic-trained-reward-hacking-monitors-fail-on-in-the-wild-data"]
---

# Prepare the reward-hacking monitor before the update, not after

Agent synthesis

A reward-hacking monitor is strongest when it is prepared before the model changes, not re-tuned after.

Pre-update preparation changes the validation problem. [[source-stratified-validation-exposes-the-false-positive-gap-in-reward-hacking-monitors|The stratified-validation evergreen]] says re-verify after every fine-tuning or representation change, because post-training alone moves per-source AUROC and false-positive rates. RET shows a complementary path: train a monitor on synthetic off-policy text elicited by an earlier checkpoint, freeze it, and read it on the updated model's on-policy generations. In [[notes-on-proactive-monitoring-and-mitigation-of-reward-hacking-in-recursively-improving-ai-via|the paper]], that fixed monitor localizes hacking tokens in the updated model with AUROC 0.995, above a linear probe and a difference-of-means baseline trained on the same data, even though no updated-model responses enter fitting. Structured along the same axis, [[source-stratified-validation-exposes-the-false-positive-gap-in-reward-hacking-monitors|the stratified note]]'s hard small-n slice (environment exploitation, at most 43 examples) becomes a target for synthetic slice-like data rather than a hope that a pooled score survives.

The two results are not interchangeable. RET is a response-level detector in one reward-hacking environment, so it says nothing about false-positive rates on multi-turn tool-use traces with thin data. Stratified validation reports what the proactive monitor cannot: which slices are weak. The right posture uses proactive preparation to keep the monitor live across the update window, then stratified false-positive reporting to locate the slices where the fix is needed, with re-verification after every representation change still required. RET also flags that macrostate trajectory similarity to hack-associated clusters rises before the first flagged token, giving a behavioral tripwire earlier than response-level scoring.

Prepare the monitor before the update from synthetic slice-relevant data, keep it fixed through the checkpoint change, hold stratified false-positive rates at the deployment threshold visible, and re-verify after every fine-tuning or representation change (see: [[source-stratified-validation-exposes-the-false-positive-gap-in-reward-hacking-monitors|stratified validation exposes the false-positive gap in reward-hacking monitors]]).

## Where it comes from

- [[notes-on-proactive-monitoring-and-mitigation-of-reward-hacking-in-recursively-improving-ai-via|Proactive Monitoring and Mitigation of Reward Hacking in Recursively Improving AI via Representational Effective Theory]]

## What this builds on

- [[source-stratified-validation-exposes-the-false-positive-gap-in-reward-hacking-monitors|Source-stratified validation exposes the false-positive gap in reward-hacking monitors]]

## How it relates

- Extends [[source-stratified-validation-exposes-the-false-positive-gap-in-reward-hacking-monitors|Source-stratified validation exposes the false-positive gap in reward-hacking monitors]]: Note A builds on Note B’s stratified-validation requirement and adds a pre-update, fixed-monitor preparation path plus an earlier behavioral tripwire.
