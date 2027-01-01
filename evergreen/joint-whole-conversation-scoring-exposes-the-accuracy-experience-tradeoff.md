---
type: "evergreen"
title: "Joint whole-conversation scoring exposes the accuracy-experience tradeoff"
created_at: "2027-01-01T19:06:26Z"
updated_at: "2027-01-01T19:06:26Z"
inputs: ["notes-on-a-new-framework-for-evaluating-voice-agents-eva", "whole-conversation-evals-catch-the-frustration-that-span-level-checks-miss", "reliability-aware-evals-must-score-pass-k-and-end-state-outcomes"]
provenance_urls: ["https://huggingface.co/blog/ServiceNow-AI/eva", "https://montecarlo.ai/blog-optimizing-agents-through-evals", "https://sierra.ai/blog/benchmarking-ai-agents", "https://eugeneyan.com/writing/public-evals", "https://arxiv.org/abs/2407.01502", "https://arxiv.org/abs/2401.07339"]
refutation_status: "untested"
answers_questions: ["How does whole-conversation satisfaction scoring interact with pass^k reliability aggregation across repeated attempts?"]
---

# Joint whole-conversation scoring exposes the accuracy-experience tradeoff

Agent synthesis

Joint whole-conversation scoring finds that accuracy and experience move against each other when spoken agents are graded on their full interaction. In [[notes-on-a-new-framework-for-evaluating-voice-agents-eva|the EVA framework]], complete multi-turn spoken conversations get scored bot-to-bot, with EVA-A (task completion, faithfulness, speech fidelity) and EVA-X (conciseness, conversation progression, turn-taking) measured on the same run. Across 20 cascade and audio-native systems, agents that perform well on task completion deliver worse user experiences, and vice versa, a tradeoff invisible to benchmarks that score only task completion.

The mechanism is the pairing of two whole-conversation axes. In [[whole-conversation-evals-catch-the-frustration-that-span-level-checks-miss|the whole-conversation eval note]], span-level checks miss the frustration a user feels across a multi-turn exchange. The repeated-attempts layer in [[notes-on-a-new-framework-for-evaluating-voice-agents-eva|the EVA framework]] sits on top of that view: it reports pass@k and pass^k over three trials per scenario, and the pass@3 to pass^3 gap is substantial across all configurations. A single green span pass says nothing about whether the user gets through the call consistently, and a single span check says nothing about whether the interaction feels natural.

The numbers push toward reporting the tradeoff, not a summary score. Task completion is necessary but insufficient: the agent can reach the correct end state while fabricating a policy detail or mispronouncing a confirmation code, and in [[reliability-aware-evals-must-score-pass-k-and-end-state-outcomes|the reliability-aware eval note]] repeated attempts expose the gap between peak and consistent performance. In [[notes-on-a-new-framework-for-evaluating-voice-agents-eva|the EVA framework]], the pass^k number captures behavioral consistency, while EVA-X captures whether the user experienced the interaction as natural and concise. A misheard character can cascade into an authentication failure, and rebooking with ancillary services is the dominant complexity breaker, so both axes fail on the same step.

Score whole conversations on both axes and report pass@k and pass^k together with per-dimension numbers, not a single task-completion average, so that the accuracy-experience tradeoff stays visible as traffic and scenarios drift.

## Where it comes from

- [[notes-on-a-new-framework-for-evaluating-voice-agents-eva|A New Framework for Evaluating Voice Agents (EVA)]]

## What this builds on

- [[whole-conversation-evals-catch-the-frustration-that-span-level-checks-miss|Whole-conversation evals catch the frustration that span-level checks miss]]
- [[reliability-aware-evals-must-score-pass-k-and-end-state-outcomes|Reliability-aware evals must score pass^k and end-state outcomes]]
