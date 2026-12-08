---
type: "source-note"
title: "Notes on: Agent Harnesses Need Their eBPF"
raw: "agent-harnesses-need-their-ebpf"
url: "https://ut-infraai.github.io/2026/12/01/agent-harnesses-need-their-ebpf/"
created_at: "2026-12-08T23:04:19Z"
updated_at: "2026-12-08T23:04:19Z"
---

# Notes on: Agent Harnesses Need Their eBPF

- Source: [[agent-harnesses-need-their-ebpf]]
- Link: <https://ut-infraai.github.io/2026/12/01/agent-harnesses-need-their-ebpf/>

## What it says

The authors of ext, a safe self-improving agent harness inspired by eBPF, argue that protection in an extensible harness must live in the mechanism layer, not in in-context text or in the agent. The harness owns mechanisms and invariants such as token accounting, context rendering, cost reservation, and the task statement; the agent only writes narrow, typed-hook policies in a restricted loop-free DSL, and a Z3 SMT verifier proves each policy satisfies the built-in and operator-specified rules before it loads. Their reported evaluation shows strong gains at comparable cost: long-horizon success from 92% to 100%, multi-hop research QA full success from 33% to 53%, and Opus coding solves from 14/27 to 22/27 with one reusable policy, with zero rule violations across 556 audited runs.

## Claims drawn from this source

- **The harness owns the mechanisms; the agent only authors narrow, typed-hook policies.** The design splits the harness into a protected mechanism layer (token accounting, context rendering, output storage, cost reservation, task-statement preservation) and a policy layer the agent authors through loop-free, restricted-language hooks. Policies can only read the typed state exposed by each hook and return values of the expected type.
- **Every policy must pass SMT verification before it loads.** ext translates each hook into a logical expression and asks Z3 whether any valid input violates a rule; a policy passes only when no counterexample exists, in about 24 ms per load. Z3 counterexamples go back to the authoring model for repair.
- **Verification, not runtime guardrails, catches silent rule-breaking.** In the authors' tests, crash rollback missed every silently rule-breaking edit, benchmark gates accepted most broken edits on task success alone, regression tests missed edge cases, and LLM review with prose rules over-rejected harmless edits. In two mutation studies (1,890 policy mutations) the verifier caught every violation fuzzing found plus 26 more; across 562 agent-written policies every policy passed within four repair rounds with zero fallbacks.
- **The verifier and harness code stay out of reach of the agent.** The trusted computing base includes the host-side proxy, the mechanisms that collect execution state, the policy loader and execution engine, and the verifier; agent-authored policies and model outputs are untrusted. ext attaches to unmodified harnesses such as Claude Code through native hooks and a host-side HTTP proxy outside the sandbox.
- **Operator project rules compose with defaults and are checked for conflicts.** Operators add rules such as preserving recent test output verbatim or requiring stronger-model review before completion; the verifier checks conflicts, checks that the fallback policy satisfies them, and requires every policy to satisfy both the default and project-specific rules.
- **Verified policies improve long-horizon runs at comparable cost.** ext raised Haiku's long-horizon success from 92% to 100% at 1.30x cost; full success on multi-hop research QA rose from 33% to 53% (+20 percentage points, 95% CI 6-33) at 0.92x cost excluding policy authoring; on 200K-window incident audits ext scored 199/204 and 204/204 where vanilla Sonnet 4.6 aborted both runs; Opus coding solves improved 14/27 to 22/27 with one reusable policy at the same cost.
- **A spending cap can be enforced outside the task prompt.** In a 1.2M-token incident-log QA task the operator configured a $0.30 cap outside the task prompt; the proxy reserved each call's estimated input and maximum output cost before forwarding, refused calls that would exceed the cap, and reconciled against billed cost. All six runs stayed within the cap (maximum $0.284) and five answered all three questions.
- **The runtime holds up under audit.** Host-side logs across 556 ext runs (13,717 model requests) show zero dropped task constraints, zero requests over the context budget, and zero modified test files.
