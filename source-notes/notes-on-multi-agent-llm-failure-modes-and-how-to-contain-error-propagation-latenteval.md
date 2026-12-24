---
type: "source-note"
title: "Notes on: Multi-agent LLM failure modes, and how to contain error propagation | LatentEval"
raw: "multi-agent-llm-failure-modes-and-how-to-contain-error-propagation-latenteval"
url: "https://latenteval.ai/research/multi-agent-failure-modes"
created_at: "2026-12-24T11:03:18Z"
updated_at: "2026-12-24T11:03:18Z"
---

# Notes on: Multi-agent LLM failure modes, and how to contain error propagation | LatentEval

- Source: [[multi-agent-llm-failure-modes-and-how-to-contain-error-propagation-latenteval]]
- Link: <https://latenteval.ai/research/multi-agent-failure-modes>

## What it says

LatentEval maps multi-agent LLM failures onto the MAST taxonomy of 14 failure modes (grounded in 150 expert-annotated traces at kappa 0.88, scaled to 1,642 traces across seven frameworks), grouped into three families: system-design and specification failures, inter-agent misalignment, and verification and termination gaps. The synthesis: error propagation is the defining mechanism of multi-agent failure, and the durable fix is containment that bounds a fault's reach rather than recovery that re-runs a failed step, so containment reshapes the reliability curve while per-step hardening only shifts it.

## Claims drawn from this source

- **MAST grounds 14 failure modes in 150 expert-annotated traces (kappa 0.88), scaled to 1,642 traces across seven frameworks.** The taxonomy sorts failures into three families: system-design and specification faults, inter-agent misalignment, and verification and termination gaps. In MAST's own corpus, system-design and specification failures are the single largest category, inter-agent misalignment second, and verification the smallest.
- **At 95% per-step reliability, a twenty-hop workflow succeeds roughly one time in three.** End-to-end success of an N-hop chain equals p raised to the N. At 90% per step the same workflow succeeds about one time in eight; at 99% it succeeds four times in five. These are deterministic results from the stated independence assumption, not measured benchmarks.
- **System-design and inter-agent failures spread, while verification failures escape.** The first two categories need containment at the source; the verification category needs a gate at the exit, because a wrong answer already emitted cannot be pulled back. Recovery alone does nothing for either once corrupted state has been read by a downstream agent.
- **Blackboard topologies have the widest propagation radius.** A shared-state blackboard inherits one poisoned write globally rather than passing faults hop by hop. Debate can correct errors or amplify them, depending on whether the panel is genuinely independent; three agents seeded from the same context give one opinion sampled three times, so majority vote over correlated samples reports agreement, not correctness.
- **Containment levers include circuit breakers, idempotent actions, bounded error-correction, failure-domain isolation, and independent verification gates.** These come from cascading-failure resilience patterns: a circuit breaker at the orchestration layer stops routing through a low-confidence agent, idempotent steps make repetition a no-op, bounded error-correction caps the self-heal cascade, failure-domain isolation confines a poisoned write to its own domain (a mediating gateway is the natural enforcement point), and an exit gate the producing agents cannot overrule turns verification from an escape hatch into a wall.
- **Containment is measured by fault injection, not passive observation.** Inject a controlled fault at a known point, trace how far it propagates, and repeat enough times to put a confidence interval on the containment rate. The page's worked illustration: 100 identical injected faults into a three-agent chain, with stage gates quarantining the fault at the first hop 80 times, the second hop 15 times, and letting it reach the output 5 times, gives an 80% one-hop containment rate and a mean propagation depth of 1.25 hops.
