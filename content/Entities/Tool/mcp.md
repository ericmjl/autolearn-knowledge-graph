---
title: "MCP"
---

MCP (Model Context Protocol) is a tool-discovery and tool-composition protocol that lets agents discover capabilities and mix tools from different sources; its tool returns are external-text inputs that pass through an ingest path.

**Type:** Tool  
**Mentioned in:** 19 notes

## Notes that mention it

- [[Evergreen Notes/a-failure-mode-taxonomy-is-a-living-threat-modeling-tool-not-a-static-checklist|A failure-mode taxonomy is a living threat-modeling tool, not a static checklist]] — "MCP ecosystems plus computer-use agents adding attack surfaces with no pre-agent precedent"
- [[Evergreen Notes/a-least-privilege-agent-gateway-enforces-policy-outside-the-execution-path|A least-privilege agent gateway enforces policy outside the execution path]] — "the agent discovers capabilities over MCP, submits a structured request"
- [[Evergreen Notes/an-mcp-gateway-turns-tool-policy-into-a-class-level-invariant|An MCP gateway turns tool policy into a class-level invariant]] — "Securing the Model Context Protocol (MCP): Risks, Controls, and Governance"
- [[Evergreen Notes/context-packing-and-tailored-interfaces-rival-model-choice|Context packing and tailored interfaces rival model choice]] — "feed the model relevant code, docs, constraints, and pitfalls (via MCP, gitingest, or repo2txt)"
- [[Evergreen Notes/mcp-tool-mixing-expands-capability-but-risks-the-lethal-trifecta|MCP tool mixing expands capability but risks the lethal trifecta]] — "MCP lets users mix tools from different sources"
- [[Source Notes/notes-on-before-a-stray-instruction-in-a-fetched-page-drives-your-unattended-agent-tainting-inputs|Notes on: Before a Stray Instruction in a Fetched Page Drives Your Unattended Agent — Tainting Inputs to Downgrade Capabilities]] — "Web fetches, PDF reads, and MCP tool returns all pass through a single ingest() function"
- [[Source Notes/notes-on-building-a-least-privilege-ai-agent-gateway-for-infrastructure-automation-with-mcp-opa|Notes on: Building a Least-Privilege AI Agent Gateway for Infrastructure Automation with MCP, OPA, and Ephemeral Runners]] — "agents discover capabilities over MCP and submit JSON-RPC requests"
- [[Source Notes/notes-on-effective-context-engineering-for-ai-agents|Notes on: Effective context engineering for AI agents]] — "including everything outside the prompt: system instructions, tools, MCP, external data, and message history"
- [[Source Notes/notes-on-how-to-sandbox-ai-agents-in-2026-firecracker-gvisor-runtimes-isolation-strategies|Notes on: How to sandbox AI agents in 2026: Firecracker, gVisor, runtimes & isolation strategies]] — "MCP tool manifests could drive sandbox security policy"
- [[Source Notes/notes-on-introducing-advanced-tool-use-for-claude|Notes on: Introducing advanced tool use for Claude]] — "MCP evaluation accuracy"
- [[Source Notes/notes-on-llm-wiki-vs-rag-the-karpathy-concept-and-enterprise-reality|Notes on: LLM Wiki vs RAG: The Karpathy Concept and Enterprise Reality]] — "connected via MCP or API"
- [[Source Notes/notes-on-my-llm-coding-workflow-going-into-2026-addy-osmani|Notes on: My LLM coding workflow going into 2026 (Addy Osmani)]] — "use tools like MCP, gitingest, or repo2txt to package context"
- [[Source Notes/notes-on-starharness-evolving-harnesses-with-stratified-search-for-enterprise-environments|Notes on: StarHarness: Evolving Harnesses with Stratified Search for Enterprise Environments]] — "StarHarness evolves a frozen model's harness (prompts, tools, skills, MCP providers, subagents, loop config)"
- [[Source Notes/notes-on-the-agent-access-model|Notes on: The Agent Access Model]] — "MCP does not define per-tool or argument policy."
- [[Source Notes/notes-on-the-lethal-trifecta-for-ai-agents-simon-willison|Notes on: The lethal trifecta for AI agents (Simon Willison)]] — "users who mix and match tools (e.g., via MCP)"
- [[Source Notes/notes-on-what-your-agent-sandbox-can-reach-by-default-workos|Notes on: What your agent sandbox can reach by default — WorkOS]] — "file tools, MCP servers, and hooks run on the host"
- [[Evergreen Notes/scale-sets-the-wiki-versus-rag-crossover|Scale sets the wiki-versus-RAG crossover]] — "At enterprise scale the catalog is the structurally equivalent layer: curated summaries, lineage, certification status, freshness propagation, and RBAC, connected to LLMs via MCP or API."
- [[Evergreen Notes/short-lived-task-scoped-credentials-beat-standing-keys-at-the-tool-boundary|Short-lived task-scoped credentials beat standing keys at the tool boundary]] — "MCP standardizes transports and an OAuth resource-server boundary"
- [[Evergreen Notes/token-efficiency-comes-from-removing-avoidable-work-not-from-smaller-context-windows|Token efficiency comes from removing avoidable work, not from smaller context windows]] — "pruning MCP registrations the agent never calls"

## Relations

- contrasts with [[Entities/Tool/gitingest|gitingest]] — "use tools like MCP, gitingest, or repo2txt to package context" ([[Source Notes/notes-on-my-llm-coding-workflow-going-into-2026-addy-osmani|Notes on: My LLM coding workflow going into 2026 (Addy Osmani)]])
- contrasts with [[Entities/Tool/repo2txt|repo2txt]] — "use tools like MCP, gitingest, or repo2txt to package context" ([[Source Notes/notes-on-my-llm-coding-workflow-going-into-2026-addy-osmani|Notes on: My LLM coding workflow going into 2026 (Addy Osmani)]])
- part of [[Entities/Concept/context-engineering|context engineering]] — "Context engineering is the set of strategies for curating and maintaining the optimal set of tokens during LLM inference, including everything outside the prompt: system instructions, tools, MCP, external data, and message history." ([[Source Notes/notes-on-effective-context-engineering-for-ai-agents|Notes on: Effective context engineering for AI agents]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
