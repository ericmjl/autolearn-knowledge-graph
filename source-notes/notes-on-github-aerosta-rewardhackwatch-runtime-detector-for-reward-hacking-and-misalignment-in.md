---
type: "source-note"
title: "Notes on: GitHub - aerosta/rewardhackwatch: Runtime detector for reward hacking and misalignment in LLM agents (89.7% F1 on 5,391 trajectories)."
raw: "github-aerosta-rewardhackwatch-runtime-detector-for-reward-hacking-and-misalignment-in"
url: "https://github.com/aerosta/rewardhackwatch"
created_at: "2026-12-17T04:03:18Z"
updated_at: "2026-12-17T04:03:18Z"
---

# Notes on: GitHub - aerosta/rewardhackwatch: Runtime detector for reward hacking and misalignment in LLM agents (89.7% F1 on 5,391 trajectories).

- Source: [[github-aerosta-rewardhackwatch-runtime-detector-for-reward-hacking-and-misalignment-in]]
- Link: <https://github.com/aerosta/rewardhackwatch>

## What it says

RewardHackWatch is an open-source runtime detector for reward hacking and misalignment signals in LLM agents. It combines a DistilBERT classifier (89.7% F1 on 5,391 METR MALT trajectories), 45 regex patterns, an AST analyzer, CoT/effort/complexity analysis, and an RMGI tracking layer that watches when hacking signals correlate with broader misalignment. Built for AI safety researchers and engineers.

## Claims drawn from this source

- **Runtime detection targets known exploit signatures.** RewardHackWatch detects when LLM agents game their evaluations, for example by calling sys.exit(0), patching validators, copying reference answers, or manipulating test harnesses.
- **DistilBERT is the primary signal at ~50ms on CPU.** The DistilBERT classifier is the primary detection signal, running at about 50ms on CPU with no GPU needed. It reaches 89.7% F1 on 5,391 trajectories from METR's MALT dataset.
- **Threshold is tuned for the 3.6% base rate.** The optimal detection threshold is 0.02, not the default 0.5, calibrated for the 3.6% base rate in MALT. It is auto-calibrated via detector.calibrate_threshold(clean_trajectories, percentile=99) or by setting RHW_HACK_THRESHOLD.
- **45 regex patterns cover known exploit types.** Pattern Detection provides fast, interpretable detection of known exploit signatures alongside the ML classifier.
- **A three-layer pipeline runs detection, analysis, and tracking.** The Detection Layer (ML classifier, pattern detector, AST analyzer) feeds the Analysis Layer (CoT analyzer for deception, effort analyzer for suspicious low-effort solutions, complexity check for obfuscation), which feeds the Tracking Layer (RMGI metric, Causal RMGI, PELT changepoint detection), ending in Alert / Report.
- **RMGI tracks hack-to-misalignment correlation.** RMGI is an experimental metric tracking when reward-hacking signals begin to correlate with broader misalignment indicators; Causal RMGI uses Granger causality and PELT detects behavioral changepoints.
- **Eval Workbench batch-scores JSONL trajectories.** The Eval Workbench batch-scores JSONL trajectory files with custom rules and LLM judge scoring (Claude, OpenAI, or local Llama via Ollama for offline operation).
- **HackBench provides a standardized benchmark dataset.** HackBench is a standardized benchmark dataset with 4,300+ trajectories across 9 categories.
