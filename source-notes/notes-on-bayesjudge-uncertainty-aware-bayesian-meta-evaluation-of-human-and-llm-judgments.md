---
type: "source-note"
title: "Notes on: BayesJudge: Uncertainty-Aware Bayesian Meta-Evaluation of Human and LLM Judgments"
raw: "bayesjudge-uncertainty-aware-bayesian-meta-evaluation-of-human-and-llm-judgments"
url: "https://arxiv.org/html/2610.11116v1"
created_at: "2026-12-28T17:01:27Z"
updated_at: "2026-12-28T17:01:27Z"
---

# Notes on: BayesJudge: Uncertainty-Aware Bayesian Meta-Evaluation of Human and LLM Judgments

- Source: [[bayesjudge-uncertainty-aware-bayesian-meta-evaluation-of-human-and-llm-judgments]]
- Link: <https://arxiv.org/html/2610.11116v1>

## What it says

BayesJudge treats conflicting human and LLM pairwise judgments as evidence rather than noise. It computes a panel-relative posterior verdict distribution over {A, Tie, B} per comparison, while jointly inferring per-rater human confusion matrices and per-judge scalar position bias. Two protocol instruments make the factors identifiable: tie-open labels expose ambiguity mass, and paired AB/BA order-swapped judge calls separate item preference from presentation-order effects. The authors derive an exact online posterior recursion and a Rao-Blackwellized assumed-density SMC approximation for streaming inference. On synthetic data the method recovers prespecified evaluator parameters; on the SummEval dataset it detects systematic LLM position effects, discovers expert/crowdworker behavior signatures without rater metadata, and yields posterior entropy that correlates with human disagreement (Spearman rho = 0.404).

## Claims drawn from this source

- **Forced-choice labels cannot identify tie mass.** Proposition 1 shows that under censoring the tie label, many different ternary distributions induce the same forced-choice observation distribution, so pi_T and tau are unidentifiable from forced-choice data; in the synthetic forced-choice ablation the tau MSE stays an order of magnitude higher and the tie bias stabilizes near -0.1 even after 1,000 samples.
- **Paired AB/BA order swaps are the identification instrument for LLM position bias.** Proposition 2 shows that with only a single order, item preference and presentation bias are confounded, since ell_AB = 2(theta_t + beta_j); with both orders the sign flip in the bias term separates theta from beta, and the swap likelihood yields tighter posterior variance convergence than the single-order likelihood.
- **BayesJudge recovers synthetic ground-truth evaluator parameters online.** On a controlled 1,000-comparison stream with 2 human raters and 2 LLM judges, final Frobenius errors for the expert and novice confusion matrices drop from 0.332 and 1.136 to 0.065 and 0.054, while the strong LLM's beta posterior mean converges to about 0.01 and the front-position-biased weak LLM's to about 1.40.
- **Jointly modeling human and LLM channels beats freezing either.** Held-out PLL on the synthetic test stream is -5.3356 nats for the full model versus -6.0188 with both updates frozen and -5.8719 with beta fixed at zero, so position bias is the dominant synthetic contaminant and the channels are complementary.
- **Adaptive fusion of human and LLM signals separates expert from crowdworker behavior.** Leave-one-human-out prediction on SummEval shows the human-only channel predicts crowdworkers at 68.9% but experts at 43.7%, while the LLM swap channel captures expert judgment at 59.5%; fusing them yields the best expert prediction at 65.3% and the lowest crowdworker calibration error (ECE = 0.042).
- **Posterior entropy tracks genuine human disagreement.** Posterior entropy correlates with human voting entropy (Spearman rho = 0.404, p < 1e-40); the lowest-entropy quintile shows near-minimal human disagreement (mean H = 0.4165) while the highest quintile shows near-maximal disagreement (mean H = 0.8377), with a sharp +0.36 jump from Q1 to Q2.
- **Order swaps also sharpen convergence and uncertainty.** The single-order likelihood yields a markedly biased mean estimate of beta relative to the swap-likelihood estimate, and the swap likelihood achieves substantially tighter posterior variance convergence across the stream.
