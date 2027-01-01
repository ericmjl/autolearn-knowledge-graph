---
type: "evergreen"
title: "OAuth step-up scopes make per-tool grants re-checkable in a registry-tracked gateway"
created_at: "2027-01-01T23:09:16Z"
updated_at: "2027-01-01T23:09:16Z"
inputs: ["notes-on-understanding-authorization-in-mcp-model-context-protocol", "a-static-catalog-least-privilege-gateway-waits-on-the-registry-that-is-coming"]
provenance_urls: ["https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/authorization", "https://a16z.com/a-deep-dive-into-mcp-and-the-future-of-ai-tooling/", "https://www.infoq.com/articles/building-ai-agent-gateway-mcp/", "https://martinfowler.com/articles/agentic-ai-security.html", "https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/", "https://blog.anthropic.com/building-effective-agents"]
refutation_status: "untested"
answers_questions: ["How does the coming MCP registry and discovery protocol define per-tool permissions and re-validation so a least-privilege gateway can track it?"]
---

# OAuth step-up scopes make per-tool grants re-checkable in a registry-tracked gateway

Agent synthesis

A least-privilege gateway that tracks the MCP registry still needs the per-call check to mean something, and OAuth 2.1 step-up scopes are what make that check re-validatable. In [[notes-on-understanding-authorization-in-mcp-model-context-protocol|the authorization source]], an MCP server is an OAuth 2.1 resource server: it validates access tokens rather than issuing them, and an unauthenticated request earns a 401 challenge whose WWW-Authenticate header points at the Protected Resource Metadata document and names the scopes needed. The client then validates the PRM resource against the exact URL it connects to, requires the issuer in the authorization server metadata to match, refuses to proceed if code_challenge_methods_supported is absent, runs the user consent flow with PKCE and a resource parameter pinned to the MCP server URL, and sends the access token in the Authorization header only.

The server re-checks the token on every request: signature, issuer, audience, and lifetime, rejecting a token that was not issued for it. When a valid token lacks a scope, the server answers 403 with an insufficient_scope challenge and the client starts a step-up flow, requesting the challenge scopes together with the scopes it requested before, with retries limited. Scope minimization keeps the candidate surface small (only basic scopes in scopes_supported) and audience pinning keeps a token minted for one server from working on another. Short-lived access tokens with refresh-token rotation for public clients shrink the window in which a stolen token works.

This is the per-tool unit the registry is missing. In [[a-static-catalog-least-privilege-gateway-waits-on-the-registry-that-is-coming|the gateway note]], the fix for catalog staleness is to re-check grants whenever the registry changes; the authorization flow supplies the grammar for that check: a named scope per tool, a challenge per missing scope, and an audience pin per server. Pin the registry, re-check grants on every appearance of a new server, handle 403 insufficient_scope step-ups with retry limits, keep scopes minimized, and move session-level OAuth 2.1 toward per-tool scopes as the registry grows.

## Where it comes from

- [[notes-on-understanding-authorization-in-mcp-model-context-protocol|Understanding Authorization in MCP - Model Context Protocol]]

## What this builds on

- [[a-static-catalog-least-privilege-gateway-waits-on-the-registry-that-is-coming|A static-catalog least-privilege gateway waits on the registry that is coming]]
