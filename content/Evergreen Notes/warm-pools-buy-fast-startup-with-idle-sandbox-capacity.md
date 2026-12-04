---
type: "evergreen"
title: "Warm pools buy fast startup with idle sandbox capacity"
created_at: "2026-12-04T17:03:40Z"
updated_at: "2026-12-04T17:03:40Z"
inputs: ["notes-on-warm-sandbox-pool-openhands-docs", "notes-on-how-to-sandbox-ai-agents-in-2026-firecracker-gvisor-runtimes-isolation-strategies"]
provenance_urls: ["https://docs.openhands.dev/cookbook/warm-sandbox-pool", "https://dev.to/aiagentengineering/how-to-sandbox-ai-agents-in-2026-firecracker-gvisor-runtimes-isolation-strategies-14pk"]
refutation_status: "untested"
answers_questions: ["What does the warm-pool and CNI/networking overhead look like in real Firecracker/microVM fleets, and what warm-pool sizing rules do teams use?"]
created: "2026-12-04T17:03:40Z"
date: "2026-12-04"
---
Agent synthesis

Warm pools buy fast startup with idle sandbox capacity. OpenHands keeps a pool of pre-initialized sandboxes (default 3), pre-installs dependencies, and late-binds conversations so users wait only for conversation start, not boot or init. The pool removes sandbox boot plus the init script from the wait: a cold start costs conversation start plus warm-up, a warm start only conversation start, so the win scales with the init script and pays off best in the 10-60 second setup range where custom images are too heavy and JIT too slow. The price is idle capacity: pool sandboxes cost idle time between uses, and the docs cut that cost by shrinking the pool, adding idle timeouts (destroy after 30 min unused), or running the pool only at peak hours. Auto-refill keeps the target size below a refill threshold (default 2) and stops after MAX_FAILURES consecutive failures, so a broken init script cannot silently spawn sandboxes forever. That mirrors the containment ladder's operational trap: warm-pool idle cost and image distribution decide whether a microVM fleet actually holds sub-second cold starts, so warm pools are engineering, not frosting (see: containment depth tracks how hostile the agent's code is). Size the pool to predictable conversation volume, set a hard failure budget, and destroy idle sandboxes aggressively.

## Where it comes from

- [[notes-on-warm-sandbox-pool-openhands-docs|Warm Sandbox Pool - OpenHands Docs]]
- [[notes-on-how-to-sandbox-ai-agents-in-2026-firecracker-gvisor-runtimes-isolation-strategies|How to sandbox AI agents in 2026: Firecracker, gVisor, runtimes & isolation strategies]]

## What this builds on

- None yet.

## Entities mentioned

- [[Entities/Concept/cold-start|cold start]] (Concept)
- [[Entities/Concept/containment-ladder|containment ladder]] (Concept)
- [[Entities/Concept/idle-sandbox-capacity|idle sandbox capacity]] (Concept)
- [[Entities/Concept/max_failures|MAX_FAILURES]] (Concept)
- [[Entities/Concept/microvm-fleet|microVM fleet]] (Concept)
- [[Entities/Concept/warm-pools|warm pools]] (Concept)
- [[Entities/Concept/warm-start|warm start]] (Concept)
- [[Entities/Method/auto-refill|Auto-refill]] (Method)
- [[Entities/Method/idle-timeouts|idle timeouts]] (Method)
- [[Entities/Tool/openhands|OpenHands]] (Tool)
