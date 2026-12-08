---
type: "source-note"
title: "Notes on: The enterprise guide to securing coding agents"
raw: "the-enterprise-guide-to-securing-coding-agents"
url: "https://claude.com/resources/articles/enterprise-guide-to-securing-coding-agents"
created_at: "2026-12-08T22:02:43Z"
updated_at: "2026-12-08T22:02:43Z"
---

# Notes on: The enterprise guide to securing coding agents

- Source: [[the-enterprise-guide-to-securing-coding-agents]]
- Link: <https://claude.com/resources/articles/enterprise-guide-to-securing-coding-agents>

## What it says

Anthropic's guide for security and technical leaders scaling Claude Code. It splits defense into two layers: a judgment layer (alignment training, prompt injection probes, an auto mode classifier) and a fixed boundary layer (permission rules, Bash command analysis, hooks, sandboxing, egress allowlisting). The guide stresses that configuration is silently fragile: managed settings reach a session through three sources (server-managed settings, MDM/OS policy, a managed settings file), and by default the runtime applies only the highest-ranked source with no warning, so an MDM-enabled sandbox and a managed-settings-file egress allowlist collapse into one. The fix is to deliver settings by one route, set managedSourcesBehavior to "merge" if needed, and confirm with /status which sources applied. The guide adds per-agent GitHub App identities held outside the environment, credential masking, hooks that fail closed, and a two-week pilot on a low-tier repository whose logs (classifier denials, sandbox blocks, unsandboxed retry attempts, refused egress) get reviewed before widening the rollout.

## Claims drawn from this source

- **A layered defense beats a single control.** A compromised or misaligned agent must get past two layers before it can do damage: a judgment layer (alignment training, injection probes, auto mode classifier) and a fixed boundary layer (permission rules, command analysis, hooks, sandbox, egress allowlisting).
- **Managed settings apply from one source only.** Managed settings reach a session via server-managed settings, an MDM or OS-level policy, or a managed settings file, in that priority order. By default Claude Code applies only the highest-ranked source and ignores the others, with no warning: an MDM profile that turns on the sandbox means a managed settings file that holds the egress allowlist never applies.
- **A hardened configuration needs one route and a runtime check.** The fix is to deliver managed settings by one route, or set managedSourcesBehavior to merge, and to run /status on a test machine to confirm which sources applied.
- **The agent gets its own identity, not the developer's.** CI/CD pipelines should run the agent under its own identity, one you can scope and revoke without touching any developer's account; for example, Claude Code's GitHub Action runs as its own GitHub App and its work arrives under its own name.
- **A failed hook must not let the call through.** By default a hook that fails or times out lets the call through; the guide recommends setting onFailure to block, and using allowManagedHooksOnly so the only hooks reaching the agent are ones the platform team put there.
- **A two-week pilot on one repository is the real test.** The pilot checklist tier-ranks repositories, picks a low-tier one, deploys the central policy baseline (strict sandbox, credential-path deny rules, masking, egress allowlist, auto mode, a default cloud environment), runs for two weeks unchanged, then reviews classifier denials, sandbox blocks, unsandboxed retry attempts, and refused egress, treating each as either a control doing its job or a legitimate need the baseline missed.
- **A domain allowlist cannot tell your account from an attacker's.** If github.com is allowed, the agent can push to a repository the attacker owns; DNS is a second exfiltration route because data can be encoded into the names an agent looks up, and once a token leaks an attacker can use it from anywhere so egress filtering never sees the request.
