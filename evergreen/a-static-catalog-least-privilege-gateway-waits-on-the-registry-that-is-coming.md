---
type: "evergreen"
title: "A static-catalog least-privilege gateway waits on the registry that is coming"
created_at: "2026-12-13T09:16:15Z"
updated_at: "2026-12-13T09:16:15Z"
inputs: ["notes-on-a-deep-dive-into-mcp-and-the-future-of-ai-tooling-andreessen-horowitz", "a-least-privilege-agent-gateway-enforces-policy-outside-the-execution-path"]
provenance_urls: ["https://a16z.com/a-deep-dive-into-mcp-and-the-future-of-ai-tooling/", "https://www.infoq.com/articles/building-ai-agent-gateway-mcp/", "https://martinfowler.com/articles/agentic-ai-security.html", "https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/", "https://blog.anthropic.com/building-effective-agents"]
refutation_status: "untested"
answers_questions: ["How does a least-privilege agent gateway handle capability discovery over MCP when the catalog drifts and new tools appear?"]
---

# A static-catalog least-privilege gateway waits on the registry that is coming

Agent synthesis

A static catalog behind a policy gate decays the moment servers start appearing on their own; the MCP registry and discovery protocol is the missing layer that keeps that gate current. According to [[notes-on-a-deep-dive-into-mcp-and-the-future-of-ai-tooling-andreessen-horowitz|the a16z source]], MCP, introduced in November 2024, is an LSP-style open protocol built for autonomous tool use rather than reactive assistance, but today finding and setting up servers is a manual process in which agents cannot dynamically discover or adapt to available servers, and there is no standard authentication mechanism, no built-in permissions model, and authorization stops at a session-wide OAuth 2.1 grant once authenticated. According to [[a-least-privilege-agent-gateway-enforces-policy-outside-the-execution-path|the sampled gateway note]], the enforcement side of the bargain lives in the gateway, not in the agent: schema validation, OPA policy as code, ephemeral runners in unique namespaces, and a structured denial instead of silent failure.

Policy as code holds constant only while the candidate set is known, and the catalog is exactly the candidate set that drifts: servers arrive through marketplaces, shared infrastructure, and newly minted endpoints. As the registry grows, every staged grant, every OPA rule, and every session-wide authorization the gateway enforces accrues staleness, so the gateway approaches the same failure it was built to catch, a well-formed call against an access set that no longer describes reality. The fix is the registry and discovery protocol, with marketplaces like Mintlify's mcpt, Smithery, and OpenTools already emerging as the first step toward agents selecting tools on demand. A gateway wired to that supply chain can re-validate its catalog and grants on every appearance of a new server, so the identity of what an agent may do tracks the registry instead of a manually rewired policy file.

The stage discipline of [[a-least-privilege-agent-gateway-enforces-policy-outside-the-execution-path|the sampled gateway note]] (no stage holds all three trifecta factors) is only as current as the catalog it stages: an inventory that was correct at design time is wrong the moment the registry changes. Pin the registry, watch it for new servers, re-check grants on every change, and move session-level auth toward finer-grained permissions once the protocol ships.

## Where it comes from

- [[notes-on-a-deep-dive-into-mcp-and-the-future-of-ai-tooling-andreessen-horowitz|A Deep Dive Into MCP and the Future of AI Tooling | Andreessen Horowitz]]

## What this builds on

- [[a-least-privilege-agent-gateway-enforces-policy-outside-the-execution-path|A least-privilege agent gateway enforces policy outside the execution path]]
