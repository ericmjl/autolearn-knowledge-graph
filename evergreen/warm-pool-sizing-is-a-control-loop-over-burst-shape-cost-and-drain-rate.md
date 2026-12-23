---
type: "evergreen"
title: "Warm pool sizing is a control loop over burst shape, cost, and drain rate"
created_at: "2026-12-23T09:09:15Z"
updated_at: "2026-12-23T09:09:15Z"
inputs: ["notes-on-sandbox-warm-pool-sizing-for-bursty-agent-workloads", "warm-pool-sizing-is-a-bet-on-traffic-you-don-t-control", "workload-shape-picks-the-sandbox-turns-per-turn-decide-pool-vendor-and-snapshot"]
provenance_urls: ["https://sandboxreview.com/posts/sandbox-warm-pool-sizing-for-bursty-agent-workloads", "https://tianpan.co/blog/2026/07/02/the-warm-sandbox-pool", "https://www.getqpro.com/blog/sandbox-startup-benchmark-2026", "https://docs.openhands.dev/cookbook/warm-sandbox-pool", "https://dev.to/aiagentengineering/how-to-sandbox-ai-agents-in-2026-firecracker-gvisor-runtimes-isolation-strategies-14pk"]
refutation_status: "untested"
answers_questions: ["How do sandbox warm pools behave when turns per hour fluctuate sharply, e.g. bursty batch jobs interleaved with chat?"]
---

# Warm pool sizing is a control loop over burst shape, cost, and drain rate

Agent synthesis

Warm pool sizing is a control loop over four measurable inputs, not a one-time headcount. Burst shape, provisioning latency, sandbox cost per unit, and drain rate decide the pool, and the loop closes through observability, not a sizing chart.

The burst must be read at the sandbox level from production traces, because one user request fans out into dozens of parallel sandbox claims, and the p99 of that distribution is where the capacity pressure sits. Blending agent types into one average hides whichever type burns through the pool fastest, and that type is usually the source of the cold starts. The AWS Lambda billing change billed cold-start initialization at invocation-duration rates, which makes the drain-rate question a cost question as much as a latency one.

In [[notes-on-sandbox-warm-pool-sizing-for-bursty-agent-workloads|the burst-sizing source]], provisioning latency is measured as claim-to-ready time per agent type; GKE Agent Sandbox's warm pool handles 300 allocations per second per cluster with 90% inside 200ms, so a large burst can drain even a deep pool in seconds. Isolation tier sets the floor this pool cannot move: Firecracker microVMs boot in 125ms with under 5 MiB overhead, and only a warm pool buys that floor back on every allocation. Statefulness is the other trap: a pool member holding filesystem and memory state is not interchangeable with an ephemeral one, so Blaxel resumes with full state in under 25ms only because the platform was built around the resume path from day one.

The warm/cold/on-demand split is where the arithmetic lands. The warm tier is sized to absorb the p99 burst with zero cold starts; the cold tier holds suspended VMs that replenish warm at a fraction of the cost; the on-demand tier serves as a safety valve. If a suspended member promotes to warm in under a second, the warm tier stays shallow; if promotion is slower, the warm tier needs depth to cover the gap. Steady turn-dense traffic justifies this stack, but bursty traffic punishes the bet in both directions: too small and the burst falls through to the cold path, too large and the pool pays for idle RAM around the clock (see: [[warm-pool-sizing-is-a-bet-on-traffic-you-don-t-control|a bet on traffic the operator does not control]]). Turns per turn set the coarse split; concurrency is the fine structure (see: [[workload-shape-picks-the-sandbox-turns-per-turn-decide-pool-vendor-and-snapshot|turns per turn decide the pool decision]]).

The loop closes through warm pool efficiency, the ratio of allocations served from the warm pool versus cold starts, logged at p99 per agent type. When available drops below desired, the gap widening over time says the burst-shape assumptions are wrong or the drain rate is running hot; the fix is to find where p99 claim-to-ready latency crosses the acceptable threshold and set the next pool depth from that crossing and the observed drain rate. The controller is a dial, not a constant: --sandbox-concurrent-workers raised too high makes pod churn compete with agent traffic, so raise it gradually while watching churn metrics. Deterministic teardown at every reuse, not just at boot, is the security property that keeps the pool worth its speed. Measure bursts at the sandbox level, keep the warm tier shallow when promotion is fast, and treat pool depth as a per-planning-cycle output, not a setting.

## Where it comes from

- [[notes-on-sandbox-warm-pool-sizing-for-bursty-agent-workloads|Sandbox Warm Pool Sizing for Bursty Agent Workloads]]

## What this builds on

- [[warm-pool-sizing-is-a-bet-on-traffic-you-don-t-control|Warm-pool sizing is a bet on traffic you don't control]]
- [[workload-shape-picks-the-sandbox-turns-per-turn-decide-pool-vendor-and-snapshot|Workload shape picks the sandbox: turns per turn decide pool, vendor, and snapshot]]
