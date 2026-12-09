---
type: "evergreen"
title: "An egress allowlist is inert until a runtime check confirms it reached the session"
created_at: "2026-12-08T22:07:30Z"
updated_at: "2026-12-08T22:07:30Z"
inputs: ["notes-on-the-enterprise-guide-to-securing-coding-agents", "egress-allowlists-must-be-read-justified-and-paired-with-per-agent-credentials"]
provenance_urls: ["https://claude.com/resources/articles/enterprise-guide-to-securing-coding-agents", "https://workos.com/blog/agent-sandbox-egress-defaults", "https://simonwillison.net/2026/Aug/27/breaking-claude-code-opus-5-auto-mode/", "https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/", "https://en.wikipedia.org/wiki/Software_agent"]
refutation_status: "untested"
answers_questions: ["Who verifies that an egress allowlist is actually read and applied in production agent deployments, and what tooling automates that check?"]
links: [{"to": "egress-allowlists-must-be-read-justified-and-paired-with-per-agent-credentials", "rel": "extends", "why": "Note A builds on Note B’s allowlist/per-agent-credentials pairing by adding the runtime-check/precedence mechanism and pilot verification."}, {"to": "egress-control-is-the-boundary-that-makes-unattended-sandboxes-real", "rel": "extends", "why": "Note A builds on Note B's egress-control claim by adding a runtime-verification condition and precedence mechanism."}, {"to": "safety-classifiers-fail-unattended-agents-need-a-real-sandbox", "rel": "extends", "why": "A builds on B’s containment/egress point by adding the specific condition that an egress allowlist must be verified at runtime and in logs, not trusted from the file."}]
---

# An egress allowlist is inert until a runtime check confirms it reached the session

Agent synthesis

An egress allowlist is inert until a runtime check confirms it reached the session. A file on disk that reads correctly proves nothing: the settings layer decides which routes reach the session, and an allowlist on a route the runtime ignores never blocks anything.

The mechanism is precedence. Managed settings reach a Claude Code session through server-managed settings, an MDM or OS-level policy, and a managed settings file, and only server-managed settings reach Anthropic-hosted cloud sessions. By default, the runtime honors only the top-ranked route and ignores the other routes, with no warning: a MDM profile that turns on the sandbox leaves a managed settings file's egress allowlist silently inert. According to [[notes-on-the-enterprise-guide-to-securing-coding-agents|the enterprise guide source]], the fix is delivery by one route (or a managedSourcesBehavior merge), then a /status check on a test machine to confirm which sources applied.

Read status is a point in time; a second check confirms the allowlist over real activity. According to [[notes-on-the-enterprise-guide-to-securing-coding-agents|the enterprise guide source]] again, the second check is a two-week pilot on a low-tier repository: deploy the baseline (strict sandbox, credential-path deny rules, credential masking, egress allowlist, auto mode), change nothing, then review classifier denials, sandbox blocks, unsandboxed retry attempts, and refused egress. Each one is a control working or a legitimate need the baseline missed; the fix is to add the allowlist entry, not to relax a deny rule. According to [[egress-allowlists-must-be-read-justified-and-paired-with-per-agent-credentials|the sampled egress note]], the pair is necessary: the allowlist answers where data can go, not what the agent could read, so it must run together with per-agent credentials and a hardening file verified to be read. The synthesis is that the runtime check and the log review close what the static inspection cannot: the allowlist that never applied fails invisibly in the file, but it shows up in the denial logs and in the pilot.

Builders should write down which route delivers settings, verify the session's status with /status before trusting the checklist, run the two-week pilot, and treat the denial logs as the evidence, not the settings files. An egress control that no one verified never blocks anything, and the proof that it fires lives in the logs, not in the file it lives in.

## Where it comes from

- [[notes-on-the-enterprise-guide-to-securing-coding-agents|The enterprise guide to securing coding agents]]

## What this builds on

- [[egress-allowlists-must-be-read-justified-and-paired-with-per-agent-credentials|Egress allowlists must be read, justified, and paired with per-agent credentials]]

## How it relates

- Extends [[egress-allowlists-must-be-read-justified-and-paired-with-per-agent-credentials|Egress allowlists must be read, justified, and paired with per-agent credentials]]: Note A builds on Note B’s allowlist/per-agent-credentials pairing by adding the runtime-check/precedence mechanism and pilot verification.
- Extends [[egress-control-is-the-boundary-that-makes-unattended-sandboxes-real|Egress control is the boundary that makes unattended sandboxes real]]: Note A builds on Note B's egress-control claim by adding a runtime-verification condition and precedence mechanism.
- Extends [[safety-classifiers-fail-unattended-agents-need-a-real-sandbox|Safety classifiers fail; unattended agents need a real sandbox]]: A builds on B’s containment/egress point by adding the specific condition that an egress allowlist must be verified at runtime and in logs, not trusted from the file.
