---
type: "evergreen"
title: "A registry-backed gateway rejects unsigned or mis-versioned servers at routing time"
created_at: "2026-12-28T11:04:13Z"
updated_at: "2026-12-28T11:04:13Z"
inputs: ["notes-on-mcp-server-registry-discovery-versioning-trust", "a-static-catalog-least-privilege-gateway-waits-on-the-registry-that-is-coming"]
provenance_urls: ["https://mcp-beast.ai/blog/mcp-server-registry", "https://a16z.com/a-deep-dive-into-mcp-and-the-future-of-ai-tooling/", "https://www.infoq.com/articles/building-ai-agent-gateway-mcp/", "https://martinfowler.com/articles/agentic-ai-security.html", "https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/", "https://blog.anthropic.com/building-effective-agents"]
refutation_status: "untested"
answers_questions: ["What does the malicious-server dynamic mean for a static-catalog gateway once the MCP registry launches?"]
---

# A registry-backed gateway rejects unsigned or mis-versioned servers at routing time

Agent synthesis

A static catalog behind a policy gate ages out the moment servers appear on their own. The registry is the runtime counterpart: a governed catalog of discovery metadata, version history, and provenance that the gateway queries on every request, turning a design-time snapshot into a live control. According to [[notes-on-mcp-server-registry-discovery-versioning-trust|the registry article]], the registry exposes three discovery layers: human browsing, machine resolution by the gateway at runtime, and policy-gated enumeration so a contractor's agent cannot list every internal server. A gateway wired to it refuses to route to unregistered servers, and repeated failed attempts to reach an unregistered server are worth monitoring as a misconfiguration or supply-chain signal.

The malicious-server dynamic is what the registry settles. Without a catalog, agents connect to outdated, unvetted, or tampered endpoints with no indication anything is wrong, and the failure surfaces weeks later in a log. With one, signing and vetting become enforced: each published version is signed by the publishing team's key, and the gateway rejects unsigned or signature-mismatched servers rather than flagging them. Vetting is tracked as a structured field (unreviewed, approved, conditionally-approved, rejected) with reviewer and conditions, so the registry becomes the audit trail a static catalog never was.

Versioning is the second axis. Breaking schema changes increment the major version, and the registry is the enforcement point: an agent requesting 1.0.0 does not silently receive 2.0.0. Immutable version records make audit logs meaningful, since a logged tool call is only useful if the exact server version behind it is known and retrievable. As [[a-static-catalog-least-privilege-gateway-waits-on-the-registry-that-is-coming|the static-catalog gateway note]] puts it, the stage discipline of no stage holding all three trifecta factors only holds as long as the catalog stays current; the registry is the mechanism that keeps it current. Re-review should trigger on new major versions and at least annual cadence, with shorter cycles for servers that call external APIs or handle PII.

A registry-aware gateway is the unit of deployment: the pairing, not the catalog, is the control. When the registry suspends a server for security review, the gateway picks up the change on the next policy refresh and the server goes unreachable for the agent without any configuration change; long refresh intervals leave a suspended server reachable for hours and undo the control. The practical starting point is a single private registry with explicit approval gates, adding federation or team-scoped registries only when the single catalog becomes a real bottleneck.

## Where it comes from

- [[notes-on-mcp-server-registry-discovery-versioning-trust|MCP Server Registry: Discovery, Versioning, Trust]]

## What this builds on

- [[a-static-catalog-least-privilege-gateway-waits-on-the-registry-that-is-coming|A static-catalog least-privilege gateway waits on the registry that is coming]]
