---
type: "evergreen"
title: "Workload shape picks the sandbox: turns per turn decide pool, vendor, and snapshot"
created_at: "2026-12-15T21:07:03Z"
updated_at: "2026-12-15T21:07:03Z"
inputs: ["notes-on-sandbox-cold-start-bake-off-daytona-e2b-modal-vercel-cloudflare-april-2026", "warm-pools-buy-fast-startup-with-idle-sandbox-capacity"]
provenance_urls: ["https://www.getqpro.com/blog/sandbox-startup-benchmark-2026", "https://docs.openhands.dev/cookbook/warm-sandbox-pool", "https://dev.to/aiagentengineering/how-to-sandbox-ai-agents-in-2026-firecracker-gvisor-runtimes-isolation-strategies-14pk"]
refutation_status: "untested"
answers_questions: ["How do operators choose sandbox pool size and idle timeout given idle-capacity cost, and what do warm pools trade against snapshot/restore microVM startup?"]
---

# Workload shape picks the sandbox: turns per turn decide pool, vendor, and snapshot

Agent synthesis

Warm pools and snapshot caches cut sandbox cold starts, but the real decision is the workload's turn structure, not the vendor's headline cold-start number. A 100ms spin-up costs about a second of perceived latency per chat turn when an agent makes ten tool calls per turn, so latency-bound agents with dense turns justify the idle-pool gymnastics; agents that make one call per minute can sit idle and pay on demand.

[[notes-on-sandbox-cold-start-bake-off-daytona-e2b-modal-vercel-cloudflare-april-2026|The cold-start bake-off]] splits the April 2026 vendors into two camps: Daytona, E2B and Cloudflare bet on microsecond-to-low-ms cold start (Daytona 27-90ms, E2B 150ms, Cloudflare sub-50ms globally), while Modal and Vercel bet execution duration matters more. The benchmark also warns that every vendor's documented cold start can drop well below 100ms with snapshot caches and pre-warmed pools under predictable traffic, and that end-user latency is sandbox cold start plus 30-100ms API round trip plus another 50-200ms if the sandbox fetches dependencies.

[[warm-pools-buy-fast-startup-with-idle-sandbox-capacity|The warm-pools note]] frames the pool as buying fast startup with idle capacity: the win scales with the init script and pays off in the 10-60 second setup range, and the pool pays idle time between uses. The cold-start bake-off adds the missing layer: the same trade exists at the vendor level, because a Daytona/E2B/Cloudflare pick buys 27-150ms spin-up at the cost of higher base rates, while a Modal/Vercel pick buys cheap execution at the cost of thousands of milliseconds of spin-up. Both sides of the fence shrink by the same engineering, warm pools and snapshot caches, so the honest choice is workload-shaped, not vendor-shaped.

Combine the two inputs and the pick becomes a small arithmetic: estimate turns per user per hour, the spin-up the vendor charges, and the idle footprint that pool costs. If turns are dense and the latency budget is under 500ms, the pool and the low-latency vendor both pay. If execution dominates (GPU inference, jobs over 30s), the idle pool is pure waste and snapshot-restore or a plain cold start wins. Pick the sandbox once, with an abstraction layer from day one, because tool definitions and file-system assumptions make mid-product switches painful.

## Where it comes from

- [[notes-on-sandbox-cold-start-bake-off-daytona-e2b-modal-vercel-cloudflare-april-2026|Sandbox Cold Start Bake-Off: Daytona, E2B, Modal, Vercel, Cloudflare — April 2026]]

## What this builds on

- [[warm-pools-buy-fast-startup-with-idle-sandbox-capacity|Warm pools buy fast startup with idle sandbox capacity]]
