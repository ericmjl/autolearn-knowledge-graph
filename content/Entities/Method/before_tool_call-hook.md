---
title: "before_tool_call hook"
---

The before_tool_call hook is a framework/platform-level mechanism awaited before a tool executes, intercepting tool calls synchronously so prompt injection cannot bypass the policy check; it produces a cryptographically signed audit record and measures a median of 53 ms (N=1,000).

**Type:** Method  
**Mentioned in:** 1 note

## Notes that mention it

- [[Source Notes/notes-on-before-the-tool-call-deterministic-pre-action-authorization-for-autonomous-ai-agents|Notes on: Before the Tool Call: Deterministic Pre-Action Authorization for Autonomous AI Agents]] — "The before_tool_call hook is awaited before the tool executes"

## Relations

No verified relations yet.

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
