---
type: "source-note"
title: "Notes on: What is RLVR? Verifiable rewards explained | Vencur"
raw: "what-is-rlvr-verifiable-rewards-explained-vencur"
url: "https://getvencur.com/blog/rlvr-explained/"
created_at: "2026-12-30T10:02:03Z"
updated_at: "2026-12-30T10:02:03Z"
---

# Notes on: What is RLVR? Verifiable rewards explained | Vencur

- Source: [[what-is-rlvr-verifiable-rewards-explained-vencur]]
- Link: <https://getvencur.com/blog/rlvr-explained/>

## What it says

The guide explains RLVR as training with rewards computed by deterministic code checks instead of learned reward models. The loop samples attempts, verifies each with a check, and updates the model toward verified outputs. It covers Tulu 3's binary reward and GRPO-style group scoring, the limits of incomplete checks (unit tests cover only written cases), verifier design (gates, layered scoring, versioned separate checks), and the outer loop for workflows: held-out tasks, five signals (held-out score, pass^k reliability, score breakdown, length and variety, hand-read trajectories), and fresh seeds and hidden task families to resist gaming. Held-out tasks catch overfitting but not verifier exploitation, since they are scored by the same verifier, so episode reading or an independent check is needed to catch exploits.

## Claims drawn from this source

- **RLVR rewards come from deterministic code checks, not learned reward models.** A verifier is code that checks the output and turns the result into the reward; the guide contrasts this with RLHF, where a trained reward model predicts preference and can be overoptimized.
- **Held-out tasks catch overfitting but not verifier exploits.** The guide notes held-out tasks are scored by the same verifier, so only reading episodes or an independent check catches an exploit of the verifier itself.
- **Five signals should be watched after every run.** Held-out score, reliability measured with τ-bench's pass^k, score breakdown across gates and layers, length and variety of attempts, and hand-read trajectories.
- **Seeds and task families should be held out to resist memorization.** Generate tasks from seeds and hold some families back, so memorized answers do not pay.
- **The verifier should be deterministic, complete, gated, explained, fast, separate, and versioned.** Writing the verifier can be harder than writing the task; the guide suggests writing the verifier first and then building tasks it can score.
- **A shared wrong rule passes both the generator and the verifier.** Encoded rules should be tested on their own against hand-checked cases, because a wrong rule shared by the generator and the verifier passes both.
- **Partial credit helps only after gates pass.** Gating and scoring each part of a task gives partial credit for mostly correct attempts, but it adds nothing while most attempts fail a gate.
