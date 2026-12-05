---
title: "Indirect prompt injection"
---

Indirect prompt injection is a failure mode in which adversarial content reaches the model, the model interprets it as an instruction, and the generated code makes an outbound call that sends data outside the perimeter.

**Type:** Concept  
**Mentioned in:** 1 note

## Notes that mention it

- [[Source Notes/notes-on-agent-sandbox-egress-control-outbound-allow-listing-blaxel|Notes on: Agent Sandbox Egress Control & Outbound Allow-Listing \| Blaxel]] — "Indirect prompt injection is a short path to exfiltration."

## Relations

- measured by [[Entities/Metric/exfiltration-success-rates|exfiltration success rates]] — "Indirect prompt injection is a short path to exfiltration. Adversarial content reaches the model, the model interprets it as an instruction, and the generated code makes an outbound call that sends data outside the perimeter; experiments on computer-use agents measured end-to-end exfiltration success rates up to 85%, consistent across multiple programming languages." ([[Source Notes/notes-on-agent-sandbox-egress-control-outbound-allow-listing-blaxel|Notes on: Agent Sandbox Egress Control & Outbound Allow-Listing \| Blaxel]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
