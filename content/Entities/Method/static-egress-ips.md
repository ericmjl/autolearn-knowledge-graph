---
title: "static egress IPs"
---

Static egress IPs are a network-egress control pattern that provide source identity where downstream firewalls require it, helping close the outbound-call path in unattended sandboxes.

**Type:** Method  
**Mentioned in:** 2 notes

## Notes that mention it

- [[Evergreen Notes/egress-control-is-the-boundary-that-makes-unattended-sandboxes-real|Egress control is the boundary that makes unattended sandboxes real]] — "static egress IPs for source identity where downstream firewalls require them"
- [[Source Notes/notes-on-agent-sandbox-egress-control-outbound-allow-listing-blaxel|Notes on: Agent Sandbox Egress Control & Outbound Allow-Listing \| Blaxel]] — "three complementary egress patterns: domain-level allow-lists at the network layer, static egress IPs for downstream firewalls, and managed-proxy routes that inject credentials server-side."

## Relations

- part of [[Entities/Concept/egress-patterns|egress patterns]] — "three complementary egress patterns: domain-level allow-lists at the network layer, static egress IPs for downstream firewalls, and managed-proxy routes that inject credentials server-side." ([[Source Notes/notes-on-agent-sandbox-egress-control-outbound-allow-listing-blaxel|Notes on: Agent Sandbox Egress Control & Outbound Allow-Listing \| Blaxel]])
- proposed by [[Entities/Organization/blaxel|Blaxel]] — "The Blaxel source measures computer-use agent exfiltration success up to 85% and lays out the patterns that close the path: default-deny domain filtering at the network layer, static egress IPs for source identity where downstream firewalls require them, managed-proxy routes" ([[Evergreen Notes/egress-control-is-the-boundary-that-makes-unattended-sandboxes-real|Egress control is the boundary that makes unattended sandboxes real]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
