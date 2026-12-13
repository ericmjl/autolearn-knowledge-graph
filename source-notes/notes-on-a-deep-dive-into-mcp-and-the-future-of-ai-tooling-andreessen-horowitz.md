---
type: "source-note"
title: "Notes on: A Deep Dive Into MCP and the Future of AI Tooling | Andreessen Horowitz"
raw: "a-deep-dive-into-mcp-and-the-future-of-ai-tooling-andreessen-horowitz"
url: "https://a16z.com/a-deep-dive-into-mcp-and-the-future-of-ai-tooling/"
created_at: "2026-12-13T09:06:58Z"
updated_at: "2026-12-13T09:06:58Z"
---

# Notes on: A Deep Dive Into MCP and the Future of AI Tooling | Andreessen Horowitz

- Source: [[a-deep-dive-into-mcp-and-the-future-of-ai-tooling-andreessen-horowitz]]
- Link: <https://a16z.com/a-deep-dive-into-mcp-and-the-future-of-ai-tooling/>

## What it says

Yoko Li at Andreessen Horowitz lays out where Model Context Protocol (MCP) stands and what is missing from it, arguing that MCP is an agent-centric version of LSP: client-server protocols with pluggable servers, but oriented to autonomous tool use rather than reactive IDE assistance. Tool discovery today is manual, agents cannot dynamically discover or adapt to available servers, and multi-tenant hosting, authentication, authorization, and gateways are all unresolved; a registry and discovery protocol is expected to come, with marketplaces and server-hosting solutions the first step toward dynamic tool selection.

## Claims drawn from this source

- **MCP is an open protocol generalizing the LSP pattern for agent-centric execution.** MCP, introduced in November 2024, is an open protocol that lets systems provide context to AI models in a manner generalizable across integrations; LSP is mostly reactive while MCP supports autonomous AI workflows, where agents decide which tools to use, in what order, and how to chain them, and MCP also adds human-in-the-loop capabilities for humans to provide extra data and approve execution.
- **Finding and setting up servers is a manual process and agents cannot dynamically discover or adapt to available servers.** Currently, finding and setting up MCP servers requires developers to locate endpoints or scripts, configure authentication, and ensure compatibility between the server and the client; integrating new servers is time-consuming, and AI agents cannot dynamically discover or adapt to available servers.
- **A registry and discovery protocol is expected, based on Anthropic's talk at the AI engineer conference.** Based on Anthropic's talk at the AI engineer conference last month, a MCP server registry and discovery protocol is coming, which could unlock the next phase of adoption for MCP servers.
- **MCP marketplaces and server-hosting solutions are the first step toward dynamic tool selection.** A new wave of MCP marketplace and server-hosting solutions is emerging to make MCP server-discovery possible: marketplaces like Mintlify's mcpt, Smithery, and OpenTools make it easier for developers to discover, share, and contribute new MCP servers, much like how npm transformed package management for JavaScript or how RapidAPI expanded API discovery; this layer will be crucial for standardizing access to high-quality MCP servers, allowing AI agents to dynamically select and integrate tools on demand.
- **MCP lacks a built-in permissions model; authorization is session-level.** Even if a tool is authenticated, MCP lacks a built-in permissions model, so access control is at the session level, meaning a tool is either accessible or completely restricted; future authorization mechanisms could shape finer-grained controls, but today access relies on OAuth 2.1-based authorization flows that grant session-wide access once authenticated, and each agent typically requires its own session with unique authorization credentials, leading to a growing web of session-based access management.
- **MCP has no standard authentication mechanism.** MCP does not currently define a standard authentication mechanism for how clients authenticate with servers, nor a framework for how MCP servers should securely manage and delegate authentication when interacting with third-party APIs; authentication is left to individual implementations and deployment scenarios, with a unified approach needing client authentication (OAuth or API tokens), tool authentication (helper functions or wrappers for third-party APIs), and multi-user tenant-aware authentication.
- **A gateway would serve as the centralized layer for authentication, authorization, traffic management, and tool selection.** As MCP adoption scales, a gateway could act as a centralized layer for authentication, authorization, traffic management, and tool selection, similar to API gateways, enforcing access controls, routing requests to the right MCP servers, handling load balancing, and caching responses to improve efficiency; this is especially important for multi-tenant environments where different users and agents require distinct permissions.
- **Tools are a higher abstraction than APIs, scenario- and use-case-centric instead of API-centric.** The mapping from API to tools is rarely 1:1; tools are a higher abstraction that makes the most sense for agents at task execution time, instead of simply calling send_email(), an agent may opt for draft_email_and_send() that includes multiple API calls to minimize latency.
