---
title: "allowlist"
---

An allowlist is a control that answers where data can go, such as firewalling a container with an allow-list of domains. It says nothing about what the agent could read, so it must run together with identity isolation.

**Type:** Concept  
**Also called:** allow-list  
**Mentioned in:** 2 notes

## Notes that mention it

- [[Evergreen Notes/egress-allowlists-must-be-read-justified-and-paired-with-per-agent-credentials|Egress allowlists must be read, justified, and paired with per-agent credentials]] — "An allowlist answers where data can go, and says nothing about what the agent could read in the first place"
- [[Source Notes/notes-on-agentic-ai-and-security|Notes on: Agentic AI and Security]] — "firewall the container with an allow-list of domains"

## Relations

- contrasts with [[Entities/Concept/sandbox|sandbox]] — "the sandbox bounds the blast radius, but the egress allowlist is the only layer that can make an exfiltration path impossible rather than unlikely." ([[Evergreen Notes/egress-allowlists-must-be-read-justified-and-paired-with-per-agent-credentials|Egress allowlists must be read, justified, and paired with per-agent credentials]])
- depends on [[Entities/Concept/identity-isolation|identity isolation]] — "An allowlist answers where data can go, and says nothing about what the agent could read in the first place, so it has to run together with identity isolation." ([[Evergreen Notes/egress-allowlists-must-be-read-justified-and-paired-with-per-agent-credentials|Egress allowlists must be read, justified, and paired with per-agent credentials]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
