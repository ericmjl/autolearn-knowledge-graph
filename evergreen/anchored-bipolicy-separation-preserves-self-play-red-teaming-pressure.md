---
type: "evergreen"
title: "Anchored bipolicy separation preserves self-play red-teaming pressure"
created_at: "2027-01-02T08:07:35Z"
updated_at: "2027-01-02T08:07:35Z"
inputs: ["notes-on-the-attacker-in-the-mirror-breaking-self-consistency-in-safety-via-anchored-bipolicy-self", "self-play-red-teaming-turns-improving-defenders-into-stronger-adversaries"]
provenance_urls: ["https://www.alphaxiv.org/abs/2605.08427", "https://arxiv.org/abs/2607.26115", "https://arxiv.org/abs/2605.09684?context=cs.AI", "https://facebookresearch.github.io/RAM/blogs/hackbench/", "https://arxiv.org/html/2606.04923v3", "https://lilianweng.github.io/posts/2024-11-28-reward-hacking/", "https://addyo.substack.com/p/agentic-verification", "https://hamel.dev/blog/posts/evals/", "https://arxiv.org/abs/2407.01502", "https://arxiv.org/abs/2401.07339"]
refutation_status: "untested"
answers_questions: ["How does a self-play red-teaming loop stay fresh as the defender model drifts over time?"]
---

# Anchored bipolicy separation preserves self-play red-teaming pressure

Agent synthesis

Separate role-specific adapters on a frozen base keep self-play red-teaming adversarial. In [[notes-on-the-attacker-in-the-mirror-breaking-self-consistency-in-safety-via-anchored-bipolicy-self|the anchored bipolicy source]], a shared base model collapses the attacker and the defender into self-consistency, and the defender's update weakens the attacks the model already handles. Freezing one base and training a low-rank adapter per role keeps each role's update on its own parameters, so the attacker keeps probing while the defender learns.

[[self-play-red-teaming-turns-improving-defenders-into-stronger-adversaries|The self-play red-teaming note]] fixes drift as freshness: refresh the attack set against the current defender rather than a stale snapshot. The parameter-coupling half of the same problem sits one layer deeper: a shared base lets the defender's update erode the attack machinery, so the loop also holds the two roles to separate adapters.

The evidence is concrete. In a shared-defender test on Qwen2.5-3B, the anchored bipolicy attacker reached a 35% attack success rate against 18% for SELF-REDTEAM in a 100-example test. On Qwen2.5-3B-IT, HarmBench adversarial ASR was 0.320 for the anchored bipolicy arm, 0.603 for SELF-REDTEAM, and 0.677 for the base. Average pass@1 across five reasoning and math benchmarks was 0.738 +/- 0.047 for the anchored bipolicy arm, 0.745 +/- 0.042 for the base, and 0.671 +/- 0.095 for SELF-REDTEAM. The gains are real but uneven: WildJailbreak vanilla ASR on the 14B model was 0.022 for the anchored bipolicy arm versus 0.017 for the base, and one rank-32 Qwen2.5-7B run collapsed to near-random performance at step 100. Parameter efficiency reaches up to 100x over finetuning, with consistent safety gains over self-play fine-tuned models.

Refresh attack sets against the live defender and keep the attacker on its own adapters. Watch for adapter collapse and the mixed 14B result before trusting a single ASR number, pair the parameter separation with held-out scoring, and treat the defender-drift loop as two jobs: keep the attack fresh and keep the two roles apart.

## Where it comes from

- [[notes-on-the-attacker-in-the-mirror-breaking-self-consistency-in-safety-via-anchored-bipolicy-self|The Attacker in the Mirror: Breaking Self-Consistency in Safety via Anchored Bipolicy Self-Play]]

## What this builds on

- [[self-play-red-teaming-turns-improving-defenders-into-stronger-adversaries|Self-play red-teaming turns improving defenders into stronger adversaries]]
