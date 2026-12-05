---
title: "gVisor"
---

gVisor is a sandboxing tool used for LLM-generated code, sitting between containers for trusted code and stronger isolation for hostile binaries.

**Type:** Tool  
**Mentioned in:** 4 notes

## Notes that mention it

- [[Evergreen Notes/containment-depth-tracks-how-hostile-the-agent-s-code-is|Containment depth tracks how hostile the agent's code is]] — "gVisor for LLM-generated code"
- [[Evergreen Notes/live-internet-evals-need-perimeters-and-an-offline-world-not-just-a-sandbox|Live-internet evals need perimeters and an offline world, not just a sandbox]] — "as OpenAI's red-team agents found in Kata Containers, gVisor, and Moby/Docker syscall filters"
- [[Source Notes/notes-on-how-to-sandbox-ai-agents-in-2026-firecracker-gvisor-runtimes-isolation-strategies|Notes on: How to sandbox AI agents in 2026: Firecracker, gVisor, runtimes & isolation strategies]] — "Level 2 gVisor user-space kernel (stronger, some syscall compatibility issues)"
- [[Source Notes/notes-on-securing-our-frontier-model-training-environment|Notes on: Securing our frontier model training environment]] — "Findings led to patches (Kata Containers, gVisor, Moby/Docker, kernel CVEs)"

## Relations

- proposed by [[Entities/Organization/google|Google]] — "Google built gVisor for Search and Gmail and uses it in the Agent Sandbox on GKE and in Modal" ([[Source Notes/notes-on-how-to-sandbox-ai-agents-in-2026-firecracker-gvisor-runtimes-isolation-strategies|Notes on: How to sandbox AI agents in 2026: Firecracker, gVisor, runtimes & isolation strategies]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
