---
type: "evergreen"
title: "Trained solvability judgment turns multi-turn abstention into a verifiable skill"
created_at: "2027-01-01T09:06:47Z"
updated_at: "2027-01-01T09:06:47Z"
inputs: ["notes-on-mitigating-lost-in-multi-turn-conversation-via-curriculum-rl-with-verifiable-accuracy-and", "structured-abstention-rationales-turn-judge-refusal-into-a-coordination-signal", "sft-on-synthetic-multi-turn-trajectories-lifts-small-verifiers-past-large-outcome-reward"]
provenance_urls: ["https://arxiv.org/html/2510.18731", "https://arxiv.org/html/2606.18668", "https://arxiv.org/html/2611.09291v1", "https://mlflow.org/articles/llm-judge-calibration/", "https://hamel.dev/blog/posts/decision-model-evals/", "https://hamel.dev/blog/posts/evals/", "https://arxiv.org/abs/2407.01502", "https://arxiv.org/html/2604.16004v1", "https://www.ai21.com/blog/you-need-a-verifier/", "https://en.wikipedia.org/wiki/Oversight", "https://en.wikipedia.org/wiki/Multi-agent_system", "https://blog.langchain.dev/langgraph-multi-agent-workflows/"]
refutation_status: "untested"
answers_questions: ["How should a bidirectional verifier abstain or degrade confidence when the forward and backward traces give inconclusive results, and how does that interact with best-of-N selection?"]
---

# Trained solvability judgment turns multi-turn abstention into a verifiable skill

Agent synthesis

Multi-turn models answer too early, so abstention is the honest signal, not a score. In [[notes-on-mitigating-lost-in-multi-turn-conversation-via-curriculum-rl-with-verifiable-accuracy-and|the RLAAR source]], a competence-gated curriculum mixes an accuracy reward with an abstention reward, gating the shard count on a moving-average reward above a threshold ratio of the Stage 1 baseline, so the policy learns to judge solvability turn by turn instead of guessing. The payoff is large: LiC moves from 62.6% to 75.1% and calibrated abstention from 33.5% to 73.4% across math and code, with math near 0.9, and the abstention reward is trained as a valuable terminal action, not a fallback.

The protocol layer comes from [[structured-abstention-rationales-turn-judge-refusal-into-a-coordination-signal|structured abstention rationales]]: an abstention that carries a taxonomy category and a written rationale is a coordination signal a coordinator can act on, and abstention share at scale means the inputs, not the prompt, are missing the evidence. [[sft-on-synthetic-multi-turn-trajectories-lifts-small-verifiers-past-large-outcome-reward|The multi-turn verifier note]] adds the inference-time side: one 4B model plays both a forward role (premises to conclusion) and a backward role (conclusion back to constraints), and it survives Best-of-N. When those two traces disagree, the verifier should not mint a score; it should abstain with a reason, and best-of-N should drop the trace from the candidate set rather than rank it last.

Train-time solvability judgment and inference-time abstention are the same loop: the reward-shaped training makes abstention a known action, the rationale carries the reason, and best-of-N enforces it. Instrument the abstention path end to end, and treat an abstained trace as evidence of a missing answer (see: [[structured-abstention-rationales-turn-judge-refusal-into-a-coordination-signal|abstention carries the reason that makes it actionable]]). Start with the abstention share as a canary on any multi-turn verifier before trusting a threshold.

## Where it comes from

- [[notes-on-mitigating-lost-in-multi-turn-conversation-via-curriculum-rl-with-verifiable-accuracy-and|Mitigating Lost in Multi-turn Conversation via Curriculum RL with Verifiable Accuracy and Abstention Rewards]]

## What this builds on

- [[structured-abstention-rationales-turn-judge-refusal-into-a-coordination-signal|Structured abstention rationales turn judge refusal into a coordination signal]]
- [[sft-on-synthetic-multi-turn-trajectories-lifts-small-verifiers-past-large-outcome-reward|SFT on synthetic multi-turn trajectories lifts small verifiers past large outcome reward models]]
