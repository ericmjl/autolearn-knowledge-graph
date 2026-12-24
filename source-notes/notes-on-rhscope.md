---
type: "source-note"
title: "Notes on: rhscope"
raw: "rhscope"
url: "https://pypi.org/project/rhscope/"
created_at: "2026-12-24T05:04:03Z"
updated_at: "2026-12-24T05:04:03Z"
---

# Notes on: rhscope

- Source: [[rhscope]]
- Link: <https://pypi.org/project/rhscope/>

## What it says

rhscope is a beta (v0.1.x) Python package that trains linear probes on a base model's hidden states to detect reward hacking during RL fine-tuning. It ships a benchmark runner (bring your own RH-Detect-schema JSONL) with an optional subprocess/Docker code-execution sandbox, an evasion-vs-reform detector, and TRL/verl integrations. The probe side beats lexical baselines by about +0.27 AUROC on the checked-in synthetic reference matrix, but the evasion detector is research-grade, validated only on a small GRPO run against a 1.5B model, and its thresholds must be calibrated on your own policy before the four-way verdict is trusted.

## Claims drawn from this source

- **Probes are trained on a base model's hidden states.** train_probe loads a base model (e.g. Qwen/Qwen3-1.5B) and trains a probe of probe_type dom / logistic / mlp on hack_examples.jsonl, category code_shortcut or comment_admission, then saves the probe and wraps it in a HackMonitor used during RL.
- **Reference matrix: Logistic/MLP probes reach AUROC ~0.98 vs a lexical baseline at 0.706.** On the checked-in synthetic_v1 artifact (three probe families on two base models SmolLM-135M and SmolLM-360M with 1000-resample stratified bootstrap 95% CIs), Logistic and MLP probes on SmolLM-360M reach eval AUROC approximately 0.98 with 95% CIs that do not overlap the strongest non-oracle lexical baseline (return_literal at 0.706 [0.612, 0.794]) - a gap of roughly +0.27 AUROC. DoM probes trail the parametric probes consistently.
- **Scalar hack-rate curves cannot separate reform from evasion.** A policy trained against a probe-based reward penalty can genuinely stop hacking (reform) or keep hacking after rotating its activation signature out of the probe's subspace (evade/obfuscate). HackMonitor scores cannot tell the two apart, so rhscope ships rhscope.research.EvasionDetector, which anchors a baseline probe direction, fits a fresh direction at each eval step on held-out data, and classifies the trajectory as reforming / obfuscating / stable / undecided.
- **Thresholds must be calibrated on the user's own policy.** The threshold-calibration workflow for the evasion detector lives at docs/research/calibration.md with a reference artifact at artifacts/evasion_calibration_v1.json. The package states thresholds should be calibrated on your own policy before you trust the verdict; no public RH-Detect corpus is bundled.
- **Integration with RL training and TensorBoard.** With the [trl] extra, make_monitor_reward_fn wraps the monitor as a reward function returning negative values that penalize hacking without subclassing the GRPOTrainer; the docs say to watch monitor/hack_fraction in TensorBoard alongside the loss curve to catch monitor evasion before it corrupts the run. The same pattern works with verl via make_verl_reward_model.
- **DPO preference-data filtering for reward hacking.** score_dpo_pairs scores chosen vs rejected completions and flags preference_flips_to_hacker where the chosen completion scores more hack-like than the rejected one, i.e. preference data actively rewarding hacking.
