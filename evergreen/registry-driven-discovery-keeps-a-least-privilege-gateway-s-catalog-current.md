---
type: "evergreen"
title: "Registry-driven discovery keeps a least-privilege gateway's catalog current"
created_at: "2026-12-30T11:07:02Z"
updated_at: "2026-12-30T11:07:02Z"
inputs: ["notes-on-zero-trust-authorization-and-discovery-for-enterprise-mcp", "a-static-catalog-least-privilege-gateway-waits-on-the-registry-that-is-coming"]
provenance_urls: ["https://arxiv.org/html/2609.22573", "https://a16z.com/a-deep-dive-into-mcp-and-the-future-of-ai-tooling/", "https://www.infoq.com/articles/building-ai-agent-gateway-mcp/", "https://martinfowler.com/articles/agentic-ai-security.html", "https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/", "https://blog.anthropic.com/building-effective-agents"]
refutation_status: "untested"
answers_questions: ["How does the MCP registry and discovery protocol keep a least-privilege gateway's catalog and grants current once new servers appear on the registry?"]
---

# Registry-driven discovery keeps a least-privilege gateway's catalog current

Agent synthesis

A static catalog behind a policy gate decays the moment servers start appearing on their own, so the missing layer is a registry that reads each server's live state instead of a hand-maintained file. According to [[notes-on-zero-trust-authorization-and-discovery-for-enterprise-mcp|the zero-trust MCP source]], an unauthenticated pre-auth metadata endpoint returns each tool, prompt, and resource with its stock schema, its required_permissions in DNF, and the server's accepted authentication methods, so a control-plane registry can index many servers without holding credentials. This is the mechanism behind the finding in [[a-static-catalog-least-privilege-gateway-waits-on-the-registry-that-is-coming|the gateway note]]: a catalog that is correct at design time is wrong the moment the registry changes.

One declarative annotation feeds all three surfaces, so they cannot drift apart. The pre-auth endpoint serializes _required_permissions into the response, PermissionFilterMiddleware trims list_tools to authorized components, and @require_permissions enforces the same DNF at invocation; omitting the decorator also unmarks the tool for the filter. Deployment evidence is concrete: in a seven-day PayPal trace, the introspection cache served 96.1% of verifications from local memory at 9.9 ms p50 versus 296 ms p50 on a miss, and pre-auth metadata replaced hand-maintained YAML manifests that drifted from the live servers.

Visibility filtering shapes what the agent attempts, but it is not a boundary. In the four-LLM adversarial sweep, an in-body-check-only server exposed the forbidden restart_pod 152/720 times (21.1%), while filter-only and with-decorator both reached 0/720; a scripted client that obtains a hidden tool's name through any side channel still calls it directly under filter-only, and models repeated the forbidden name in up to 94% of cells where the prompt let them infer it. The decorator closes that gap at invocation, and both layers read the same annotation, so the catalog, the listing, and the enforcement stay in lockstep.

In [[a-static-catalog-least-privilege-gateway-waits-on-the-registry-that-is-coming|the gateway note]], the advice is to pin the registry and re-check grants on every change; once the registry reads live state, that advice becomes structural: pin the catalog to the live server set, re-check grants on every appearance of a new server, and never serve the catalog from a stale manifest.

## Where it comes from

- [[notes-on-zero-trust-authorization-and-discovery-for-enterprise-mcp|Zero-Trust Authorization and Discovery for Enterprise MCP]]

## What this builds on

- [[a-static-catalog-least-privilege-gateway-waits-on-the-registry-that-is-coming|A static-catalog least-privilege gateway waits on the registry that is coming]]
