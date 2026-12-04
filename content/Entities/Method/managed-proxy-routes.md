---
title: "managed-proxy routes"
---

Managed-proxy routes are a pattern that injects credentials server-side so secrets never touch the execution environment, closing the outbound exfiltration path.

**Type:** Method  
**Mentioned in:** 1 note

## Notes that mention it

- [[Evergreen Notes/egress-control-is-the-boundary-that-makes-unattended-sandboxes-real|Egress control is the boundary that makes unattended sandboxes real]] — "managed-proxy routes that inject credentials server-side so secrets never touch the execution environment"

## Relations

- proposed by [[Entities/Organization/blaxel|Blaxel]] — "The Blaxel source measures computer-use agent exfiltration success up to 85% and lays out the patterns that close the path: default-deny domain filtering at the network layer, static egress IPs for source identity where downstream firewalls require them, managed-proxy routes" ([[Evergreen Notes/egress-control-is-the-boundary-that-makes-unattended-sandboxes-real|Egress control is the boundary that makes unattended sandboxes real]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
