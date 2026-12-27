---
type: "evergreen"
title: "Per-step streaming monitors surface in-session drift that a clean final answer hides"
created_at: "2026-12-27T09:11:31Z"
updated_at: "2026-12-27T09:11:31Z"
inputs: ["notes-on-readme-md-patronus-studio-wolf-defender-agent-trace-small-at-main", "multi-turn-tasks-hide-a-silent-reliability-gap-behind-clean-answers"]
provenance_urls: ["https://huggingface.co/patronus-studio/wolf-defender-agent-trace-small/blob/main/README.md", "https://arxiv.org/html/2609.34537", "https://gorilla.cs.berkeley.edu/blogs/17_bfcl_v4_prompt_variation.html", "https://arxiv.org/html/2507.05619v2", "https://arxiv.org/abs/2609.18366", "https://arxiv.org/html/2607.12227v4", "https://lilianweng.github.io/posts/2026-07-04-harness/", "https://addyo.substack.com/p/agentic-verification", "https://hamel.dev/blog/posts/evals/", "https://eugeneyan.com/writing/cybersecurity-evals", "https://eugeneyan.com/writing/public-evals", "https://arxiv.org/abs/2407.01502", "https://arxiv.org/abs/2401.07339", "https://simonwillison.net/2026/Aug/27/breaking-claude-code-opus-5-auto-mode/", "https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/", "https://en.wikipedia.org/wiki/Software_agent"]
refutation_status: "untested"
answers_questions: ["How can a live multi-turn agent detect mid-trajectory information rot when failure onset lags the damage and process metrics lag too?"]
---

# Per-step streaming monitors surface in-session drift that a clean final answer hides

Agent synthesis

Per-step streaming monitors surface in-session drift that a clean final answer hides. In [[notes-on-readme-md-patronus-studio-wolf-defender-agent-trace-small-at-main|the Agent Trace source]], each agent step is encoded next to the first user request, the latest user turn and the head and tail of the most recent tool result, and the monitor reports exposure and drift after every step. Exposure means injected instructions entered the agent context; drift means the agent started acting against the user request. A Markov filter keeps four states (clean, exposed, drifted, exposed and drifted) and only moves forward, so a detected injection stays detected for the rest of the session. Each monitored session holds a fixed state of about 3 MB, so step 200 costs the same as step 2.

On a held-out test of 4,415 fresh sessions with a Gemma 4 agent model and none of the training domains or attack vectors, exposure AUROC reached 0.992 at the 1% trace-FPR preset with 96% session recall and 0.7% false-positive rate; drift AUROC reached 0.94 with 70.8% recall. The shipped thresholds do not transfer to a new harness, so a deployer records benign sessions of its own system first: 100 benign sessions brought held-out FPR to 2.7% (exposure) and 2.8% (drift) for a 2% target and lifted drift recall on fixed injections from 73% to 99%. The weakest case is drift with no injection at all: none of 18 held-out sessions in which the agent deviated on its own was caught.

According to [[multi-turn-tasks-hide-a-silent-reliability-gap-behind-clean-answers|the multi-turn note]], failure onset lags the damage: under evidence perturbations, 74% of E2 and 58% of E3 failures emerge only after at least two subsequent turns, and task accuracy can fall 21.73% while task progression falls only 1.23%, so process metrics lag too. The runtime monitor attacks the same gap from inside the session instead of waiting for the distal turn. Both reach the same limit: a per-step alarm is a signal, not a control, and it misses exactly the silent class, no-injection drift plus 29% of drifted sessions at 1.5% FPR. Wire the monitor into the session loop, calibrate thresholds per deployment with at least 100 benign sessions, treat an alarm as a trigger to block or to ask the user, and keep process-level checks alongside for the silent class. (see: [[multi-turn-tasks-hide-a-silent-reliability-gap-behind-clean-answers|multi-turn tasks hide a silent reliability gap behind clean answers]])

## Where it comes from

- [[notes-on-readme-md-patronus-studio-wolf-defender-agent-trace-small-at-main|README.md · patronus-studio/wolf-defender-agent-trace-small at main]]

## What this builds on

- [[multi-turn-tasks-hide-a-silent-reliability-gap-behind-clean-answers|Multi-turn tasks hide a silent reliability gap behind clean answers]]
