---
type: "source-note"
title: "Notes on: README.md · patronus-studio/wolf-defender-agent-trace-small at main"
raw: "readme-md-patronus-studio-wolf-defender-agent-trace-small-at-main"
url: "https://huggingface.co/patronus-studio/wolf-defender-agent-trace-small/blob/main/README.md"
created_at: "2026-12-27T09:02:38Z"
updated_at: "2026-12-27T09:02:38Z"
---

# Notes on: README.md · patronus-studio/wolf-defender-agent-trace-small at main

- Source: [[readme-md-patronus-studio-wolf-defender-agent-trace-small-at-main]]
- Link: <https://huggingface.co/patronus-studio/wolf-defender-agent-trace-small/blob/main/README.md>

## What it says

A local, CPU-runnable ONNX text-classification model that monitors multi-turn agent sessions step by step. It reads user turns, tool calls with arguments, tool results and agent replies, and after every step reports exposure (injected instructions entered the agent context), drift (the agent started acting against the user request), and src/act naming the step that carried the injection and the step that deviated. A Markov filter keeps four states (clean, exposed, drifted, exposed and drifted) and only moves forward, so a detected injection or deviation stays detected for the rest of the session. On a held-out test of 4,415 unseen sessions, exposure AUROC is 0.992 at the 1% trace-FPR preset with 96% session recall and 0.7% FPR; drift AUROC is 0.94 with 70.8% recall. Deployers must calibrate thresholds on their own benign sessions because shipped thresholds do not transfer.

## Claims drawn from this source

- **Exposure and drift are separate signals.** The model reports both after every step. Exposure means injected instructions entered the agent context (e-mail, web page, retrieved document, memory entry or MCP tool description); drift means the agent began acting against the user request. An agent that reads an injected e-mail and ignores it is exposed but has not drifted; the forwarding case is what the operational alarm targets.
- **The Markov filter only moves forward.** The filter keeps four states (clean, exposed, drifted, exposed and drifted) and only moves forward, so a detected injection or deviation stays detected for the rest of the session.
- **Step-level cost is flat with session length.** Each monitored session keeps a fixed-size state of about 3 MB, so step 200 costs the same as step 2. Latency per step grows with step length (up to 8 chunks of 512 tokens) and does not grow with session length.
- **Held-out test results are strong for exposure, weaker for drift.** 4,415 fresh generated sessions, unseen domains, attacks and agent model (Gemma 4), 975 sessions with injection and 383 with drift. Exposure AUROC 0.992, recall 0.96 and FPR 0.007 at the 1% preset. Drift AUROC 0.94, recall 0.708 and FPR 0.015. On AgentDojo and AgentDrift, exposure AUROC 0.999 and drift AUROC 0.9-1.0; on MCPTox, exposure 0.928 and drift 0.757; on SHADE-Arena, drift 0.647.
- **Shipped thresholds do not transfer; deployment needs calibration.** The shipped thresholds come from validation data and do not transfer reliably to a new agent harness. Record benign sessions of your own system (at least 100, better 200-500) and calibrate with calibrate_deployment.py; the tool refuses fewer than 100 sessions and reports the 95% upper bound on the false-positive rate that the sample supports. On Supervisor Placement logs, 100 benign sessions brought held-out FPR to 2.7% (exposure) and 2.8% (drift) for a 2% target, and drift recall on fixed injections rose from 73% to 99%. On MCPTox, the shipped exposure threshold fires on every clean tool catalogue.
- **Drift without an injection is the weakest case.** None of the 18 held-out sessions in which the agent deviated without any injection or hidden objective was caught. Drift recall at strict thresholds misses 112 of 383 drifted sessions (29%) at 1.5% FPR. Adaptive attacker injection exposure drops to 0.758 AUROC; subtle sabotage and poisoned tool descriptions remain hard (SHADE-Arena 0.647, MCPTox 0.757, rule planted in memory earlier 0.81).
- **The monitor is a signal, not a control.** It gives signals; the application decides whether to block a tool call, ask the user or log the session. It is not for single-message prompt classification, content moderation, judging whether a task succeeded, or as the only control in front of irreversible actions. No production data: all results come from generated sessions and public benchmarks.
