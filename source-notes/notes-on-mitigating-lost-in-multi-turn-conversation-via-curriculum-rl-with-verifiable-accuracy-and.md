---
type: "source-note"
title: "Notes on: Mitigating Lost in Multi-turn Conversation via Curriculum RL with Verifiable Accuracy and Abstention Rewards"
raw: "mitigating-lost-in-multi-turn-conversation-via-curriculum-rl-with-verifiable-accuracy-and"
url: "https://arxiv.org/html/2510.18731"
created_at: "2027-01-01T09:02:29Z"
updated_at: "2027-01-01T09:02:29Z"
---

# Notes on: Mitigating Lost in Multi-turn Conversation via Curriculum RL with Verifiable Accuracy and Abstention Rewards

- Source: [[mitigating-lost-in-multi-turn-conversation-via-curriculum-rl-with-verifiable-accuracy-and]]
- Link: <https://arxiv.org/html/2510.18731>

## What it says

The authors propose Curriculum RL with Verifiable Accuracy and Abstention Rewards (RLAAR), a training framework that teaches models to judge solvability of a question at each turn and abstain when context is insufficient, instead of answering prematurely. RLAAR uses on-policy multi-turn rollouts with three modes (Solvable-Single, Solvable-Multi, Unsolvable-Multi), a mixed verifiable reward (accuracy reward for correct answers, abstention reward for correctly abstaining), and a competence-gated curriculum that starts with single-turn problems and increases shard count only after the moving-average reward clears a threshold ratio of the Stage 1 baseline. On math and code benchmarks, RLAAR lifts the LiC score from 62.6% to 75.1% and calibrated abstention from 33.5% to 73.4%, with math reaching about 0.9 LiC.

## Claims drawn from this source

- **RLAAR uses on-policy multi-turn rollouts, not static trajectories.** In each training step the framework simulates an entire conversation, with the model's generated response at any turn becoming part of the state for the next turn, so the model explores every turn and learns from the downstream consequences of its intermediate actions.
- **A mixed verifiable reward teaches solvability judgment.** The accuracy reward (r_acc) is 1 for a correct final answer and 0 otherwise; the abstention reward (r_abs) is 1 when the terminal action contains the predefined abstention string and 0 otherwise. The combination makes abstention a valuable action, shifting the model from guess-and-check to information-gathering.
- **The three rollout modes cover easy and hard cases.** Solvable-Single gives the full question in one turn; Solvable-Multi reveals K shards sequentially and rewards the final answer; Unsolvable-Multi reveals M of K shards and is trained to abstain. Unsolvable-Multi is used with abstention ratio m (default 0.1).
- **The curriculum gates difficulty on a moving-average reward threshold.** Stage 1 trains only on Solvable-Single and records the moving-average reward r0; Stage 2 raises shard count K (starting at 2) only when the current moving-average reward exceeds rho times r0; Stage 3 samples K randomly between 1 and K_max (default 5). rho=0.8 is the default, with rho=1 getting stuck over 1000 steps and rho=0.9 similar to 0.8 in performance but needing more steps.
- **LiC and abstention scores improve substantially at default settings.** Baseline Qwen3-8B, Qwen3-1.7B and Qwen2.5-7B-Instruct move from LiC 62.6% to 75.1% and abstention 33.5% to 73.4%; models reach LiC ~0.9 on math. The abstention ratio ablation shows m=0.5 gives 64.3% abstain but overfits abstention and hurts performance.
- **Abstention is evaluated with an LLM-as-judge, not string matching.** Training uses a predefined Abstain string for rewards, but evaluation uses GPT-4o to judge semantic abstention intent, with human validation agreement of 0.92 for the Qwen2.5-7B baseline and 0.97 for RLAAR on 100 math examples.
- **The LiC metric itself rewards premature answering.** LiC score is Accuracy(Sharded)/Accuracy(Concatenated), which encourages the model to answer every turn; the authors add the Abstain Score as a more interpretable, human-facing metric.
- **Experiments are limited to math and code.** The authors note that most experiments are on math (GSM8K) and code (Eurus subset of TACO, Codecontests, Codeforces and apps) datasets; extending RLAAR to open-domain or knowledge-intensive dialogues and multi-agent collaboration remains future work.
