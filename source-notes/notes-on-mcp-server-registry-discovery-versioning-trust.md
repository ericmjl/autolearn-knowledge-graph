---
type: "source-note"
title: "Notes on: MCP Server Registry: Discovery, Versioning, Trust"
raw: "mcp-server-registry-discovery-versioning-trust"
url: "https://mcp-beast.ai/blog/mcp-server-registry"
created_at: "2026-12-28T11:01:53Z"
updated_at: "2026-12-28T11:01:53Z"
---

# Notes on: MCP Server Registry: Discovery, Versioning, Trust

- Source: [[mcp-server-registry-discovery-versioning-trust]]
- Link: <https://mcp-beast.ai/blog/mcp-server-registry>

## What it says

The author argues that MCP servers need a governed registry because informal discovery (ad-hoc Slack links, GitHub repo READMEs, hard-coded URLs) silently connects agents to outdated, unvetted, or malicious endpoints. A registry is a catalog of discovery metadata, version history, and provenance with three discovery layers (human, machine, policy-gated), semantic versioning enforcement, signature/vet/provenance trust, and a registry-aware gateway that enforces registry state at runtime.

## Claims drawn from this source

- **A registry is a governed catalog of discovery metadata, version history, and provenance signals.** It is the fix for informal discovery where someone Slacks a colleague, a README points to a GitHub repo, or a developer hard-codes a URL; informal discovery fails at twenty servers and fails silently.
- **A registry exposes three discovery layers.** Human discovery (searchable UI/CLI for devs), machine discovery (API/well-known endpoint the gateway queries at runtime to resolve which server handles a tool name), and policy-gated discovery (caller-scoped enumeration so a contractor's agent cannot list every internal server).
- **The registry must enforce semantic versioning.** Breaking schema changes increment the major version; the registry becomes the enforcement point, so an agent requesting 1.0.0 does not silently receive 2.0.0.
- **Immutable version pinning is needed for meaningful audit logs.** In regulated industries, audit logs recording tool calls are only meaningful if the exact server version that handled each call is known and retrievable.
- **Trust needs signing, vetting, and provenance, not just signing.** Each published version should be signed by the publishing team's key and stored in the registry, with a gateway verifying the signature before routing and rejecting unsigned or mismatched servers; vetting is a structured field (unreviewed, approved, conditionally-approved, rejected) with reviewer and conditions; provenance ties the artifact back to the specific commit or pipeline run that produced it.
- **A registry alone is not a control.** The value comes from a registry-aware gateway that refuses to route to unregistered servers, rejects deprecated versions, blocks failed-signature servers, and picks up registry-state changes on the next policy refresh without touching agent configuration; long refresh intervals leave a suspended server reachable for minutes or hours.
- **A single private internal registry is the practical starting point.** Private registries are the authoritative source for production agents; federation and team-scoped registries should be added only when the single catalog becomes a bottleneck; public registries are useful as discovery but unsuitable as the sole trust anchor.
- **Re-review should be triggered by new major versions and at least annual cadence.** Servers calling external APIs or handling PII warrant shorter cycles; the registry should surface entries approaching review expiry so teams schedule re-review proactively.
