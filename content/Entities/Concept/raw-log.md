---
title: "Raw log"
---

A raw log is an append-only record of agent activity, a byproduct of the channel design; reading it directly misses packed state, spoofed records and holes.

**Type:** Concept  
**Mentioned in:** 2 notes

## Notes that mention it

- [[Evergreen Notes/deferred-compression-must-run-off-the-critical-path|Deferred compression must run off the critical path]] — "The fix: a hybrid store, an append-only raw log plus a semantic summary that navigates it."
- [[Evergreen Notes/reconstruction-decodes-the-attacker-s-own-channels-not-the-raw-log|Reconstruction decodes the attacker's own channels, not the raw log]] — "The raw log is a byproduct of that channel design"

## Relations

- contrasts with [[Entities/Method/reconstruction|Reconstruction]] — "Reconstruction decodes the attacker's own channels, not the raw log" ([[Evergreen Notes/reconstruction-decodes-the-attacker-s-own-channels-not-the-raw-log|Reconstruction decodes the attacker's own channels, not the raw log]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
