---
type: "source-note"
title: "Notes on: Warm Sandbox Pool - OpenHands Docs"
raw: "warm-sandbox-pool-openhands-docs"
url: "https://docs.openhands.dev/cookbook/warm-sandbox-pool"
created_at: "2026-12-04T17:03:33Z"
updated_at: "2026-12-04T17:03:33Z"
created: "2026-12-04T17:03:33Z"
date: "2026-12-04"
---
- Archived full text: [[warm-sandbox-pool-openhands-docs|Full archived text, with credits]]
- Link: <https://docs.openhands.dev/cookbook/warm-sandbox-pool>

## What it says

OpenHands documents a warm sandbox pool as a way to keep a pool of pre-initialized sandboxes (default 3), pre-install dependencies, and late-bind conversations so users wait only for conversation start, not sandbox boot or init. The pool removes sandbox boot plus the init script from the wait; a cold start costs conversation start plus warm-up, a warm start costs only conversation start. Warm pools suit setups in the 10-60 second range, where JIT startup feels too slow and custom images are too heavy. The pool refills in the background below a threshold (default 2), stops refilling after MAX_FAILURES consecutive failures, deletes failed sandboxes immediately, and can be tuned for high resource usage by reducing pool size, adding idle timeouts (destroy after 30 min unused), or running only at peak hours. It is an alternative to custom images, which OpenHands SaaS does not yet support.

## Claims drawn from this source

- **Warm pools remove boot plus init from the user's wait.** The pool of pre-initialized sandboxes late-binds conversations; a cold start costs conversation start plus warm-up, while a warm start costs only conversation start.
- **The pool removes value most when setup takes 10-60 seconds.** The docs say the technique is ideal when setup time is 10-60 seconds: too slow for UX with JIT, too fast to justify custom image complexity.
- **Pool default sizing is small and threshold-based.** POOL_SIZE defaults to 3 and POOL_THRESHOLD defaults to 2: when the ready pool drops below 2, background refill provisions and prepares a new sandbox.
- **Refill stops after consecutive failures.** MAX_FAILURES stops refilling after that many provisioning failures in a row (default 3); a failed sandbox is deleted immediately so a broken init script cannot silently spawn sandboxes forever.
- **Warm pools are the alternative to custom images on SaaS.** Custom images are not yet supported on OpenHands SaaS, so the same API-driven preparation approach serves as a viable alternative.
- **Idle cost is handled by shrinking pools, idle timeouts, or peak-only pooling.** For high resource usage the docs suggest reducing POOL_SIZE, implementing an idle timeout (destroy sandboxes after 30 min unused), or using the pool only at peak hours with JIT as fallback.

## Entities mentioned

- [[Entities/Concept/custom-images|custom images]] (Concept)
- [[Entities/Concept/jit-startup|JIT startup]] (Concept)
- [[Entities/Concept/warm-pools|warm pools]] (Concept)
- [[Entities/Tool/openhands|OpenHands]] (Tool)
- [[Entities/Tool/openhands-saas|OpenHands SaaS]] (Tool)
