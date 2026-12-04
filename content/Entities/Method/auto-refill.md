---
title: "Auto-refill"
---

Auto-refill is a warm-pool mechanism that keeps the target size below a refill threshold (default 2) and stops after MAX_FAILURES consecutive failures, so a broken init script cannot silently spawn sandboxes forever.

**Type:** Method  
**Mentioned in:** 1 note

## Notes that mention it

- [[Evergreen Notes/warm-pools-buy-fast-startup-with-idle-sandbox-capacity|Warm pools buy fast startup with idle sandbox capacity]] — "Auto-refill keeps the target size below a refill threshold (default 2) and stops after MAX_FAILURES consecutive failures"

## Relations

- depends on [[Entities/Concept/max_failures|MAX_FAILURES]] — "Auto-refill keeps the target size below a refill threshold (default 2) and stops after MAX_FAILURES consecutive failures" ([[Evergreen Notes/warm-pools-buy-fast-startup-with-idle-sandbox-capacity|Warm pools buy fast startup with idle sandbox capacity]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
