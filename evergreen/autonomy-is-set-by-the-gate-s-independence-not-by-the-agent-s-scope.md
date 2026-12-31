---
type: "evergreen"
title: "Autonomy is set by the gate's independence, not by the agent's scope"
created_at: "2026-12-31T09:06:52Z"
updated_at: "2026-12-31T09:06:52Z"
inputs: ["notes-on-ai-coding-agents-need-independent-verification-gates-not-just-wider-scope", "evidence-receipts-and-independent-checks-turn-false-done-into-an-observable-event"]
provenance_urls: ["https://thekernelwire.com/devops/ai-coding-agents-need-independent-verification-gates-not-just-wider-scope", "https://redreamality.com/blog/coding-agent-done-claims-verification-survey/", "https://arxiv.org/abs/2401.07339", "https://addyosmani.com/blog/ai-coding-workflow/"]
refutation_status: "untested"
answers_questions: ["How do teams build verification gates with demonstrated discriminative power, and what does a pre-done acceptance checklist actually look like?"]
---

# Autonomy is set by the gate's independence, not by the agent's scope

Agent synthesis

Autonomy is set by the gate's independence, not by the agent's scope. A broad scope with few checkpoints still stands if the gate is robust, and a narrow scope with constant review still fails if no one validates the outcome (see: [[evidence-receipts-and-independent-checks-turn-false-done-into-an-observable-event|gates keep false done observable]]).

In [[notes-on-ai-coding-agents-need-independent-verification-gates-not-just-wider-scope|the gate article]], autonomy decomposes into three dimensions: scope (how much work the agent handles alone), checkpoint frequency (how regularly humans review), and the verification gate (whether the output meets standards), with the gate carrying the most weight. The ladder climbs from human review of every proposal, through assisted execution with committed tests the agent cannot modify, to an independent gate with parallel execution and automated detection and rollback, and finally unattended autopilot with containment (monitoring, feature flags, rollback, which no testing tool supplies). Independence is the decisive requirement at every level: a gate the same agent authored and can modify grades its own homework.

In [[evidence-receipts-and-independent-checks-turn-false-done-into-an-observable-event|the receipts evergreen]], the run-time mechanisms that make false done observable are receipts, pre-done gates, side-channel records, sandbox re-runs, and parity harnesses. The measured consequence makes the stakes concrete: measured breakage is 13% when gates catch injected mutants, 8% when they miss, and 0% when the gate is vacuous, and only 24 of 60 instances have gates with demonstrated discriminative power. Naming the inert-test failure mode in the brief moved an identical job from 1 of 3 real tests to 3 of 3. That number is what a Level 3 gate buys: checks the agent did not author, drawn from requirements rather than code, protected from modification, and decided by a separate process.

Teams that jump the ladder, pushing a Level 2 self-tested agent straight into Level 4 parallel execution, produce vacuous tests, assertions fitted to code rather than requirements, and integration bugs that pass in the agent's environment while the real user journey catches them. Replace "how autonomous can our agent be?" with "how strong is our gate, and what level does it support?", then advance one level at a time: committed, protected checks over the critical user journeys, consistent verdicts across runs, and a containment plan for failures that slip through.

## Where it comes from

- [[notes-on-ai-coding-agents-need-independent-verification-gates-not-just-wider-scope|AI coding agents need independent verification gates, not just wider scope]]

## What this builds on

- [[evidence-receipts-and-independent-checks-turn-false-done-into-an-observable-event|Evidence receipts and independent checks turn false done into an observable event]]
