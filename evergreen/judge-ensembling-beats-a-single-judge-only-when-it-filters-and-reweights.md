---
type: "evergreen"
title: "Judge ensembling beats a single judge only when it filters and reweights"
created_at: "2026-12-18T14:13:08Z"
updated_at: "2026-12-18T14:13:08Z"
inputs: ["notes-on-judging-the-judges-confidence-and-disagreement-in-rubrics-as-rewards", "binary-rubrics-do-not-exempt-judges-from-self-preference-bias"]
provenance_urls: ["https://arxiv.org/html/2610.21179", "https://arxiv.org/abs/2604.06996", "https://aclanthology.org/2026.findings-emnlp.1571/", "https://aws.amazon.com/blogs/machine-learning/detect-hallucinations-for-rag-based-systems/", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model"]
refutation_status: "untested"
answers_questions: ["Does ensembling judges actually eliminate self-preference bias in rubric settings, or does the truth live in the per-criterion verdicts?"]
---

# Judge ensembling beats a single judge only when it filters and reweights

Agent synthesis

A judge ensemble beats a single judge only when it filters and reweights, not when it averages.

In [[notes-on-judging-the-judges-confidence-and-disagreement-in-rubrics-as-rewards|the RaRE source]], five judges holding the same rubric spread from 0.296 to 0.339 on HealthBench (~4.3pp), a gap comparable to the difference between RL training and the untrained base. A naive average of two judges scores 0.307, between the two constituents, and never beats the best single judge (0.338). Two composable mechanisms fix this: a soft-Likert reward that reads judge logprobs and weights confident judges more heavily, and a drop-on-disagreement mask that replaces high-disagreement rollouts with the group mean so they contribute zero gradient. The composition scores 0.364 against 0.339 for the best single judge (+2.5pp) on HealthBench and 0.412 against 0.406 on GPQA Diamond, and it wins every HealthBench theme, inheriting each judge's strengths instead of averaging them away.

That filtering is the distinct lesson for self-preference bias. The bias in [[binary-rubrics-do-not-exempt-judges-from-self-preference-bias|the binary-rubric judge note]] runs through per-criterion binary verdicts, and judges over-credit their own generators' work, skewing HealthBench scores by up to 10 points. In [[notes-on-judging-the-judges-confidence-and-disagreement-in-rubrics-as-rewards|the same RaRE source]], disagreement is systematic rather than ambiguous: across 25,600 training rollouts, 25.35% were masked, and GPT-4o-mini gave the higher rating in 99.61% of masked rollouts, because it applies rubric items more leniently. The drop mask removes exactly the rollouts where the judges disagree; the per-criterion verdicts stay visible instead of collapsing to one score. Averaging would hide the bias; filtering exposes it.

Ensembling does not eliminate self-preference bias, but it changes the shape of the failure. In [[notes-on-judging-the-judges-confidence-and-disagreement-in-rubrics-as-rewards|the RaRE source]], the ensemble reduces idiosyncratic per-judge bias yet does not remove biases shared across judges, and the drop mask can exclude rollouts where a single judge correctly flags a safety-relevant issue that the others miss. The prescription: treat the judge as a design variable, keep per-criterion verdicts visible, audit with a judge family other than the one that trained the policy, and run any ensemble with drop-on-disagreement and confidence weighting rather than a plain mean (the gate that judges must pass is filtering, not averaging).

## Where it comes from

- [[notes-on-judging-the-judges-confidence-and-disagreement-in-rubrics-as-rewards|Judging the Judges: Confidence and Disagreement in Rubrics as Rewards]]

## What this builds on

- [[binary-rubrics-do-not-exempt-judges-from-self-preference-bias|Binary rubrics do not exempt judges from self-preference bias]]
