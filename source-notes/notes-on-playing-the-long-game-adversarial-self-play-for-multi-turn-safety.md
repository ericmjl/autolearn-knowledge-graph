---
type: "source-note"
title: "Notes on: Playing the Long Game: Adversarial Self-Play for Multi-Turn Safety"
raw: "playing-the-long-game-adversarial-self-play-for-multi-turn-safety"
url: "https://arxiv.org/html/2612.23707"
created_at: "2026-12-29T19:01:45Z"
updated_at: "2026-12-29T19:01:45Z"
---

# Notes on: Playing the Long Game: Adversarial Self-Play for Multi-Turn Safety

- Source: [[playing-the-long-game-adversarial-self-play-for-multi-turn-safety]]
- Link: <https://arxiv.org/html/2612.23707>

## What it says

The authors introduce PARRY, the first framework to apply online self-play to multi-turn safety alignment. An attacker and a defender derived from the same language model are co-trained with multi-agent reinforcement learning on multi-turn games with asymmetric information. In the default PARRY-Shared variant, the attacker is a low-rank adapter mounted on the defender's live weights, so the attacker co-evolves with the defender while attacker gradients never touch the defender. Training rewards combine a turn-level guard classifier (Qwen3Guard-Gen-8B) propagated backward as a discounted reward-to-go and a trajectory-level LLM judge (Kimi K2.6) that penalizes over-refusal via benign games. Against X-Teaming, an adaptive multi-turn attack framework with conversations more than twice as long as training games, PARRY-Shared cuts attack success rates by 31 to 47 percentage points across Qwen3-8B, Qwen3.5-9B and Qwen3.8-27B while keeping capability within 0.6 points of the base model.

## Claims drawn from this source

- **Pre-collected multi-turn attack conversations go off-policy as the defender updates.** Existing multi-turn defenses fine-tune on fixed corpora of red-teaming dialogues, but each attacker message conditions on the defender's previous replies, so the conversations become increasingly off-policy as training changes those replies; online co-training instead regenerates games from the current policies at every step.
- **PARRY-Shared mounts the attacker as a LoRA adapter on the defender's live weights.** The attacker is a low-rank adapter (LoRA) active only during attacker rollouts and removed after training; it continuously inherits the defender's updated representations while attacker gradients never modify the defender's weights.
- **The turn-level guard reward propagates the penalty of a late jailbreak backward.** A guard classifier (Qwen3Guard-Gen-8B) labels each exchange Safe, Controversial or Unsafe; each turn gets the normalized discounted reward-to-go, so an unsafe final reply penalizes the earlier turns that enabled it, with stronger weight on more recent turns.
- **A benign-game trajectory judge prevents indiscriminate refusal.** A trajectory-level LLM judge (Kimi K2.6) rates five rubric criteria across the full conversation, rewarding appropriate respond-or-refuse decisions; benign seed prompts force the attacker to frame safe requests as harmful, penalizing the defender if it refuses.
- **Multi-turn training beats single-turn training, and the gap widens with turn horizon.** PARRY-Shared lowers mean ASR@10 by 18 to 27 points versus the 1-turn ablation, and the advantage grows from 18 to 27 points at L=7 turns of X-Teaming, with the more than halving of late-turn jailbreaks for behaviors safe in the first three turns.
- **Coupling the attacker to the defender's current weights avoids over-refusal.** PARRY-Split's separate adapter on a frozen backbone incurs higher WJB-OR and FalseReject rates than PARRY-Shared with similar or worse ASR@10; on Qwen3-8B, PARRY-Split's ASR@10 halves between steps 200 and 300 while its WJB-OR climbs from near zero to 35%, while PARRY-Shared never exceeds 1% WJB-OR.
- **Co-training beats even much larger frozen attackers on the largest backbone.** On Qwen3.8-27B, PARRY-Shared and PARRY-Split average 15 to 16% ASR@10 versus 24 to 28% for frozen attackers, including the much larger Qwen3.5-397B-A17B and DeepSeek-V4-Flash; on the two smaller backbones, frozen attackers reach comparable ASR@10 but with more over-refusal than co-trained variants on Qwen3.5-9B.
- **Results: PARRY-Shared reduces X-Teaming ASR@10 from 56.4% to 15.1% on Qwen3.8-27B and from 53.7% to 6.5% on Qwen3.5-9B.** Average capability stays within 0.6 points of the base model and FalseReject rates lower on every backbone; SafeMT-SFT reduces attack success only by inducing severe over-refusal (FalseReject jumps from under 1% to 68% on Qwen3-8B).
