---
type: "evergreen"
title: "Looped reasoning needs a named inspection protocol, not a readable trace"
created_at: "2026-12-26T01:13:59Z"
updated_at: "2026-12-26T01:13:59Z"
inputs: ["notes-on-monitoring-latent-reasoning-in-looped-language-models", "latent-reasoning-removes-the-readable-trace-controls-move-to-the-action-boundary"]
provenance_urls: ["https://arxiv.org/abs/2610.18127", "https://menuagentic.com/deep-dives/reasoning-and-test-time-compute/latent-reasoning/", "https://www.goodfire.com/blog/probe-monitors-101", "https://commandline.microsoft.com/misalignment-signals-in-kimi-k3-what-probes-flag-and-where-they-peak/", "https://openai.com/index/how-we-detect-frontier-model-misalignment/", "https://arxiv.org/html/2609.19101v2", "https://lilianweng.github.io/posts/2024-11-28-reward-hacking/", "https://addyo.substack.com/p/agentic-verification", "https://hamel.dev/blog/posts/evals/", "https://arxiv.org/abs/2407.01502", "https://arxiv.org/abs/2401.07339", "https://www.goodfire.com/research/reward-hacking-activation-monitors", "https://arxiv.org/abs/2201.11903", "https://arxiv.org/abs/2305.10601"]
refutation_status: "untested"
answers_questions: ["How do you build a pre-execution monitor on a latent-reasoning model, given the pre-execution probe relies on a readable reasoning boundary?"]
---

# Looped reasoning needs a named inspection protocol, not a readable trace

Agent synthesis

Looped latent reasoning removes the readable trace, so a pre-execution monitor has to read the iterated state directly. In [[notes-on-monitoring-latent-reasoning-in-looped-language-models|the looped-reasoning source]], the authors build an inspection protocol rooted in mechanistic interpretability, with five diverse lenses applied to eight looped LMs from four families. The loop architecture decides what the probe reads: in carry loops like Ouro and LoopUS, the prompt is transmitted only within the looped state, so the probe reads that state instead of any boundary token; in re-read loops like Parcae and Rec-OLMo and Huginn from the Raven family, the prompt is re-supplied at every iteration, so the probe can check the re-supplied prompt against what the loop did. On the control side, according to [[latent-reasoning-removes-the-readable-trace-controls-move-to-the-action-boundary|the controls-at-the-action-boundary evergreen]], the probe fires at the reasoning boundary because the model commits to the action inside the reasoning it hides. A single probe does not survive the shift; the fix is a probe family built per loop architecture. The capture holds the abstract page only, so the naming of the five lenses is not in the captured text; what that text fixes is the need for a named inspection protocol instead of a readable trace. Build the monitor out of the state the loop leaves, re-check it when the loop architecture changes, and treat the trace-based pre-execution probe as the thing that no longer exists on a looped model.

## Where it comes from

- [[notes-on-monitoring-latent-reasoning-in-looped-language-models|Monitoring latent reasoning in looped language models]]

## What this builds on

- [[latent-reasoning-removes-the-readable-trace-controls-move-to-the-action-boundary|Latent reasoning removes the readable trace; controls move to the action boundary]]
