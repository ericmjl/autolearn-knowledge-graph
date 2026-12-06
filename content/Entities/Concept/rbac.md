---
title: "RBAC"
---

RBAC is an access-control rule set used to restrict what agents or bots can do, such as giving sre-bot full access while restricting deploy-bot to non-prod.

**Type:** Concept  
**Mentioned in:** 3 notes

## Notes that mention it

- [[Evergreen Notes/a-least-privilege-agent-gateway-enforces-policy-outside-the-execution-path|A least-privilege agent gateway enforces policy outside the execution path]] — "policy as code, where declarative RBAC, integrity, safety, and change-window checks hold regardless of agent behavior"
- [[Source Notes/notes-on-building-a-least-privilege-ai-agent-gateway-for-infrastructure-automation-with-mcp-opa|Notes on: Building a Least-Privilege AI Agent Gateway for Infrastructure Automation with MCP, OPA, and Ephemeral Runners]] — "four non-negotiable rules: RBAC (sre-bot has full access, deploy-bot is restricted to non-prod)"
- [[Evergreen Notes/scale-sets-the-wiki-versus-rag-crossover|Scale sets the wiki-versus-RAG crossover]] — "At enterprise scale the catalog is the structurally equivalent layer: curated summaries, lineage, certification status, freshness propagation, and RBAC, connected to LLMs via MCP or API."

## Relations

- part of [[Entities/Concept/catalog|catalog]] — "At enterprise scale the catalog is the structurally equivalent layer: curated summaries, lineage, certification status, freshness propagation, and RBAC, connected to LLMs via MCP or API." ([[Evergreen Notes/scale-sets-the-wiki-versus-rag-crossover|Scale sets the wiki-versus-RAG crossover]])
- part of [[Entities/Concept/policy-as-code|policy as code]] — "policy as code, where declarative RBAC, integrity, safety, and change-window checks hold regardless of agent behavior" ([[Evergreen Notes/a-least-privilege-agent-gateway-enforces-policy-outside-the-execution-path|A least-privilege agent gateway enforces policy outside the execution path]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
