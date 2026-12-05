---
title: "managed proxy"
---

A managed proxy is a server-side proxy that injects API keys and tokens after the request leaves the sandbox, so the executing code never holds the secret.

**Type:** Method  
**Mentioned in:** 1 note

## Notes that mention it

- [[Source Notes/notes-on-agent-sandbox-egress-control-outbound-allow-listing-blaxel|Notes on: Agent Sandbox Egress Control & Outbound Allow-Listing \| Blaxel]] — "Credentialed calls belong behind a managed proxy."

## Relations

- contrasts with [[Entities/Concept/environment-variables|environment variables]] — "Credentialed calls belong behind a managed proxy. A proxy injects API keys and tokens server-side after the request leaves the sandbox, so the executing code never holds the secret; environment variables are a poor fit because OWASP notes they are generally accessible to all processes and may end up in logs" ([[Source Notes/notes-on-agent-sandbox-egress-control-outbound-allow-listing-blaxel|Notes on: Agent Sandbox Egress Control & Outbound Allow-Listing \| Blaxel]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
