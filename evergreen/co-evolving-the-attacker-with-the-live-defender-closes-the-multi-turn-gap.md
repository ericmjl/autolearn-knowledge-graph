---
type: "evergreen"
title: "Co-evolving the attacker with the live defender closes the multi-turn gap"
created_at: "2026-12-29T19:06:02Z"
updated_at: "2026-12-29T19:06:02Z"
inputs: ["notes-on-playing-the-long-game-adversarial-self-play-for-multi-turn-safety", "self-play-red-teaming-turns-improving-defenders-into-stronger-adversaries"]
provenance_urls: ["https://arxiv.org/html/2612.23707", "https://arxiv.org/abs/2607.26115", "https://arxiv.org/abs/2605.09684?context=cs.AI", "https://facebookresearch.github.io/RAM/blogs/hackbench/", "https://arxiv.org/html/2606.04923v3", "https://lilianweng.github.io/posts/2024-11-28-reward-hacking/", "https://addyo.substack.com/p/agentic-verification", "https://hamel.dev/blog/posts/evals/", "https://arxiv.org/abs/2407.01502", "https://arxiv.org/abs/2401.07339"]
refutation_status: "untested"
answers_questions: ["How should defenders refresh adversarial self-play attacks as the population of defenders improves, without overfitting to yesterday's attacks?"]
---

# Co-evolving the attacker with the live defender closes the multi-turn gap

Agent synthesis

Online self-play closes the multi-turn robustness gap when the attacker co-evolves with the defender instead of training against a stale snapshot. In [[notes-on-playing-the-long-game-adversarial-self-play-for-multi-turn-safety|the PARRY source]], the attacker is a low-rank adapter mounted on the defender's live weights, so each new defender update immediately sharpens the attacks it faces and the defender trains only against on-policy attacks.

That coupling is what keeps the gains from turning into over-refusal. The guard classifier feeds a discounted reward-to-go that penalizes the early concessions that enable a later jailbreak, and benign games with a trajectory-level LLM judge punish indiscriminate refusal. According to [[self-play-red-teaming-turns-improving-defenders-into-stronger-adversaries|the self-play evergreen]], each improving defender strengthens the next round of attacks; the multi-turn horizon and the reward design come on top of that loop, and the separate-adapter variant suffers without them: refusal rates climb while attack success barely improves.

X-Teaming attack success rates fall 31 to 47 points with PARRY-Shared (56.4% to 15.1% on Qwen3.8-27B, 53.7% to 6.5% on Qwen3.5-9B), average capability stays within 0.6 points of the base model, and WJB-OR never exceeds 1% on Qwen3-8B while the separate-adapter variant reaches 35% by step 300. On the largest backbone, every frozen attacker yields a less robust defender than the co-trained pair, including much larger frozen attacker models. A frozen attacker cannot shift its search toward the vulnerabilities the defender just learned to refuse; co-training cannot behave that way, because its search always reflects the current defender.

Refresh the attack distribution every training step, keep the attacker mounted on the live defender, and gate the attack set on the current defender rather than a stale snapshot.

## Where it comes from

- [[notes-on-playing-the-long-game-adversarial-self-play-for-multi-turn-safety|Playing the Long Game: Adversarial Self-Play for Multi-Turn Safety]]

## What this builds on

- [[self-play-red-teaming-turns-improving-defenders-into-stronger-adversaries|Self-play red-teaming turns improving defenders into stronger adversaries]]
