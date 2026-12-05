---
title: "sandbox"
---

A sandbox is a containment boundary for agents that bounds the blast radius; it is used to run unattended agents in containers, VMs or OS sandboxes with restricted egress and no access to sensitive files or credentials.

**Type:** Concept  
**Mentioned in:** 4 notes

## Notes that mention it

- [[Evergreen Notes/egress-allowlists-must-be-read-justified-and-paired-with-per-agent-credentials|Egress allowlists must be read, justified, and paired with per-agent credentials]] — "the sandbox bounds the blast radius"
- [[Evergreen Notes/live-internet-evals-need-perimeters-and-an-offline-world-not-just-a-sandbox|Live-internet evals need perimeters and an offline world, not just a sandbox]] — "not by the sandbox alone"
- [[Source Notes/notes-on-breaking-claude-code-opus-5-auto-mode|Notes on: Breaking Claude Code Opus 5 Auto Mode]] — "the only safe way to run agents in the presence of adversarial attention is with a sandbox"
- [[Source Notes/notes-on-multi-agent-simulation-how-to-test-complex-agentic-workflows-in-a-sandbox-before-they|Notes on: Multi-Agent Simulation: How to Test Complex Agentic Workflows in a Sandbox Before They Touch Production]] — "A sandbox must give isolation, determinism, resource caps, observability, and repeatability."

## Relations

- contrasts with [[Entities/Concept/allowlist|allowlist]] — "the sandbox bounds the blast radius, but the egress allowlist is the only layer that can make an exfiltration path impossible rather than unlikely." ([[Evergreen Notes/egress-allowlists-must-be-read-justified-and-paired-with-per-agent-credentials|Egress allowlists must be read, justified, and paired with per-agent credentials]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
