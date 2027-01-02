---
type: "source-note"
title: "Notes on: The Attacker in the Mirror: Breaking Self-Consistency in Safety via Anchored Bipolicy Self-Play"
raw: "the-attacker-in-the-mirror-breaking-self-consistency-in-safety-via-anchored-bipolicy-self"
url: "https://www.alphaxiv.org/abs/2605.08427"
created_at: "2027-01-02T08:02:30Z"
updated_at: "2027-01-02T08:02:30Z"
---

# Notes on: The Attacker in the Mirror: Breaking Self-Consistency in Safety via Anchored Bipolicy Self-Play

- Source: [[the-attacker-in-the-mirror-breaking-self-consistency-in-safety-via-anchored-bipolicy-self]]
- Link: <https://www.alphaxiv.org/abs/2605.08427>

## What it says

The authors argue that standard self-play red-teaming, where one model plays attacker and defender in a zero-sum game, collapses to self-consistency when both roles share and update the same base model, so attacks stop enforcing adversarial pressure on the defender. They propose Anchored Bipolicy Self-Play (ABS), which freezes a shared base model and trains distinct role-specific LoRA adapters, keeping stable optimization while preserving adversarial pressure through explicit role separation. They report up to 100x greater parameter efficiency than finetuning, stronger attacks, and safety gains across Qwen2.5 3B/7B/14B benchmarks, with mixed results in places.

## Claims drawn from this source

- **Shared-weight self-play collapses to self-consistency.** When attacker and defender share and update the same base model, the dynamics collapse to self-consistency, so attacks do not enforce adversarial pressure on the defender. The defender's update can reduce the likelihood of attacks the model already handles, and when an attack succeeds, attack and defense objectives pull on shared parameters in different directions.
- **ABS separates the two roles.** ABS freezes a shared base model and adds a distinct low-rank LoRA adapter for the attacker and for the defender, so each role's update is computed on its own adapter with the other role's parameters held fixed. The separation is partial: the attacker still affects the defender through the prompts it generates and the distribution of inputs.
- **Nash equilibria in self-play include trivial equilibria.** The set of Nash equilibria that can be reached corresponds to a broad class of behaviours that includes trivial always-refuse strategies and oracle-like defenders, thus limiting practical applicability of self-play-to-Nash guarantees.
- **ABS beats SELF-REDTEAM on attack strength.** In one test, both attackers targeted the same unchanged Qwen2.5-3B base defender: ABS's attacker had a 35% attack success rate versus 18% for the SELF-REDTEAM attacker (100-example test).
- **ABS improves harmful-refusal precision on Qwen2.5-3B-IT.** On HarmBench adversarial ASR (lower is better), ABS scored 0.320, SELF-REDTEAM 0.603, and the base model 0.677. Average pass@1 across five reasoning/math benchmarks was 0.738 +/- 0.047 for ABS, 0.745 +/- 0.042 for the base, and 0.671 +/- 0.095 for SELF-REDTEAM.
- **ABS is parameter-efficient.** Relative to standard self-play, ABS shows up to 100x greater parameter efficiency than finetuning and consistent improvements in safety compared to self-play fine-tuned models.
- **Results are mixed in places.** On the 14B model, WildJailbreak vanilla ASR was 0.022 for ABS versus 0.017 for the base. LoRA training can be unstable: the paper reports a collapsed Qwen2.5-7B rank-32 run in which performance fell to near-random levels at step 100.
