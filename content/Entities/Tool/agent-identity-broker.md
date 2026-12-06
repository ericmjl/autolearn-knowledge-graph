---
title: "Agent Identity Broker"
---

The Agent Identity Broker is a tool that mints short-lived, task-scoped credentials at dispatch encoding who the agent is, who it acts for, and the task, bound to a harness proof key so a leaked token cannot be replayed.

**Type:** Tool  
**Mentioned in:** 2 notes

## Notes that mention it

- [[Source Notes/notes-on-the-agent-access-model|Notes on: The Agent Access Model]] — "The Agent Identity Broker issues a credential at dispatch encoding who the agent is, who it acts for, and the task"
- [[Evergreen Notes/short-lived-task-scoped-credentials-beat-standing-keys-at-the-tool-boundary|Short-lived task-scoped credentials beat standing keys at the tool boundary]] — "an Agent Identity Broker mints a credential at dispatch that expires with the task"

## Relations

- proposed by [[Entities/Organization/cloudflare|Cloudflare]] — "The Cloudflare source builds the mechanism: an Agent Identity Broker mints a credential at dispatch" ([[Evergreen Notes/short-lived-task-scoped-credentials-beat-standing-keys-at-the-tool-boundary|Short-lived task-scoped credentials beat standing keys at the tool boundary]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
