---
title: "before_tool_call hook"
---

The before_tool_call hook is a framework/platform-level mechanism awaited before a tool executes, intercepting tool calls synchronously so prompt injection cannot bypass the policy check; it produces a cryptographically signed audit record and measures a median of 53 ms (N=1,000).

**Type:** Method  
**Mentioned in:** 2 notes

## Notes that mention it

- [[Source Notes/notes-on-before-the-tool-call-deterministic-pre-action-authorization-for-autonomous-ai-agents|Notes on: Before the Tool Call: Deterministic Pre-Action Authorization for Autonomous AI Agents]] — "The before_tool_call hook is awaited before the tool executes"
- [[Evergreen Notes/per-call-authorization-leaves-sequential-structuring-attacks-open|Per-call authorization leaves sequential structuring attacks open]] — "The new source formalizes this layer as the Open Agent Passport: a signed passport binds an agent to a capability scope, a declarative before_tool_call hook fires synchronously at the framework level"

## Relations

No verified relations yet.

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
