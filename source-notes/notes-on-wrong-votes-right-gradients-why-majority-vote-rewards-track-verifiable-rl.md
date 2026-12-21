---
type: "source-note"
title: "Notes on: Wrong Votes, Right Gradients: Why Majority-Vote Rewards Track Verifiable RL"
raw: "wrong-votes-right-gradients-why-majority-vote-rewards-track-verifiable-rl"
url: "https://www.alphaxiv.org/abs/2610.20898"
created_at: "2026-12-21T08:03:48Z"
updated_at: "2026-12-21T08:03:48Z"
---

# Notes on: Wrong Votes, Right Gradients: Why Majority-Vote Rewards Track Verifiable RL

- Source: [[wrong-votes-right-gradients-why-majority-vote-rewards-track-verifiable-rl]]
- Link: <https://www.alphaxiv.org/abs/2610.20898>

## What it says

Majority-vote rewards look weak at the prompt level, yet at the batch level they track gold updates closely when errors are incoherent across prompts. The authors show that a single prompt contributes little to its own output change, so only error coherence across prompts moves the shared update away from the gold direction.

## Claims drawn from this source

- **A prompt's own gradient is a small share of its own output change.** At practical batch sizes, a prompt's own gradient accounts for less than 1% of the change in that prompt's output, so each prompt moves mostly with the batch.
- **Error coherence, not error rate, determines whether self-generated labels stand in for verification.** Incoherent errors cancel in a large batch; coherent errors leave a directional bias that no batch size removes.
- **Majority-vote updates align with gold updates within error.** Split-half cosine was 0.606 for gold-versus-gold and 0.600 for MV-versus-gold; the noise-corrected cosine was 0.999 (95% CI [0.965, 1.043]) on Qwen3-4B-Base, with five models spanning 0.997 to 1.013 and every interval including 1.
- **Independent flips of gold labels leave the update intact but shared-rule flips destroy it.** On the same Qwen3-1.7B-Base responses, independent 20% flipping gave c-inf = 1.011 ([0.969, 1.059]); a shared rule flipping the same 20.4% error rate gave 0.287 ([0.249, 0.323]), and at 31.4% shared-rule error rate the update pointed away from gold (c-inf = -0.129).
- **Reward models fall short when they favor a response kind on every prompt.** The tested learned reward model gave c-inf = 0.982 [0.974, 0.991] on Qwen3-1.7B-Base, measurably below the gold-tracking alignment.
- **MV training repairs wrong majorities but lags gold training.** On held-out MATH-500 level-5 problems, 13 of 66 wrong-majority problems acquired a correct majority by step 20 of MV training (19.7%) versus 4/55 (7.3%) in independent-half resampling; right-to-wrong changes were 3/68 (4.4%). On all MATH-500 at step 20, held-out maj@64 was 0.747 base, 0.772 after MV training, and 0.845 after gold-reward training.
- **Alignment is local, not a guarantee for long runs.** The equivalence holds at every checkpoint examined, but gold-reward training still ends ahead on held-out majority accuracy; cross-step error accumulation may run slightly faster than a random walk over the analyzed horizon.
