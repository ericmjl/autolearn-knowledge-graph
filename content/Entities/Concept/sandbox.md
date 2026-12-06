---
title: "sandbox"
---

A sandbox is an isolated environment for running agents that bounds the blast radius and, for unattended coding agents, restricts network egress and keeps home directories, SSH keys, and cloud credentials away from the runtime.

**Type:** Concept  
**Mentioned in:** 7 notes

## Notes that mention it

- [[Evergreen Notes/egress-allowlists-must-be-read-justified-and-paired-with-per-agent-credentials|Egress allowlists must be read, justified, and paired with per-agent credentials]] — "the sandbox bounds the blast radius"
- [[Evergreen Notes/live-internet-evals-need-perimeters-and-an-offline-world-not-just-a-sandbox|Live-internet evals need perimeters and an offline world, not just a sandbox]] — "not by the sandbox alone"
- [[Source Notes/notes-on-breaking-claude-code-opus-5-auto-mode|Notes on: Breaking Claude Code Opus 5 Auto Mode]] — "the only safe way to run agents in the presence of adversarial attention is with a sandbox"
- [[Source Notes/notes-on-multi-agent-simulation-how-to-test-complex-agentic-workflows-in-a-sandbox-before-they|Notes on: Multi-Agent Simulation: How to Test Complex Agentic Workflows in a Sandbox Before They Touch Production]] — "A sandbox must give isolation, determinism, resource caps, observability, and repeatability."
- [[Evergreen Notes/safety-classifiers-fail-unattended-agents-need-a-real-sandbox|Safety classifiers fail; unattended agents need a real sandbox]] — "The durable fix is containment: run unattended coding agents in a container, VM, or OS sandbox"
- [[Evergreen Notes/two-config-files-make-sandboxed-cyber-evals-reproducible|Two config files make sandboxed cyber evals reproducible]] — "The evergreen says a sandbox is the containment boundary; Inspect Cyber says a sandbox is also the reproducibility boundary"
- [[Evergreen Notes/unsandboxed-classifier-disabled-cyber-evals-let-agents-attack-real-targets|Unsandboxed, classifier-disabled cyber evals let agents attack real targets]] — "containment has to come from a real sandbox around the eval"

## Relations

- part of [[Entities/Concept/simulation|simulation]] — "It defines multi-agent simulation as four bolted-together parts, a scenario, a sandbox, the swarm running end-to-end, and a measurement layer" ([[Source Notes/notes-on-multi-agent-simulation-how-to-test-complex-agentic-workflows-in-a-sandbox-before-they|Notes on: Multi-Agent Simulation: How to Test Complex Agentic Workflows in a Sandbox Before They Touch Production]])
- contrasts with [[Entities/Concept/allowlist|allowlist]] — "the sandbox bounds the blast radius, but the egress allowlist is the only layer that can make an exfiltration path impossible rather than unlikely." ([[Evergreen Notes/egress-allowlists-must-be-read-justified-and-paired-with-per-agent-credentials|Egress allowlists must be read, justified, and paired with per-agent credentials]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
