---
type: "evergreen"
title: "SFT on synthetic multi-turn trajectories lifts small verifiers past large outcome reward models"
created_at: "2026-12-03T02:03:59Z"
updated_at: "2026-12-03T02:03:59Z"
inputs: ["notes-on-agentv-rl-scaling-reward-modeling-with-agentic-verifier", "independent-verification-beats-shared-visibility-for-agent-quality"]
provenance_urls: ["https://arxiv.org/html/2604.16004v1", "https://www.ai21.com/blog/you-need-a-verifier/", "https://en.wikipedia.org/wiki/Oversight", "https://en.wikipedia.org/wiki/Multi-agent_system", "https://blog.langchain.dev/langgraph-multi-agent-workflows/"]
refutation_status: "untested"
answers_questions: ["What does the small-verifier SFT train and does it transfer across model families?"]
created: "2026-12-03T02:03:59Z"
date: "2026-12-03"
---
Agent synthesis

SFT on synthetic multi-turn verification trajectories, followed by RL, lifts a 4B verifier past an outcome reward model with ten times its parameters. The mechanism is bidirectional trace checking: a forward agent walks premises to conclusion for sufficiency, a backward agent walks the conclusion back to the constraints for necessity, and one 4B model learns to play both roles through rejection sampling fine-tuning and GRPO, trained on synthetic trajectories that mix correct and incorrect solutions with mixed-difficulty filtering. The evidence is on MATH500, 79.0% for Qwen3-4B, 25.2 points over the previous best outcome reward model and clear of the 70B INF-ORM baseline, holding under Best-of-N and under critique-driven refinement with negligible degradation.

This sharpens the note on independent verification (see: independent verification beats shared visibility for agent quality): a cheap judge that shares the agents' record does not overturn the popular wrong answer, but a trained verifier that starts fresh from the question and the candidate, with its own multi-turn tool-grounded search, does. AgentV-RL shows the behavior is learned and not prompted: 15K synthetic SFT samples and 50K RL rollouts, with the train-free variant already ahead of the base model (up to 2.6 points on Gaokao2023), SFT then adding ground on the synthetic engine, and RL then unlocking the deeper reasoning.

Generalization is the load-bearing claim: the same 4B bidirectional verifier transfers to LiveCodeBench code (Python-execution grounded) and HotpotQA multi-hop QA (retrieval-grounded), past what its math training alone suggests. The cost is honest: multi-turn checking inflates tokens and latency, so the forward-only and backward-only variants exist as the scalable fallback for resource-constrained settings.

Pair a trained small verifier with the checker-outside-the-shared-record discipline from the independent-verification note, and budget for the latency cost before you deploy it.

## Where it comes from

- [[notes-on-agentv-rl-scaling-reward-modeling-with-agentic-verifier|AgentV-RL: Scaling Reward Modeling with Agentic Verifier]]

## What this builds on

- [[independent-verification-beats-shared-visibility-for-agent-quality|Independent verification beats shared visibility for agent quality]]

## Entities mentioned

- [[Entities/Concept/bidirectional-trace-checking|bidirectional trace checking]] (Concept)
- [[Entities/Method/rl|RL]] (Method)
- [[Entities/Method/sft|SFT]] (Method)
- [[Entities/Tool/inf-orm|INF-ORM]] (Tool)
- [[Entities/Tool/qwen3-4b|Qwen3-4B]] (Tool)
- [[Entities/Dataset/gaokao2023|Gaokao2023]] (Dataset)
- [[Entities/Dataset/hotpotqa|HotpotQA]] (Dataset)
- [[Entities/Dataset/livecodebench|LiveCodeBench]] (Dataset)
- [[Entities/Dataset/math500|MATH500]] (Dataset)
- [[Entities/Paper/agentv-rl|AgentV-RL]] (Paper)
