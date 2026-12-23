---
type: "source-note"
title: "Notes on: Sandbox Warm Pool Sizing for Bursty Agent Workloads"
raw: "sandbox-warm-pool-sizing-for-bursty-agent-workloads"
url: "https://sandboxreview.com/posts/sandbox-warm-pool-sizing-for-bursty-agent-workloads"
created_at: "2026-12-23T09:02:15Z"
updated_at: "2026-12-23T09:02:15Z"
---

# Notes on: Sandbox Warm Pool Sizing for Bursty Agent Workloads

- Source: [[sandbox-warm-pool-sizing-for-bursty-agent-workloads]]
- Link: <https://sandboxreview.com/posts/sandbox-warm-pool-sizing-for-bursty-agent-workloads>

## What it says

Tomás Echeverría's 2026-09-18 piece argues that warm pool sizing is an engineering discipline built on four measurable inputs (burst shape, provisioning latency, sandbox cost per unit, drain rate), not a one-time knob. Bursty agent traffic, fan-out from one user request into dozens of parallel sandboxes, and the 2025-08 Lambda billing change (cold-start init billed at invocation-duration rates) make sizing a cost argument, not just a latency one. Warm, cold, and on-demand tiers split the load, isolation level sets the cold-start floor, and observability at p99 closes the loop.

## Claims drawn from this source

- **Warm pool sizing rests on four measurable inputs: burst shape, provisioning latency, sandbox cost per unit, and drain rate.** The piece argues burst shape must come from production traces (p50/p90/p99 concurrency at the sandbox level, not the user-request level, because one request fans out into dozen parallel sandboxes), provisioning latency is measured as claim-to-ready time per agent type, sandbox cost per unit shows always-on warm members cost full compute while suspended members cost a fraction, and drain rate is how fast agents eat through the pre-provisioned pool during a burst.
- **The AWS 2025-08 Lambda billing change makes cold-start cost real for bursty workloads.** Cold-start initialization is now charged at invocation-duration rates, which raises per-cold-start cost specifically for the bursty, spiky traffic agents generate. The piece ties pool sizing to both the latency win and this cost argument.
- **Isolation level sets the cold-start floor that pool tuning cannot move.** Heavy isolation (gVisor user-space kernel, Firecracker microVMs with 125ms boot and <5MiB overhead, confidential computing) buys stronger guarantees but raises the cold-start floor; a microVM-backed warm pool buys back the 125ms floor on every allocation, which is a fixed cost the pool absorbs rather than a number that shrinks with smarter reconciliation.
- **Statefulness breaks naive sizing models.** Agent sandboxes carry filesystem and memory state forward across a task; a pool member holding that state is not interchangeable with an ephemeral one. Blaxel's resume path (under 25ms with full state) only works because the platform was built around that resume path from day one rather than retrofitted onto a stateless container model.
- **Pool sizing is a feedback loop, not a one-time calculation.** Warm Pool Efficiency (ratio of allocations served from warm vs cold start) is the clearest health signal; claim-to-ready latency must be logged per agent type; metrics must be measured at p99 because average-based alarms miss burst-induced degradation; and the available-vs-desired replica gap, when it widens, is the sign that burst-shape assumptions are wrong or the drain rate is running hot.
- **GKE Agent Sandbox warm pools handle 300 allocations per second per cluster, 90% inside 200ms.** The piece quotes GKE Agent Sandbox's warm pool as a benchmark for what fast enough looks like at scale, and notes a large burst can drain even a deep pool in seconds at that rate.
- **Tiered pools split warm, cold, and on-demand layers.** The warm tier holds fully provisioned sandboxes sized to absorb the p99 burst with zero cold starts; the cold tier holds suspended VMs that replenish the warm tier at a fraction of the cost; the on-demand tier is a safety valve touched only after both are exhausted. The warm/cold ratio hinges on how fast a suspended member promotes to warm; if promotion takes under a second, the warm tier can stay shallow.
- **Deterministic teardown is the security property warm pools must preserve.** A pre-provisioned sandbox that is not torn down deterministically carries residual state from whoever used it last. Isolation, resource limits, capability scoping, auditability, and deterministic teardown all have to hold on every reuse, not just at boot.
