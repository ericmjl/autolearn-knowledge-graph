---
type: "evergreen"
title: "Error coherence, not error rate, gates whether majority vote replaces verification"
created_at: "2026-12-21T08:12:01Z"
updated_at: "2026-12-21T08:12:01Z"
inputs: ["notes-on-wrong-votes-right-gradients-why-majority-vote-rewards-track-verifiable-rl", "a-same-model-verifier-must-test-disagreement-and-consensus"]
provenance_urls: ["https://www.alphaxiv.org/abs/2610.20898", "https://www.alphaxiv.org/abs/2610.00972", "https://ai.info/literacy/ai-agents/verifiers-tests-critics-outcomes", "https://stackoverflow.blog/2026/11/13/your-coding-agent-shouldn-t-grade-its-own-homework/", "https://en.wikipedia.org/wiki/Oversight", "https://en.wikipedia.org/wiki/Multi-agent_system", "https://blog.langchain.dev/langgraph-multi-agent-workflows/"]
refutation_status: "untested"
answers_questions: ["What does a same-model consensus challenger do when all ten rollouts agree and are wrong, and how does it avoid inheriting the model's blind spots?"]
---

# Error coherence, not error rate, gates whether majority vote replaces verification

Agent synthesis

Majority-vote rewards can stand in for verification only when label errors are incoherent across prompts. A prompt's own gradient accounts for less than 1% of the change in that prompt's output, so each prompt moves with the batch, and errors that share a direction across prompts leave a bias that no batch size removes.

On Qwen3-4B-Base, the noise-corrected cosine between the majority-vote update and the gold update is 0.999 (95% CI [0.965, 1.043]); five models span 0.997 to 1.013. Independently flipping 20% of gold labels keeps the alignment at 1.011, while a shared rule flipping the same 20.4% error rate forces the update to 0.287, and at 31.4% shared-rule error the update points away from gold at -0.129. On held-out MATH-500 at step 20, the base model reaches 0.747 maj@64, MV training reaches 0.772, and gold-reward training reaches 0.845; MV training repairs a wrong majority in 19.7% of problems against 7.3% for independent-half resampling.

In [[a-same-model-verifier-must-test-disagreement-and-consensus|the same-model verifier]], the disagreement resolver and the consensus challenger split the rollout pool's failure modes, because a correct value hidden inside disagreement and an error shared by every rollout pull in opposite directions. [[notes-on-wrong-votes-right-gradients-why-majority-vote-rewards-track-verifiable-rl|The source note]] [[notes-on-wrong-votes-right-gradients-why-majority-vote-rewards-track-verifiable-rl|the majority-vote source note]] adds the concrete mechanism that makes a shared-direction error survive aggregation: a shared misconception pushes the same error into every prompt, and coherent errors leave a directional bias regardless of batch size. The challenger must attack shared-direction errors, not only per-claim disagreement (see: [[a-same-model-verifier-must-test-disagreement-and-consensus|a same-model verifier must test disagreement and consensus]]). Treat a clean consensus as unresolved, not settled.

## Where it comes from

- [[notes-on-wrong-votes-right-gradients-why-majority-vote-rewards-track-verifiable-rl|Wrong Votes, Right Gradients: Why Majority-Vote Rewards Track Verifiable RL]]

## What this builds on

- [[a-same-model-verifier-must-test-disagreement-and-consensus|A same-model verifier must test disagreement and consensus]]
