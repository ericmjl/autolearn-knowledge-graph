---
type: "evergreen"
title: "Unattended bypass mode holds only when egress and credentials live outside the sandbox"
created_at: "2026-12-06T07:04:35Z"
updated_at: "2026-12-06T07:04:35Z"
inputs: ["notes-on-using-claude-code-dangerously-skip-permissions-safely-vercel", "egress-control-is-the-boundary-that-makes-unattended-sandboxes-real"]
provenance_urls: ["https://vercel.com/i/claude-code-dangerously-skip-permissions", "https://blaxel.ai/blog/sandbox-egress-control-outbound-allow-listing", "https://simonwillison.net/2026/Aug/27/breaking-claude-code-opus-5-auto-mode/", "https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/", "https://en.wikipedia.org/wiki/Software_agent"]
refutation_status: "untested"
answers_questions: ["How should teams audit outbound traffic and set default-deny egress for unattended agent sandboxes?"]
created: "2026-12-06T07:04:35Z"
date: "2026-12-06"
---
Agent synthesis

Unattended bypass mode survives only when the boundary, the egress rule set, and the credential layer all live outside the agent's reach. The Vercel source on Claude Code's skip-permissions flag makes the mechanism concrete: approval prompts are weak protection, since users accepted 93% of them in Anthropic's March 2026 analysis, so a flag that silences the prompt is not itself a safety control. What makes the flag tolerable is the layering around it: a whole-process sandbox around the shell, file tools, hooks, and MCP servers, a default-deny egress policy enforced by a firewall on the host outside the VM, and credentials that never enter the sandbox at all.

The enforcement location is the load-bearing detail. An agent with control over its own firewall can edit the rules it is subject to, so the Vercel source runs the firewall on the host, not inside the microVM, and applies policies that update at runtime so a session can install packages first and then restrict the network before its first unattended tool call. Credentials follow the same rule: leave SSH keys and cloud credential files unmounted, prefer repository-scoped or short-lived tokens, and route API calls through a broker at the firewall that attaches the real key server-side, so the secret never enters the sandbox while the agent still reads and writes through it.

The sampled grounding extends this to the CI path: auto mode and scoped allow lists cover the interactive and pipeline cases, while bypass mode stays reserved for sessions inside a boundary. CI runs should use dontAsk with an --allowedTools list instead of the flag, and from v2.1.302 claude -p without a selected mode starts in Manual and denies anything that needs approval, so a pipeline can run unattended while still keeping permission checks. The combination the Vercel source recommends is microVM per session, host-side firewall with runtime-updatable deny rules, brokered credentials, patch-based review of edits before they reach the worktree, and a finite session budget before a public route goes live (see: egress control is the boundary that makes unattended sandboxes real).

According to the sampled egress evergreen, egress control is the boundary that makes unattended sandboxes real, and audit-first default-deny allow-lists plus proxy-injected credentials close the exfiltration path. The Vercel source sharpens that idea into an ownership rule: every layer must sit outside the agent's reach, and anything that lives inside the boundary (rules, keys, hooks running on the host) must be removed or fenced off. For teams adopting bypass mode, the working order is sandbox first, host-side egress policy second, brokered credentials third, and patch review and budget caps on top.

## Where it comes from

- [[notes-on-using-claude-code-dangerously-skip-permissions-safely-vercel|Using Claude Code dangerously skip permissions safely - Vercel]]

## What this builds on

- [[egress-control-is-the-boundary-that-makes-unattended-sandboxes-real|Egress control is the boundary that makes unattended sandboxes real]]

## Entities mentioned

- [[Entities/Concept/boundary|boundary]] (Concept)
- [[Entities/Concept/budget-caps|budget caps]] (Concept)
- [[Entities/Concept/credential-layer|credential layer]] (Concept)
- [[Entities/Concept/default-deny-egress-policy|default-deny egress policy]] (Concept)
- [[Entities/Concept/egress-rule-set|egress rule set]] (Concept)
- [[Entities/Concept/skip-permissions-flag|skip-permissions flag]] (Concept)
- [[Entities/Concept/unattended-bypass-mode|Unattended bypass mode]] (Concept)
- [[Entities/Method/patch-review|patch review]] (Method)
- [[Entities/Tool/broker|broker]] (Tool)
- [[Entities/Tool/claude-code|Claude Code]] (Tool)
- [[Entities/Tool/firewall|firewall]] (Tool)
- [[Entities/Organization/vercel|Vercel]] (Organization)
