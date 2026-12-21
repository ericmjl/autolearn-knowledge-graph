---
type: "raw-source"
title: "Wrong Votes, Right Gradients: Why Majority-Vote Rewards Track Verifiable RL"
url: "https://www.alphaxiv.org/abs/2610.20898"
url_aliases: []
url_sha256: "ea4e8198e8237022"
fetched_at: "2026-12-21T08:02:46Z"
fetch_status: "ok"
added: "2026-12-21T08:02:46Z"
---

# Wrong Votes, Right Gradients: Why Majority-Vote Rewards Track Verifiable RL

- What this is: Web page from Alphaxiv, by Dylan P Wilson; Chengsong Huang; Jiaxin Huang, dated 2026-10-14.
- Topics it supports: [[Evals and agent quality]], [[Loop engineering]]
- Why you kept it: What happens when all rollouts agree on a wrong answer: does consensus carry a correct answer or amplify error?
- Link: <https://www.alphaxiv.org/abs/2610.20898>

---

Submitted 14 Oct 2026
Wrong Votes, Right Gradients: Why Majority-Vote Rewards Track Verifiable RL
Abstract
Reinforcement learning with self-generated labels, such as majority vote over a model's own samples, often recovers most of the gain of training with verifiable rewards. This is puzzling from the usual prompt-level view, in which majority vote only returns a model's modal answer and cannot add information about correctness. We argue that the relevant unit is the batch-level update. Because parameters are shared, a prompt's own gradient accounts for less than 1% of the change in that prompt's output at practical batch sizes, so a wrong label matters only to the extent that label errors share a direction across prompts. We decompose the majority-vote update into shrinkage and misdirection relative to the gold update, and show that misdirection vanishes with batch size whenever errors are incoherent across prompts, however often the labels are wrong. Measuring per-response gradients on five models, we find that majority-vote errors are as incoherent as a random-reward null, that the majority-vote update agrees with the gold update as closely as two independent gold updates agree with each other, and that its noise-corrected cosine with the gold update is 1 within error. Randomly flipping up to 30% of gold labels leaves the update direction intact, while the same fraction flipped by a shared rule destroys it, and rewards that favor a kind of response on every prompt, such as a learned reward model, fall measurably short. The equivalence holds at every checkpoint we examine but is local: gold-reward training still ends ahead on held-out majority accuracy. Error coherence, not error rate, determines when self-generated labels can stand in for verification.
AI Overview
The problem: rewards without an answer key
Reinforcement learning with verifiable rewards works when something can check a model's answer. When nothing can, one tempting substitute is to let the model vote: sample several answers to a prompt and reward the ones that match the most common answer. The worry is obvious. A wrong consensus gets rewarded, and the model may reinforce exactly the mistake it should unlearn.
This paper's move is to stop asking whether each vote is right and ask what the votes' mistakes do to a shared update. Training takes one parameter step from a batch of prompts, so a single prompt's wrong label does not necessarily dictate how that prompt changes. The authors separate two ways a wrong label can hurt: shrinkage, where the step loses some of its movement along the gold direction, and misdirection, where it moves in a different direction. In their account, whether errors across prompts push in a shared direction (error coherence), rather than how often they occur, determines whether misdirection survives aggregation. This is their explanation, supported by measured gradients, not a guarantee for every self-generated reward.
The decisive test corrupts the same fraction of verified (gold) labels in two ways: independently across prompts, or by a rule shared across prompts. It is an intervention on gold labels, not a majority-vote training run.
The controlled flips are evidence that error structure can matter beyond error rate. They do not show that every naturally occurring error follows either rule.
One update, many prompts
In group-relative policy optimization (GRPO), several responses are sampled for each prompt, each gets a reward, and the reward-weighted gradients are combined into a single batch update. Gold reward checks answers against references; majority-vote (MV) reward favors answers matching the group's most frequent one. On prompts where the majority answer is correct, the two rewards and their prompt gradients coincide, so differences arise only on wrong-majority prompts.
On the authors' account, prompt-specific error vectors tend to cancel in a large batch, whereas coherent ones can leave a directional bias that no batch size removes. Their local Qwen3 measurements indicate that a prompt's own gradient contributes only a small share of its own output change at practical batch sizes, so each prompt moves mostly with the batch. This supports the account but does not identify it as the only possible cause of robustness.
The direction test
To ask whether MV's batch update tracks gold, the authors split prompts into two disjoint halves. Comparing gold on one half with gold on the other gives an empirical agreement ceiling: it is below 1 because prompt-specific gradient noise keeps independent gold updates from being perfectly parallel. They then compare MV on one half with gold on the other, and compute c∞, an estimate of the expected directional alignment after correcting for prompt-sampling noise. Because it is a ratio estimate, it can exceed 1 through sampling error, so "1 within error" means no detectable directional difference. For every response the study stores a gradient sketch, so different rewards can be compared on identical responses; the paper reports the sketch cosines agree with exact fp32 gradients within 0.004.
For on-policy Qwen3-4B-Base, 164 of 256 prompts had mixed gold outcomes and entered the comparison. Split-half cosine was 0.606 for gold-versus-gold and 0.600 for MV-versus-gold. The noise-corrected cosine between expected updates was 0.999, 95% CI [0.965, 1.043]. Across five distinct models, the c∞ point estimates run from 0.997 to 1.013, and every reported interval includes 1. This is local gradient evidence, not evidence of equivalent training trajectories.
The matched flip control supplies the discriminating evidence. On the same Qwen3-1.7B-Base responses, independently flipping 20% of gold labels gave c∞=1.011 [0.969, 1.059]. Flipping the same fraction by a shared response-length rule gave 0.287 [0.249, 0.323]. At a 31.4% shared-rule error rate, the update pointed away from gold, c∞=−0.129 [−0.160, −0.084]. The actual error rate was 20.4% for both the independent flips and the shared-rule setting. This is consistent with the authors' criterion, though it does not prove coherence is the only factor affecting alignment.
The authors also report that a reward model's all-prompt preferences fall short: its c∞ is 0.982 [0.974, 0.991] on the tested Qwen3-1.7B-Base responses. This is a supporting comparison, not a statement about reward models in general.
Local match, separate runs
Training experiments cover only Qwen3-4B-Base, with gold and MV runs sharing initialization and prompt order; the gradient analyses span five models. On held-out level-5 MATH-500 problems, 13 of the 66 problems whose base-model majority was wrong acquired a correct majority by step 20 of MV training (19.7%), versus 4/55 (7.3%) in an independent-half resampling comparison. The authors read this as repair through shared updates, since these problems were not training prompts. Right-to-wrong changes were 3/68 (4.4%). Three of the 134 level-5 problems had exact or near training overlap, and dropping them leaves the repair rate inside its interval.
Close local updates do not mean equal outcomes. On all MATH-500 problems at step 20, held-out maj@64 (accuracy of the most frequent parsable answer among 64 samples per problem) was 0.747 for the base model, 0.772 after MV training, and 0.845 after gold-reward training.
What follows, and where it stops
A locally wrong vote can still take part in a batch update aligned with correctness when the errors do not reinforce a shared direction. The authors expect verification to matter more when errors recur across prompts, for example through shared misconceptions or repeatedly revisited prompts.
The evidence is bounded: training runs use one model, are short, and the authors note caveats such as raw-gradient comparisons that Adam may reweight and cross-step error accumulation slightly faster than a random walk over the analyzed horizon. The experiments do not establish reliable label-free training across domains, models, or long runs.
Audio
Audio summary
Generate an ~8 minute deep dive into this paper's concept and methodology.
