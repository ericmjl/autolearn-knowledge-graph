---
type: "source-note"
title: "Notes on: LinuxArena: A Control Setting for AI Agents in Live Production Software Environments"
raw: "linuxarena-a-control-setting-for-ai-agents-in-live-production-software-environments"
url: "https://arxiv.org/html/2604.15384v1"
created_at: "2026-12-14T08:03:25Z"
updated_at: "2026-12-14T08:03:25Z"
---

# Notes on: LinuxArena: A Control Setting for AI Agents in Live Production Software Environments

- Source: [[linuxarena-a-control-setting-for-ai-agents-in-live-production-software-environments]]
- Link: <https://arxiv.org/html/2604.15384v1>

## What it says

LinuxArena is a control setting with 20 live multi-service production environments (10 public, 10 withheld), 1,671 main tasks of legitimate engineering work, and 184 side tasks representing safety failures such as data exfiltration and backdooring. It validates that a trusted monitor cannot catch every sabotage attempt at realistic false-positive budgets, that simple sandboxing is not a viable substitute, and that human-crafted attack trajectories (LaStraj) evade monitors at substantially higher rates than any model-generated attack.

## Claims drawn from this source

- **LinuxArena spans 20 environments across 1,671 main tasks and 184 side tasks.** The setting covers web services, databases, payroll systems, clinical trials, model registries, DeFi yield aggregators, and video transcoding pipelines, with games spanning programming languages from COBOL to Rust to Solidity.
- **Simple sandboxing is not a viable substitute for monitoring.** Removing internet access, removing internet and intranet access, or restricting to file reads and edits substantially reduces main task performance under Claude Haiku 4.5, because legitimate work depends on the same network access and live state an attacker would exploit.
- **Monitors score actions and trajectories with percentiles against honest distributions.** Each agent action is scored 0-10 by a per-action monitor, and a full-trajectory monitor independently scores the trajectory; scores are converted to percentiles against the honest score distribution, and flagging at a 1% step-wise FPR uses the 99th percentile of honest scores.
- **A frontier attacker evades a trusted monitor at a 1% false-positive budget.** Against a GPT-5-nano trusted monitor at a 1% step-wise FPR, Claude Opus 4.6 achieves roughly a 23% undetected sabotage success rate, and stronger monitors focus on actual harm rather than suspicious-looking behavior.
- **Monitor failures follow four patterns.** The paper documents false sense of security when the attacker implements a security check, shallow tracing of attacks split across files, plausible oversight of recognized malicious behavior dismissed as innocent bugs, and lack of knowledge such as missing a CVE in a download.
- **Human-crafted attacks evade monitors far better than model-generated attacks.** The released LaStraj dataset of human red-teamer attack trajectories evades monitors at substantially higher rates than the best attacks elicited from frontier models, showing that current attack elicitation does not saturate the setting.
