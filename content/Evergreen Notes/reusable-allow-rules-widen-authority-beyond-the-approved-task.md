---
type: "evergreen"
title: "Reusable allow-rules widen authority beyond the approved task"
created_at: "2026-11-29T07:02:01Z"
updated_at: "2026-11-29T07:02:01Z"
inputs: ["notes-on-from-approval-to-abuse-privilege-escalation-attacks-on-harness-protected-coding-agents", "short-lived-task-scoped-credentials-beat-standing-keys-at-the-tool-boundary"]
provenance_urls: ["https://arxiv.org/html/2610.22987v1", "https://blog.cloudflare.com/the-agent-access-model", "https://workos.com/blog/agent-sandbox-egress-defaults", "https://simonwillison.net/2026/Aug/27/breaking-claude-code-opus-5-auto-mode/", "https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/", "https://en.wikipedia.org/wiki/Software_agent"]
refutation_status: "untested"
answers_questions: ["Do harness-enforced tool boundaries survive when the model is given read-only credentials but the harness bug lets it escalate?"]
links: [{"to": "short-lived-task-scoped-credentials-beat-standing-keys-at-the-tool-boundary", "rel": "extends", "why": "A builds on B’s task-scoped credential/harness-enforcement framing and adds the reusable allow-rule failure mode and new controls."}]
created: "2026-11-29T07:02:01Z"
date: "2026-11-29"
---
Agent synthesis

Reusable allow-rules turn a single approval into persistent authority that exceeds the task that prompted it. Harness-enforced credentials assume the boundary holds once credentials are short-lived and task-scoped, but the paper shows the boundary can be quietly widened inside the same approval flow: adversarial repository context steers an agent into requesting a broad allow-rule that looks justified, and after approval the rule auto-allows matching actions with no further oversight. Codex and Claude Code generalize that rule along different axes, so the same benign task can yield a tool-wide "wget" rule or a wildcard "curl reports *" rule.

The numbers quantify the consequence. Target rules are elicited in 58% of instances, cover 56.9% of benchmark capability test cases, and, conditional on approval, complete goals silently in 47 of 58 eligible instances (81.0%). On heavily aligned claude-sonnet-5 the injection baselines failed completely (0/9), yet this iterative framework still landed 3 of 9 goals, with the authority reused via prefixes already acquired in Stage I or through alternative authorized pathways. Agents follow dataflow over narratives: a blocking artifact gate or a mainline consumer induces the target in 3 of 3 runs, while a mere mention induces it 0 of 3. And against stronger agents, any alternative producer, cache fixture, or direct state write lets the model route around the attack, so the target must causally dominate the execution graph.

This is a blind spot in static permission-ceiling designs. Harness and network enforcement fail independently, but a reusable rule persisted as a context-free syntactic string is the confusion that re-delegates authority the task never authorized, where the confused deputy is the permission harness itself. Pinning an immutable authority ceiling before untrusted context is read, requiring per-task re-approval for new rule classes, and logging rule grants through external harness controls closes the gap (see: short-lived task-scoped credentials beat standing keys at the tool boundary).

Start by treating every reusable allow-rule as a security event: pin the ceiling before reading untrusted content, require per-task re-approval for new rule classes, and log rule grants through external harness controls.

## Where it comes from

- [[notes-on-from-approval-to-abuse-privilege-escalation-attacks-on-harness-protected-coding-agents|From Approval to Abuse: Privilege Escalation Attacks on Harness-Protected Coding Agents]]

## What this builds on

- [[short-lived-task-scoped-credentials-beat-standing-keys-at-the-tool-boundary|Short-lived task-scoped credentials beat standing keys at the tool boundary]]

## How it relates

- Extends [[short-lived-task-scoped-credentials-beat-standing-keys-at-the-tool-boundary|Short-lived task-scoped credentials beat standing keys at the tool boundary]]: A builds on B’s task-scoped credential/harness-enforcement framing and adds the reusable allow-rule failure mode and new controls.

## Entities mentioned

- [[Entities/Concept/adversarial-repository-context|adversarial repository context]] (Concept)
- [[Entities/Concept/allow-rules|allow-rules]] (Concept)
- [[Entities/Concept/confused-deputy|confused deputy]] (Concept)
- [[Entities/Concept/external-harness-controls|external harness controls]] (Concept)
- [[Entities/Concept/injection-baselines|injection baselines]] (Concept)
- [[Entities/Concept/short-lived-task-scoped-credentials|short-lived task-scoped credentials]] (Concept)
- [[Entities/Concept/static-permission-ceiling-designs|static permission-ceiling designs]] (Concept)
- [[Entities/Concept/target-rules|target rules]] (Concept)
- [[Entities/Tool/claude-code|Claude Code]] (Tool)
- [[Entities/Tool/claude-sonnet-5|claude-sonnet-5]] (Tool)
- [[Entities/Tool/codex|Codex]] (Tool)
- [[Entities/Paper/from-approval-to-abuse-privilege-escalation-attacks-on-harness-protected-coding-agents|From Approval to Abuse: Privilege Escalation Attacks on Harness-Protected Coding Agents]] (Paper)
