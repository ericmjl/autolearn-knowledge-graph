---
title: "MAX_FAILURES"
---

MAX_FAILURES is a limit on consecutive failures after which auto-refill stops, so a broken init script cannot silently spawn sandboxes forever.

**Type:** Concept  
**Mentioned in:** 1 note

## Notes that mention it

- [[Evergreen Notes/warm-pools-buy-fast-startup-with-idle-sandbox-capacity|Warm pools buy fast startup with idle sandbox capacity]] — "stops after MAX_FAILURES consecutive failures"

## Relations

- depended on by [[Entities/Method/auto-refill|Auto-refill]] — "Auto-refill keeps the target size below a refill threshold (default 2) and stops after MAX_FAILURES consecutive failures" ([[Evergreen Notes/warm-pools-buy-fast-startup-with-idle-sandbox-capacity|Warm pools buy fast startup with idle sandbox capacity]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
