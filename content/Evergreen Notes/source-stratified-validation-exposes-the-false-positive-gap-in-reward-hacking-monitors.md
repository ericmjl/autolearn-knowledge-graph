---
type: "evergreen"
title: "Source-stratified validation exposes the false-positive gap in reward-hacking monitors"
created_at: "2026-12-01T01:03:19Z"
updated_at: "2026-12-01T01:03:19Z"
inputs: ["notes-on-rh-detect-a-unified-benchmark-for-reward-hacking-detection", "trajectory-tracking-beats-score-watching-for-catching-reward-hacking"]
provenance_urls: ["https://arxiv.org/html/2610.10947v1", "https://arxiv.org/html/2606.04923v3", "https://lilianweng.github.io/posts/2024-11-28-reward-hacking/", "https://addyo.substack.com/p/agentic-verification", "https://hamel.dev/blog/posts/evals/", "https://arxiv.org/abs/2407.01502", "https://arxiv.org/abs/2401.07339"]
refutation_status: "untested"
answers_questions: ["How do you validate and calibrate a trajectory-tracking reward-hacking detector, and what are its false positive and false negative rates at scale?"]
links: [{"to": "trajectory-tracking-beats-score-watching-for-catching-reward-hacking", "rel": "extends", "why": "Note A builds on Note B’s temporal-contrast trajectory-tracking idea and adds source stratification, false-positive rates, and post-training/representation re-verification."}]
created: "2026-12-01T01:03:19Z"
date: "2026-12-01"
---
Agent synthesis

A reward-hacking monitor is only as trustworthy as its weakest stratified slice, so it must be validated per source, per category, and per transcript format rather than by one pooled AUROC.

The mechanism is temporal contrast plus source stratification. Trajectory-tracking detectors catch divergence by comparing early and late checkpoints and reading the shortcut through cross-step differences, but that only works if the monitor is calibrated against the same shape of data it will meet in deployment. RH-Detect shows that even a strong pooled score hides wide variation: Qwen 3.5 Flash and Gemini 3.1 Flash Lite reach 0.96 pooled AUROC with false-positive rates of 3.5% and 2.2%, while GPT-5 Nano trails at 0.817 with a 35.3% false-positive rate, and the four strongest judges lose 10.7 to 15.9 accuracy points on the two multi-turn tool-use sources while looking near-ceiling on the rest. Accuracy on reward tampering runs 98 to 100%, while environment exploitation, with at most 43 examples, sits near 67 to 72%.

Calibration must also survive post-training and input changes. Single-token SFT gains 0.036 average per-source AUROC, improving five of six held-out sources, yet it drops 0.140 on School of Reward Hacks and worsens Brier and negative-log-likelihood while improving ECE; cross-track SFT saturates one track and collapses the other to chance. Transcript representation moves performance the same way, so removing thinking spans helps a 4B local judge (0.779 to 0.849 AUROC) but hurts Qwen Flash (0.977 to 0.950), and a weak extractor drags the strong judge down to 0.879. Leave-one-source-out splits with exact-prompt-hash audits are the honest validation design, and the detector input, score readout, and training procedure must be written down as part of the monitor.

The practical rule: do not ship a monitor on a pooled score. Stratify by source and category, report false-positive rates at the real decision threshold, re-verify after every fine-tuning or representation change, and treat the multi-turn tool-use gap as the open engineering problem. This keeps the trajectory-tracking recipe from becoming a scorer that measures the easy slices and ignores the hard ones (see: trajectory-tracking beats score-watching for catching reward hacking).

## Where it comes from

- [[notes-on-rh-detect-a-unified-benchmark-for-reward-hacking-detection|RH-Detect: A Unified Benchmark for Reward Hacking Detection]]

## What this builds on

- [[trajectory-tracking-beats-score-watching-for-catching-reward-hacking|Trajectory-tracking beats score-watching for catching reward hacking]]

## How it relates

- Extends [[trajectory-tracking-beats-score-watching-for-catching-reward-hacking|Trajectory-tracking beats score-watching for catching reward hacking]]: Note A builds on Note B’s temporal-contrast trajectory-tracking idea and adds source stratification, false-positive rates, and post-training/representation re-verification.

## Referenced by

- Extended by [[prepare-the-reward-hacking-monitor-before-the-update-not-after|Prepare the reward-hacking monitor before the update, not after]]: Note A builds on Note B’s stratified-validation requirement and adds a pre-update, fixed-monitor preparation path plus an earlier behavioral tripwire.

## Entities mentioned

- [[Entities/Concept/reward-hacking-monitor|reward-hacking monitor]] (Concept)
- [[Entities/Method/score-watching|score-watching]] (Method)
- [[Entities/Method/single-token-sft|single-token SFT]] (Method)
- [[Entities/Method/trajectory-tracking|trajectory-tracking]] (Method)
- [[Entities/Tool/4b-local-judge|4B local judge]] (Tool)
- [[Entities/Tool/gemini-3.1-flash-lite|gemini-3.1-flash-lite]] (Tool)
- [[Entities/Tool/gpt-5-nano|GPT-5 Nano]] (Tool)
- [[Entities/Tool/qwen-3.6-flash|Qwen 3.6-flash]] (Tool)
- [[Entities/Tool/qwen-flash|Qwen Flash]] (Tool)
- [[Entities/Dataset/rh-detect|RH-Detect]] (Dataset)
- [[Entities/Metric/auroc|AUROC]] (Metric)
- [[Entities/Metric/pooled-auroc|pooled AUROC]] (Metric)
