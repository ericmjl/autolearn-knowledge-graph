---
type: "source-note"
title: "Notes on: Judging the Judges: Confidence and Disagreement in Rubrics as Rewards"
raw: "judging-the-judges-confidence-and-disagreement-in-rubrics-as-rewards"
url: "https://arxiv.org/html/2610.21179"
created_at: "2026-12-18T14:04:12Z"
updated_at: "2026-12-18T14:04:12Z"
---

# Notes on: Judging the Judges: Confidence and Disagreement in Rubrics as Rewards

- Source: [[judging-the-judges-confidence-and-disagreement-in-rubrics-as-rewards]]
- Link: <https://arxiv.org/html/2610.21179>

## What it says

The authors train Qwen3-4B-Base with Rubrics-as-Rewards (RaR), an LLM judge scoring rollouts against a structured rubric, across five judges (gpt-4o-mini, DeepSeek-V3.1, Gemini-2.5-flash-lite, Qwen3-235B-Instruct, gpt-oss-120b). Holding the rubric fixed, they show judge identity alone produces a substantial spread in scores (0.296-0.339 on HealthBench, about 4.3pp), comparable to the gap between RL training and the untrained base. Their proposed RaRE ensemble uses a soft-Likert reward that reads judge logprobs to weight confident judges more heavily, plus a drop-on-disagreement mask that excludes high-disagreement rollouts from the GRPO update. A naive average of judge scores fails to outperform the best single judge; RaRE outperforms every single-judge variant (0.364 vs 0.339 best single judge on HealthBench; 0.412 vs 0.406 on GPQA Diamond) and inherits the complementary strengths of its constituent judges.

## Claims drawn from this source

- **Judge identity alone shifts RaR policy quality.** With the same rubric and Likert prompt, the five judges scored Qwen3-4B-Base RaR-Medicine between 0.296 and 0.339 on English HealthBench (a ~4.3pp spread), comparable to the gap between RL and the untrained base (0.257). The best single-judge run (0.339) beats the tuned reference Qwen3-4B (0.307); the worst (0.296) does not.
- **Naive judge averaging fails to beat the best single judge.** Averaging the two constituents' integer ratings on the Gemini+DeepSeek pair scores 0.307 on HealthBench, between the two judges (0.296 Gemini, 0.338 DeepSeek), and stays below the best single judge.
- **Disagreement filtering is the most impactful mechanism.** Adding the drop-on-disagreement mask to the naive Gemini+DeepSeek mean lifts HealthBench from 0.307 to 0.347 (+4.0pp). Removing the mask from the best configuration costs 3.4pp (0.364 to 0.330). The mask replaces high-disagreement rollouts' rewards with the unmasked group mean so they contribute zero gradient.
- **Soft-Likert confidence weighting adds a further lift.** On the DeepSeek+GPT-4o-mini pair, switching from hard-Likert to soft-Likert (inverse-variance confidence from top-5 logprobs) lifts the score from 0.295 to 0.364 with drop, +6.9pp. Inverse-variance weighting beats top-logit (0.214) and winner-takes-all (0.198), both below the untrained base.
- **RaRE inherits complementary judge strengths instead of averaging them.** DeepSeek wins HealthBench themes communication, context_seeking, emergency_referrals and global_health; GPT-4o-mini wins complex_responses, data_tasks and hedging. The best RaRE configuration wins all seven themes and 12 of 17 HealthBench categories, beating either judge individually.
- **Judge disagreement is systematic, not ambiguity.** Across 25,600 training rollouts from four two-judge runs, 25.35% were masked and GPT-4o-mini gave the higher rating in 99.61% of masked rollouts, suggesting it applies rubric items more leniently than DeepSeek. In case studies, GPT-4o-mini rates rubric-violating responses near 4.99 while DeepSeek rates the same response 1.96.
- **RaR training inflates response length.** 97% of gpt-oss-120b's post-training responses hit the 4k-character cap versus ~4% for the untrained Qwen3-4B-Base;LoRA fine-tuning dampens the expansion (1,058 mean chars at 0.295 reward vs 2,930 mean chars at 0.296 reward for full fine-tuning).
