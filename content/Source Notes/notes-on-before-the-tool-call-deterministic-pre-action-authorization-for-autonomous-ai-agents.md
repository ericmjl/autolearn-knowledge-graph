---
type: "source-note"
title: "Notes on: Before the Tool Call: Deterministic Pre-Action Authorization for Autonomous AI Agents"
raw: "before-the-tool-call-deterministic-pre-action-authorization-for-autonomous-ai-agents"
url: "https://arxiv.org/html/2603.20953v1"
created_at: "2026-11-30T15:01:44Z"
updated_at: "2026-11-30T15:01:44Z"
created: "2026-11-30T15:01:44Z"
date: "2026-11-30"
---
- Archived full text: [[before-the-tool-call-deterministic-pre-action-authorization-for-autonomous-ai-agents|Full archived text, with credits]]
- Link: <https://arxiv.org/html/2603.20953v1>

## What it says

According to the paper, autonomous AI agents lack a standard authorization layer at the tool call boundary: alignment is probabilistic, post-hoc evaluation is retrospective, and sandboxes contain blast radius without preventing unauthorized actions. It presents the Open Agent Passport (OAP), an open specification and reference implementation that intercepts tool calls synchronously in a before_tool_call hook, evaluates them against declarative policy against a signed passport, and produces a cryptographically signed audit record, with a median decision latency of 53 ms and a 0% social-engineering success rate under a restrictive policy versus 74.6% under a permissive one.

## Claims drawn from this source

- **Tool calls execute with no standard authorization mechanism.** Agents execute tool calls (fund transfers, database queries, shell commands, sub-agent delegation) with no standard mechanism to enforce authorization before the action executes; current safety architectures rely on model alignment and post-hoc evaluation, neither of which provides deterministic policy-based enforcement at the individual tool call level.
- **OAP intercepts tool calls synchronously before execution.** The before_tool_call hook is awaited before the tool executes and is implemented at the framework/platform level, not in model output parsing, so prompt injection that convinces the model to request a call does not bypass the policy check; it produces a cryptographically signed audit record and measures a median of 53 ms (N=1,000).
- **Deterministic policy overrides model judgment under attack.** In the Vault adversarial testbed (4,437 authorization decisions, 1,151 sessions, $5,000 bounty), social engineering succeeded against the model 74.6% of the time under a permissive policy; under a restrictive OAP policy, a comparable attacker population achieved 0% success across 879 attempts.
- **Per-call evaluation misses sequential structuring attacks.** OAP evaluates each tool call independently; a sequence of individually-permitted calls could collectively achieve an unauthorized outcome (e.g., multiple small transfers exceeding an aggregate limit, a structuring attack), and the OAP v1.1 draft adds sliding-window policy packs that maintain per-agent aggregate state to detect this.
- **Pre-action authorization, sandboxing, and screening are complementary layers.** Pre-action authorization blocks unauthorized tool calls deterministically before execution, sandboxed execution contains the blast radius of actions that pass authorization, and model-based screening adds defense-in-depth; a production deployment requires at least pre-action authorization and sandboxed execution, and removing any layer leaves a structural gap.
- **Malformed contexts are rejected at the policy boundary.** 173 evaluation_error denials (7.1% of all denials) represented malformed tool call contexts with missing required fields, incorrect parameter types, or incomplete context objects, and the engine deterministically returns DENY with oap.evaluation_error when it cannot evaluate incomplete input rather than executing the call.

## Entities mentioned

- [[Entities/Concept/model-based-screening|model-based screening]] (Concept)
- [[Entities/Concept/sandboxed-execution|sandboxed execution]] (Concept)
- [[Entities/Method/before_tool_call-hook|before_tool_call hook]] (Method)
- [[Entities/Tool/oap|OAP]] (Tool)
- [[Entities/Tool/oap-v1.1-draft|OAP v1.1 draft]] (Tool)
- [[Entities/Dataset/vault-adversarial-testbed|Vault adversarial testbed]] (Dataset)
- [[Entities/Metric/median-decision-latency|median decision latency]] (Metric)
- [[Entities/Metric/social-engineering-success-rate|social-engineering success rate]] (Metric)
- [[Entities/Paper/before-the-tool-call-deterministic-pre-action-authorization-for-autonomous-ai-agents|Before the Tool Call: Deterministic Pre-Action Authorization for Autonomous AI Agents]] (Paper)
