---
type: "source-note"
title: "Notes on: Latent Reasoning & the Trace You Stop Getting"
raw: "latent-reasoning-the-trace-you-stop-getting"
url: "https://menuagentic.com/deep-dives/reasoning-and-test-time-compute/latent-reasoning/"
created_at: "2026-12-13T02:12:19Z"
updated_at: "2026-12-13T02:12:19Z"
---

# Notes on: Latent Reasoning & the Trace You Stop Getting

- Source: [[latent-reasoning-the-trace-you-stop-getting]]
- Link: <https://menuagentic.com/deep-dives/reasoning-and-test-time-compute/latent-reasoning/>

## What it says

Latent reasoning replaces the model's explicit text of its thinking with hidden computation, trading the readable trace for compute and speed. Every control that reads the plan, from the pre-execution monitor to eval scoring, the triage transcript, the explanation of record, and drift detection on the reasoning, depends on that trace, and it loses its input on a latent model. The loss is not fatal but it is a different control posture: the trace is a noisy, high-recall, essentially free sensor, and the replacement sensor (a linear probe on the early latent steps) is per-model, degrades under shift, needs labels harvested from reasoning logs, and needs white-box access that a hosted vendor does not provide. The fix is to move controls to the action boundary, make the verifier carry the weight the trace was carrying, and measure what the reviewer and eval can still conclude.

## Claims drawn from this source

- **Latent reasoning trades the readable trace for compute.** Latent reasoning deletes the accident that the model deliberates in words and words go in a log, in exchange for compute, and it is the most efficient form of test-time scaling anyone has demonstrated.
- **Continuous thought never becomes text.** Coconut (Hao et al., arXiv 2412.06769) feeds the hidden state straight back in as the next input embedding instead of sampling it into a token, so nothing is decoded and the thought is never forced to collapse onto a single next step.
- **Recurrent depth spends compute without parameters or traces.** Geiping et al. (arXiv 2502.05171) give a 3.5B-parameter Huginn, trained on 800B tokens, a core block that unrolls an arbitrary number of times at inference; at up to 50 loops the authors report effective compute in the range of a 50B-parameter model.
- **A continuous thought vector holds a superposition of search frontiers.** A two-layer transformer with D steps of continuous chain-of-thought solves directed-graph reachability, where D is the graph's diameter, while the best known bound for constant-depth transformers using discrete CoT is O(n2) decoding steps over n vertices; each latent vector holds a superposition of search frontiers, so one autoregressive step advances a breadth-first search rather than one path.
- **Discrete reasoning is priced twice.** You pay for the reasoning tokens as output and again as context on every subsequent turn of the agent loop, and serial decoding at a few dozen tokens per second is the single largest contributor to the latency of a reasoning-heavy turn; latent reasoning breaks the coupling between amount of deliberation and length of context.
- **Five artifacts in production stacks lose their input.** The pre-execution monitor, process scoring in evals, the triage transcript, the explanation of record, and drift detection on the reasoning all read the trace, and each one's input is a string that is about to become a null.
- **An unfaithful trace still catches more misbehaviour than actions alone.** Models produce post-hoc rationalisations, yet a cross-lab position paper on monitorability (arXiv 2507.11473) makes the load-bearing empirical claim that in almost every setting studied, monitoring the chain of thought catches more misbehaviour than monitoring actions and final outputs alone; a channel does not need to be truthful to be useful, it needs to be correlated with the thing you are trying to catch and cheap to read.
- **Probes read latent steps that text classifiers cannot, when you have white-box access.** A latent reasoning step is unreadable by a text classifier and perfectly readable by a linear probe, and early work (arXiv 2604.23460) reports that the signal is concentrated in the early latent steps that function as planning; probes are per-model and per-layer, degrade under distribution shift, need labels that today live in the reasoning logs, and need white-box access that a hosted vendor does not provide.
