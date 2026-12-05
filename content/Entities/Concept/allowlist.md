---
title: "allowlist"
---

An allowlist is a control that answers where data can go, such as firewalling a container with an allow-list of domains. It says nothing about what the agent could read, so it must run together with identity isolation.

**Type:** Concept  
**Also called:** allow-list  
**Mentioned in:** 3 notes

## Notes that mention it

- [[Evergreen Notes/egress-allowlists-must-be-read-justified-and-paired-with-per-agent-credentials|Egress allowlists must be read, justified, and paired with per-agent credentials]] — "An allowlist answers where data can go, and says nothing about what the agent could read in the first place"
- [[Source Notes/notes-on-agentic-ai-and-security|Notes on: Agentic AI and Security]] — "firewall the container with an allow-list of domains"
- [[Source Notes/notes-on-what-your-agent-sandbox-can-reach-by-default-workos|Notes on: What your agent sandbox can reach by default — WorkOS]] — "An allowlist answers where data can go but not what the agent could read"

## Relations

- contrasts with [[Entities/Concept/sandbox|sandbox]] — "the sandbox bounds the blast radius, but the egress allowlist is the only layer that can make an exfiltration path impossible rather than unlikely." ([[Evergreen Notes/egress-allowlists-must-be-read-justified-and-paired-with-per-agent-credentials|Egress allowlists must be read, justified, and paired with per-agent credentials]])
- depends on [[Entities/Concept/identity-isolation|identity isolation]] — "An allowlist answers where data can go, and says nothing about what the agent could read in the first place, so it has to run together with identity isolation." ([[Evergreen Notes/egress-allowlists-must-be-read-justified-and-paired-with-per-agent-credentials|Egress allowlists must be read, justified, and paired with per-agent credentials]])
- depends on [[Entities/Concept/per-agent-credentials|per-agent credentials]] — "An allowlist answers where data can go but not what the agent could read; pairing it with per-agent credentials and a default-deny tool map bounds the blast radius of a successful injection." ([[Source Notes/notes-on-what-your-agent-sandbox-can-reach-by-default-workos|Notes on: What your agent sandbox can reach by default — WorkOS]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
