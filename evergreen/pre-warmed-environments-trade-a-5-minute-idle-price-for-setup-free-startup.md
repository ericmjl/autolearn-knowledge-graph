---
type: "evergreen"
title: "Pre-warmed environments trade a 5-minute idle price for setup-free startup"
created_at: "2026-12-08T00:05:18Z"
updated_at: "2026-12-08T00:05:18Z"
inputs: ["notes-on-pre-warm-sandboxes-openai-api", "warm-pools-buy-fast-startup-with-idle-sandbox-capacity"]
provenance_urls: ["https://developers.openai.com/api/docs/guides/agents-api/environments/prewarmed", "https://docs.openhands.dev/cookbook/warm-sandbox-pool", "https://dev.to/aiagentengineering/how-to-sandbox-ai-agents-in-2026-firecracker-gvisor-runtimes-isolation-strategies-14pk"]
refutation_status: "untested"
answers_questions: ["How do warm pools trade idle capacity against fast startup, and what happens when the pool is sized wrong for predictable conversation volume?"]
---

# Pre-warmed environments trade a 5-minute idle price for setup-free startup

Agent synthesis

Pre-warmed environments move setup out of the user wait, and the idle price is a 5-minute unattached expiry, not a standing pool. In [[notes-on-pre-warm-sandboxes-openai-api|the pre-warm source]], a hosted environment is created with packages, files, and setup commands before a session exists, and the session attaches to the ready workspace; the agent waits for conversation start only. That is the same move as in [[warm-pools-buy-fast-startup-with-idle-sandbox-capacity|the warm-pool note]], where fast startup rides on a standing idle price instead of a hard expiry.

Waiting costs standing capacity in a pool (see: [[warm-pools-buy-fast-startup-with-idle-sandbox-capacity|the warm-pool note]]), so the pool shrinks, idle timeouts destroy after 30 minutes, and auto-refill stays below a threshold. Pre-warming prices the same wait differently: the setup is free before attachment, including container usage, but the environment expires after 5 minutes unattached, and reattaching an expired environment is not possible. Retries are safe through idempotency keys: a same-key retry returns the original ID with its current state instead of creating a duplicate, and keys are retained 24 hours.

Sharing changes the arithmetic. One environment serves up to 128 sessions, all sharing files, processes, packages, and configuration, while each session keeps its own conversation history, so workspaces that need separation stay separate. Shared compute stops after a 20-minute idle lifetime from the first attachment; activity in any attached session or through the environment file API extends it, pending work and active turns prevent idle shutdown, and at idle shutdown the environment enters suspended with a checkpoint retained 7 days instead of expiring. A warm pool sized wrong for the arrival pattern pays idle capacity for sessions that never arrive; pre-warming timed wrong pays to re-create environments that expired before they attached.

Predictable arrivals inside the expiry window turn pre-warming into a free startup path, while gaps beyond the 5-minute expiry quietly convert the savings into re-creation work. Match the design to the arrival pattern: pre-warm for short, predictable gaps and share one environment across sessions that tolerate a shared workspace; keep a managed pool for bursty or open-ended arrivals when workspaces must stay separate. Predictability, not the size of the wait, decides which mechanism pays.

## Where it comes from

- [[notes-on-pre-warm-sandboxes-openai-api|Pre-warm sandboxes | OpenAI API]]

## What this builds on

- [[warm-pools-buy-fast-startup-with-idle-sandbox-capacity|Warm pools buy fast startup with idle sandbox capacity]]
