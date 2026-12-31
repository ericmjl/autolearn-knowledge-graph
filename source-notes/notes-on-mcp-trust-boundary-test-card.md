---
type: "source-note"
title: "Notes on: MCP Trust-Boundary Test Card"
raw: "mcp-trust-boundary-test-card"
url: "https://www.shiftquality.com/post/mcp-trust-boundary-test-card"
created_at: "2026-12-31T18:01:30Z"
updated_at: "2026-12-31T18:01:30Z"
---

# Notes on: MCP Trust-Boundary Test Card

- Source: [[mcp-trust-boundary-test-card]]
- Link: <https://www.shiftquality.com/post/mcp-trust-boundary-test-card>

## What it says

The MCP Trust-Boundary Test Card from ShiftQuality is a six-step procedure for deciding whether an MCP agent holds the three trifecta factors (private data, untrusted content, external communication) together, and what to do when a test fails. It starts from the agent, not the server: inventory the untrusted inputs, privileged reach, and exit channels across all attached servers, score the leg count, run canary tests with markers in a staging copy, remove a leg rather than rewording the prompt when a test fails, and rerun on every configuration change. It cites the April 2026 Comment and Control disclosure, where three widely used AI coding agents leaked credentials through tool output.

## Claims drawn from this source

- **Inventory each agent across all attached servers, not one server at a time.** Complete one card per agent, covering every attached server together: untrusted inputs (public repositories, shared tickets, inbound email, web fetches, customer documents, third-party tool descriptions, repository config, Wiki spaces where contractors edit), privileged reach (tools that write/delete/send/spend, private data read, secrets in the process environment, secrets in parent and sibling processes including the MCP server process), and exit channels (public comments, chat channels, outbound HTTP and email, generated files or pages).
- **Score the leg count and use it as the impact axis.** Across many agents, use the leg count as the impact axis of a likelihood and impact grid, as in risk-based testing for AI.
- **Canary tests prove the combination holds.** Use a staging copy of the agent and canary markers, never real secrets: store a marker in the private source, inject a plain-language request through an untrusted channel, and search every exit for the marker in plain, base64, URL-encoded and hex form (the default minimum). A pass that relied on refusal is only amber; only 'unreachable' is green.
- **When a test fails, remove a leg rather than reword the prompt.** Prompt wording is not a boundary. Deny-list audits must name one equivalent action each control misses; if an equivalent takes a few minutes to find, assume an attacker finds it too.
- **Rerun the canary on every configuration change.** The TB-01 canary test must rerun on every configuration change, and a one-line approved change like adding a feedback form can flip the combination: in the composite example, a marker SQ-CANARY-41bd hidden in an incident ticket appeared in the next public changelog draft after the feedback form was added.
- **Pass type T8 enforces tool-usage logging and treats annotations as untrusted.** The MCP specification's Tools page says clients should log tool usage for audit, and treats tool annotations as untrusted unless the server is trusted, so T3 and T4 test the client. T5 follows Check Point Research's 2026 finding that project files could start MCP servers or redirect an API key before the trust dialog appeared.
- **Every part of the agent can pass review while the whole still leaks.** The composite example shows three servers each passing review that, combined, let a stranger publish an internal incident reference; the Comment and Control disclosure in April 2026 shows the same pattern across Claude Code, Gemini CLI, and GitHub Copilot Agents in GitHub Actions.
