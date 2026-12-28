---
type: "evergreen"
title: "Paired order-swapped calls and tie-open labels separate item preference from presentation bias"
created_at: "2026-12-28T17:05:19Z"
updated_at: "2026-12-28T17:05:19Z"
inputs: ["notes-on-bayesjudge-uncertainty-aware-bayesian-meta-evaluation-of-human-and-llm-judgments", "self-and-other-labels-not-output-quality-drive-llm-judge-bias"]
provenance_urls: ["https://arxiv.org/html/2610.11116v1", "https://aclanthology.org/2026.findings-emnlp.1571/", "https://aws.amazon.com/blogs/machine-learning/detect-hallucinations-for-rag-based-systems/", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model"]
refutation_status: "untested"
answers_questions: ["Does holding output quality fixed actually remove LLM judge bias, or does the label bias persist?"]
---

# Paired order-swapped calls and tie-open labels separate item preference from presentation bias

Agent synthesis

Paired order-swapped judge calls and tie-open labels are the protocol instruments that separate item preference from presentation-order bias in pairwise evaluation, and they turn a noisy winner call into a posterior over {A, Tie, B}. A single-order judge leaves item quality and slot bias confounded: the same log-odds can come from a genuine preference or from where the response sits. Swap the presentation order and the latent preference stays fixed while the bias term flips sign, so the two effects fall out of one pair of calls. Tie-open labels play the same separating role for ambiguity: forced A/B choice folds tie mass into the winner, and any true tie probability becomes unidentifiable, so the tie-open label is the only way to keep item-level ambiguity observable.

In [[notes-on-bayesjudge-uncertainty-aware-bayesian-meta-evaluation-of-human-and-llm-judgments|the BayesJudge source]], paired AB/BA calls are the instrument for the judge side and tie-open labels are the instrument for the item side, with a Rao-Blackwellized assumed-density SMC filter doing the streaming inference. The synthetic results show the recovery is real: expert and novice confusion matrices fall from 0.332 and 1.136 Frobenius error to 0.065 and 0.054, the strong LLM's position-bias posterior mean converges near 0.01, and the front-position-biased weak LLM's to about 1.40. The swap likelihood also beats the single-order likelihood with markedly tighter posterior variance, and joint modeling of the human rater channel and the LLM bias channel beats freezing either, with position bias the dominant synthetic contaminant (-5.3356 nats for the full model versus -6.0188 with both frozen and -5.8719 with beta fixed at zero).

The payoff shows up on real data. On SummEval, the LLM swap channel captures expert judgment that the human-only channel misses (59.5% versus 43.7% expert accuracy), and fusing the two yields 65.3% expert accuracy with the lowest crowdworker calibration error (ECE = 0.042). Posterior entropy tracks genuine human disagreement (Spearman rho = 0.404), separating low-entropy Q1 items with near-unanimous humans from high-entropy Q5 items with near-maximal disagreement. In [[self-and-other-labels-not-output-quality-drive-llm-judge-bias|the authorship-label note]], holding quality fixed does not remove judge bias: the judge's own label, not the output, inflates and deflates scores. In [[notes-on-bayesjudge-uncertainty-aware-bayesian-meta-evaluation-of-human-and-llm-judgments|the BayesJudge source]], the presentation order, not the output, is what the swap pair identifies.

Run the pair in both orders for every comparison, keep the tie-open label, and report posterior entropy as a routing signal: items with high entropy go to review or rubric clarification rather than a hard winner. Do not trust a single-order judge verdict, and do not treat forced-choice output as evidence about item-level ambiguity.

## Where it comes from

- [[notes-on-bayesjudge-uncertainty-aware-bayesian-meta-evaluation-of-human-and-llm-judgments|BayesJudge: Uncertainty-Aware Bayesian Meta-Evaluation of Human and LLM Judgments]]

## What this builds on

- [[self-and-other-labels-not-output-quality-drive-llm-judge-bias|Self- and other-labels, not output quality, drive LLM judge bias]]
