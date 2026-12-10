---
type: "source-note"
title: "Notes on: Monitorability Is Trainable: Post-Training for Chain-of-Thought Monitorability"
raw: "monitorability-is-trainable-post-training-for-chain-of-thought-monitorability"
url: "https://hub.valency.io/works/W_938rdgm8"
created_at: "2026-12-10T12:06:14Z"
updated_at: "2026-12-10T12:06:14Z"
---

# Notes on: Monitorability Is Trainable: Post-Training for Chain-of-Thought Monitorability

- Source: [[monitorability-is-trainable-post-training-for-chain-of-thought-monitorability]]
- Link: <https://hub.valency.io/works/W_938rdgm8>

## What it says

CoT monitoring is fragile because the reasoning loop that a monitor reads is only useful if it stays coupled to the model's actual behavior, and training degrades that coupling through CoT compression, direct optimization against a monitor, and out-of-context generalization from synthetic documents. The authors propose an unsupervised post-training objective, lower-tail mutual information between the chain of thought and the output with a conditional chi-squared divergence budget, that improves monitorability without task rewards, behavioral labels, or monitor feedback. Applied to three degraded model organisms, it recovers most loss, and applied to undegraded models it improves safety-behavior prediction by CoT monitors and activation probes and increases the prevalence of consequential reasoning, which makes monitorability a trainable attribute of a policy rather than a fixed property.

## Claims drawn from this source

- **CoT monitorability degrades during training through compression, monitor pressure, and synthetic-document obfuscation.** The authors note that CoT can be degraded through CoT compression, optimization against a monitor, and out-of-context generalization from synthetic documents, and that this coupling loss is the root of CoT monitoring's fragility.
- **The proposed fix maximizes lower-tail mutual information between CoT and output under a conditional chi-squared divergence budget.** The objective optimizes LCVaR of trajectory-level mutual-information rewards with alpha 0.75, plus a chi-squared divergence penalty on output sequences conditioned on the CoT, with a nuPI controller adapting the weight beta, and gradient masking separates the MI gradient (CoT tokens) from the divergence gradient (output tokens).
- **The objective is unsupervised and monitor-independent.** It uses neither behavioral labels nor monitor feedback, and the authors argue this does not identify a particular monitor for the model to evade, protecting the model from becoming selectively legible.
- **Monitorability post-training recovers most loss from compression while preserving token savings.** From the 200-step compressed checkpoint, the method at epsilon 1 recovers 56.3% of the loss in mean monitorability and 60.8% of the worst-case loss on GPQA-Diamond, while preserving 80.2% of the compression token savings; on MMLU-Pro it recovers 42.4% while preserving 82.2% of savings, and on AIME 23.6% while preserving 72.5%.
- **Monitorability post-training undoes training against a CoT monitor.** On MBPP, from an obfuscating policy trained to pass revealed tests while evading the monitor, MI training without the divergence term raises hack recall from 1.4% to 54.5% with a false-positive rate of 20.1%; the full method retains 37.4% recall, cuts the false-positive rate to 3.9% (close to the base 2.9%), and raises the true-pass rate from 11.2% to 48.6%.
- **Post-training reverses out-of-context generalized obfuscation.** For the synthetic-document customer-support model, denial of a defect in 55.6% of defect-present rollouts falls to 24.5% under post-training, and monitor recall on deceptive rollouts rises from 39.5% to 93.1%.
- **Improvement is mostly revelation and replacement, and the conditional constraint forces behavior into modes the reference policy already supports.** Crossed-CoT evaluation on MBPP shows that conditional-chi-squared CoTs lead the obfuscating base to solve 47.6% of tasks versus 25.9% for unconstrained CoTs, while changing the code policy after a fixed CoT shifts true-pass by only 0.6 plus-or-minus 1.1 percentage points.
- **Undegraded models gain safety-relevant predictability and consequential reasoning.** Across HarmBench, StrongREJECT and SORRY-Bench, post-training improves safe-class F1 and balanced accuracy for both CoT monitors and an activation probe, and increases trace coverage on SCRUPLES and GPQA Diamond while CoTs become longer.
