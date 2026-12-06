---
type: "source-note"
title: "Notes on: Using Claude Code dangerously skip permissions safely - Vercel"
raw: "using-claude-code-dangerously-skip-permissions-safely-vercel"
url: "https://vercel.com/i/claude-code-dangerously-skip-permissions"
created_at: "2026-12-06T07:01:53Z"
updated_at: "2026-12-06T07:01:53Z"
created: "2026-12-06T07:01:53Z"
date: "2026-12-06"
---
- Archived full text: [[using-claude-code-dangerously-skip-permissions-safely-vercel|Full archived text, with credits]]
- Link: <https://vercel.com/i/claude-code-dangerously-skip-permissions>

## What it says

Vercel's write-up for running Claude Code in bypass mode (--dangerously-skip-permissions) argues that the flag alone is not safe and that it only becomes a reasonable tradeoff once a boundary, a default-deny egress policy, and a credential layer are configured outside the agent's reach. The page walks through why bypass mode is tempting on long sessions, the checks it leaves in place, the alternatives (auto mode, CI allow lists), and the layers Vercel supplies for unattended runs: a Firecracker microVM per session, a host-side egress firewall, credential brokering, patch-based review, and budget-gated public routes.

## Claims drawn from this source

- **Permission prompts are weak protection.** In bypass mode, Claude Code runs most tool calls without asking first, including edits to folders it normally guards. Anthropic's March 2026 analysis reported that users accepted 93% of permission prompts, so approval alone does not restrict what a command can reach.
- **A whole-process boundary is required, not the built-in Bash sandbox.** Anthropic recommends running bypass sessions inside a container, a VM, or its sandbox runtime, which puts file tools, hooks, and locally launched MCP servers inside the boundary along with shell commands. Claude Code's built-in sandboxed Bash tool constrains only shell commands, while file tools, MCP servers, and hooks keep running on the host.
- **Default-deny egress must be enforced outside the boundary.** An isolated agent with unrestricted egress can still send out anything it can read. Default-deny egress works only if the agent can't edit the rules, so the sandbox firewall runs on the host outside the microVM, and policies update at runtime without restarting the sandbox so a session can install packages and then restrict the network before its first unattended tool call.
- **Credentials must never enter the sandbox.** A container running the flag won't stop a malicious project from exfiltrating accessible data, including the Claude Code credentials stored in ~/.claude. The page recommends leaving ~/.ssh and cloud credential files unmounted, preferring repository-scoped or short-lived tokens, and using a proxy outside the boundary that attaches the credential to outbound requests so the agent can use it without receiving the secret.
- **Auto mode is the less risky default for most sessions.** Auto mode replaced most approvals with a classifier model, launched as a research preview in March 2026 and became the default for Claude Pro, Max, and Team plans on August 14, 2026; from v2.1.283 it starts interactive terminal and VS Code sessions in auto mode. Auto mode pauses after 3 consecutive classifier blocks or 20 blocks in a session in interactive sessions, while a non-interactive run without a permission-prompt tool denies the action and continues working.
- **CI should use dontAsk with a scoped allow list instead of bypass.** With --permission-mode dontAsk, claude -p runs actions that need no approval and calls approved by rules, hooks, or supported mods, then denies calls that would still prompt. From v2.1.302, claude -p with no mode selected starts in Manual and denies calls that need approval unless a rule, hook, or supported approval mechanism approves them.
- **Unattended runs should review edits as patches and cap spend.** Vercel's Herdr plugin runs each terminal coding agent in its own persistent sandbox, exports only the changes since the last one as a Git patch, and checks it with git apply --check before touching the worktree; the durable-harness route refuses every request without configuring authorize and requires allowPublicSandbox: true plus a finite sessionUsd budget, with optional vmSeconds and turnUsd caps per turn.

## Entities mentioned

- [[Entities/Concept/bypass|bypass]] (Concept)
- [[Entities/Concept/default-deny-egress|default-deny egress]] (Concept)
- [[Entities/Method/dontask|dontAsk]] (Method)
- [[Entities/Method/git-patch|Git patch]] (Method)
- [[Entities/Tool/dangerously-skip-permissions|--dangerously-skip-permissions]] (Tool)
- [[Entities/Tool/auto-mode|auto mode]] (Tool)
- [[Entities/Tool/classifier-model|classifier model]] (Tool)
- [[Entities/Tool/claude-code|Claude Code]] (Tool)
- [[Entities/Tool/firecracker-microvms|Firecracker microVMs]] (Tool)
- [[Entities/Tool/herdr-plugin|Herdr plugin]] (Tool)
- [[Entities/Tool/sandbox-firewall|sandbox firewall]] (Tool)
- [[Entities/Organization/vercel|Vercel]] (Organization)
