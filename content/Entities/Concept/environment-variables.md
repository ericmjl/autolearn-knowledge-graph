---
title: "environment variables"
---

Environment variables are a way to keep credentials in memory with a secrets CLI, but they are a poor fit for secrets because they are generally accessible to all processes and may end up in logs.

**Type:** Concept  
**Mentioned in:** 2 notes

## Notes that mention it

- [[Source Notes/notes-on-agent-sandbox-egress-control-outbound-allow-listing-blaxel|Notes on: Agent Sandbox Egress Control & Outbound Allow-Listing \| Blaxel]] — "environment variables are a poor fit because OWASP notes they are generally accessible to all processes and may end up in logs"
- [[Source Notes/notes-on-agentic-ai-and-security|Notes on: Agentic AI and Security]] — "keep credentials in memory via environment variables and a secrets CLI"

## Relations

- contrasts with [[Entities/Method/managed-proxy|managed proxy]] — "Credentialed calls belong behind a managed proxy. A proxy injects API keys and tokens server-side after the request leaves the sandbox, so the executing code never holds the secret; environment variables are a poor fit because OWASP notes they are generally accessible to all processes and may end up in logs" ([[Source Notes/notes-on-agent-sandbox-egress-control-outbound-allow-listing-blaxel|Notes on: Agent Sandbox Egress Control & Outbound Allow-Listing \| Blaxel]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
