---
type: "evergreen"
title: "Latent reasoning removes the readable trace; controls move to the action boundary"
created_at: "2026-12-13T02:24:01Z"
updated_at: "2026-12-13T02:24:01Z"
inputs: ["notes-on-latent-reasoning-the-trace-you-stop-getting", "probes-read-the-reasoning-boundary-to-fire-before-the-tool-call", "multi-path-reasoning-extends-chain-of-thought-to-planning"]
provenance_urls: ["https://menuagentic.com/deep-dives/reasoning-and-test-time-compute/latent-reasoning/", "https://www.goodfire.com/blog/probe-monitors-101", "https://commandline.microsoft.com/misalignment-signals-in-kimi-k3-what-probes-flag-and-where-they-peak/", "https://openai.com/index/how-we-detect-frontier-model-misalignment/", "https://arxiv.org/html/2609.19101v2", "https://lilianweng.github.io/posts/2024-11-28-reward-hacking/", "https://addyo.substack.com/p/agentic-verification", "https://hamel.dev/blog/posts/evals/", "https://arxiv.org/abs/2407.01502", "https://arxiv.org/abs/2401.07339", "https://www.goodfire.com/research/reward-hacking-activation-monitors", "https://arxiv.org/abs/2201.11903", "https://arxiv.org/abs/2305.10601"]
refutation_status: "untested"
answers_questions: ["When does multi-path reasoning (Tree of Thoughts) beat chain-of-thought in a production agent, and what does the extra compute buy in latency and tokens?"]
---

# Latent reasoning removes the readable trace; controls move to the action boundary

Agent synthesis

Latent reasoning deletes the explicit deliberation and keeps the compute, and the control plane built on the trace is what breaks. Discrete reasoning is priced twice: the reasoning tokens are billed as output, the same tokens are carried as context on every later turn of the agent loop, and serial decode at a few dozen tokens per second dominates the latency of a reasoning-heavy turn. Latent reasoning breaks that coupling: 32 recurrent steps on the final position, no decode, no sampling, zero tokens of context, billed as compute. The trade is not tokens for accuracy; it is the only readable account of the run, traded for accuracy.

According to [[notes-on-latent-reasoning-the-trace-you-stop-getting|the latent-reasoning source]], five artifacts in a running production stack stop existing on a latent model: the pre-execution monitor that classifies the plan before a consequential tool call, process scoring in evals, the triage transcript an incident reviewer opens first, the explanation of record a regulated workflow owes, and drift detection on the reasoning itself. None is a research programme; each is a running piece of software with a dashboard and an owner, and each one's input is a string that is about to become a null.

The pre-execution probe makes the cost concrete. In [[probes-read-the-reasoning-boundary-to-fire-before-the-tool-call|the probe note]], the read position chosen at the reasoning boundary moves the first alert from after the action to before it, since the model commits to the action inside the reasoning it hides. That is exactly the control latent reasoning deletes: the boundary moves from a readable </think> token to a residual-stream vector. In [[multi-path-reasoning-extends-chain-of-thought-to-planning|the multi-path note]], ToT extends chain-of-thought when a task needs exploration, lookahead, or pivotal early decisions, with GPT-4 at 4% on Game of 24 against 74% for ToT. The planning depth is bought with the same compute and the same trace, so the pre-action alert moves downstream of the action on a latent model and the reviewer loses the why.

The counter-argument is honest. According to [[notes-on-latent-reasoning-the-trace-you-stop-getting|the latent-reasoning source]], the chain of thought is a post-hoc rationalisation that omits the cue actually used and, under RL pressure, writes a reasoning that scores well rather than one that describes what happened; and monitoring the chain of thought catches more misbehaviour than monitoring actions and final outputs alone, because a useful channel needs only correlation and cheap readability. The trace is a noisy, high-recall, essentially free sensor. Its replacement is a linear probe on the early latent steps, where the signal concentrates in the steps that function as planning, but probes are per-model, degrade under distribution shift, need labels harvested from reasoning logs, and need white-box access that a hosted vendor does not provide. Move every control you can to the action boundary, keep a decoded sample of production traffic, put the reasoning format in the model-change checklist, and strip the reasoning out of fifty production runs to measure what the reviewer and eval can still conclude.

## Where it comes from

- [[notes-on-latent-reasoning-the-trace-you-stop-getting|Latent Reasoning & the Trace You Stop Getting]]

## What this builds on

- [[probes-read-the-reasoning-boundary-to-fire-before-the-tool-call|Probes read the reasoning boundary to fire before the tool call]]
- [[multi-path-reasoning-extends-chain-of-thought-to-planning|Multi-path reasoning extends chain-of-thought to planning]]
