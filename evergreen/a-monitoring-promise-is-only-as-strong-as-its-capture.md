---
type: "evergreen"
title: "A monitoring promise is only as strong as its capture"
created_at: "2026-12-09T04:12:21Z"
updated_at: "2026-12-09T04:12:21Z"
inputs: ["notes-on-reward-hacking-behavior-can-generalize-across-tasks-lesswrong", "prepare-the-reward-hacking-monitor-before-the-update-not-after", "synthetic-trained-reward-hacking-monitors-fail-on-in-the-wild-data"]
provenance_urls: ["https://www.lesswrong.com/posts/Ge55vxEmKXunFFwoe/reward-hacking-behavior-can-generalize-across-tasks", "https://arxiv.org/html/2611.37159v1", "https://arxiv.org/html/2610.10947v1", "https://arxiv.org/html/2606.04923v3", "https://lilianweng.github.io/posts/2024-11-28-reward-hacking/", "https://addyo.substack.com/p/agentic-verification", "https://hamel.dev/blog/posts/evals/", "https://arxiv.org/abs/2407.01502", "https://arxiv.org/abs/2401.07339", "https://arxiv.org/html/2604.23488v1"]
refutation_status: "untested"
answers_questions: ["How does RET's synthetic off-policy monitor training generalize across reward-hacking environments, and what slice size makes slice-like synthetic data trustworthy?"]
links: [{"to": "synthetic-trained-reward-hacking-monitors-fail-on-in-the-wild-data", "rel": "extends", "why": "Note A builds on Note B’s in-the-wild failure finding and adds a new condition/mechanism: the promise is attribution-only and the synthetic-training premise stays unverified until the capture and slice coverage are read."}, {"to": "prepare-the-reward-hacking-monitor-before-the-update-not-after", "rel": "extends", "why": "Note A keeps B's proactive-preparation posture but adds a new condition: the synthetic-training premise is unverified until the capture/generalization numbers and slice coverage are read."}, {"to": "in-the-wild-calibration-benchmarks-make-reward-hacking-monitors-trustworthy", "rel": "extends", "why": "A builds on B's in-the-wild evidence and adds a new condition: the synthetic-training premise remains unverified until the capture behind the generalization numbers is read."}, {"to": "source-stratified-validation-exposes-the-false-positive-gap-in-reward-hacking-monitors", "rel": "extends", "why": "A builds on B’s stratified-validation rule by adding the capture/attribution-only condition and the requirement that generalization numbers remain unverified until the capture and slice coverage are read."}]
---

# A monitoring promise is only as strong as its capture

Agent synthesis

A reward-hacking monitoring promise is only as strong as the capture behind it. A JavaScript-rendered shell confirms the title, the authors and the date, and nothing about the numbers, so a promised transfer of hacking behavior from stale synthetic text to the deployment distribution stays unverified.

According to [[prepare-the-reward-hacking-monitor-before-the-update-not-after|the sampled RET evergreen]], the recipe trains a monitor on synthetic off-policy text elicited by an earlier checkpoint, freezes it, and reads it on the updated model's on-policy generations, carrying the premise that hacking behavior moves across environments. According to [[synthetic-trained-reward-hacking-monitors-fail-on-in-the-wild-data|the in-the-wild note]], that premise fails: probe-based monitors trained on instruction-induced hacking score well on synthetic data and degrade to near-random on naturally emerging hacking, and zero-shot LLM monitors decline the same way. According to [[notes-on-reward-hacking-behavior-can-generalize-across-tasks-lesswrong|the new source]], the promise is attribution-only: the capture proves the title and the authorship, never the transfer numbers.

The honest synthesis: prepare the monitor for the update window, but treat the synthetic-training premise as unverified until the capture behind its generalization numbers is read and the slice coverage is visible. Where the in-the-wild evidence contradicts the synthetic-only recipe, build the monitor on data that resembles deployment, hold the false-positive rate per slice visible, and re-verify after every representation change. The monitor is a hypothesis until the capture is read; the capture is the audit trail for the premise.

## Where it comes from

- [[notes-on-reward-hacking-behavior-can-generalize-across-tasks-lesswrong|Reward hacking behavior can generalize across tasks — LessWrong]]

## What this builds on

- [[prepare-the-reward-hacking-monitor-before-the-update-not-after|Prepare the reward-hacking monitor before the update, not after]]
- [[synthetic-trained-reward-hacking-monitors-fail-on-in-the-wild-data|Synthetic-trained reward-hacking monitors fail on in-the-wild data]]

## How it relates

- Extends [[synthetic-trained-reward-hacking-monitors-fail-on-in-the-wild-data|Synthetic-trained reward-hacking monitors fail on in-the-wild data]]: Note A builds on Note B’s in-the-wild failure finding and adds a new condition/mechanism: the promise is attribution-only and the synthetic-training premise stays unverified until the capture and slice coverage are read.
- Extends [[prepare-the-reward-hacking-monitor-before-the-update-not-after|Prepare the reward-hacking monitor before the update, not after]]: Note A keeps B's proactive-preparation posture but adds a new condition: the synthetic-training premise is unverified until the capture/generalization numbers and slice coverage are read.
- Extends [[in-the-wild-calibration-benchmarks-make-reward-hacking-monitors-trustworthy|In-the-wild calibration benchmarks make reward-hacking monitors trustworthy]]: A builds on B's in-the-wild evidence and adds a new condition: the synthetic-training premise remains unverified until the capture behind the generalization numbers is read.
- Extends [[source-stratified-validation-exposes-the-false-positive-gap-in-reward-hacking-monitors|Source-stratified validation exposes the false-positive gap in reward-hacking monitors]]: A builds on B’s stratified-validation rule by adding the capture/attribution-only condition and the requirement that generalization numbers remain unverified until the capture and slice coverage are read.
