---
type: "evergreen"
title: "Warm-pool sizing is a bet on traffic you don't control"
created_at: "2026-12-23T02:09:20Z"
updated_at: "2026-12-23T02:09:20Z"
inputs: ["notes-on-the-warm-sandbox-pool-infrastructure-economics-when-every-agent-task-gets-its-own-machine", "workload-shape-picks-the-sandbox-turns-per-turn-decide-pool-vendor-and-snapshot"]
provenance_urls: ["https://tianpan.co/blog/2026/07/02/the-warm-sandbox-pool", "https://www.getqpro.com/blog/sandbox-startup-benchmark-2026", "https://docs.openhands.dev/cookbook/warm-sandbox-pool", "https://dev.to/aiagentengineering/how-to-sandbox-ai-agents-in-2026-firecracker-gvisor-runtimes-isolation-strategies-14pk"]
refutation_status: "untested"
answers_questions: ["What breaks sandbox warm-pool economics when concurrency spikes instead of steady turn-dense traffic?"]
---

# Warm-pool sizing is a bet on traffic you don't control

Agent synthesis

Warm-pool sizing is a bet on traffic you don't control: a burst that outgrows the pool falls through to the cold path, and an oversized pool pays for idle RAM around the clock. In [[notes-on-the-warm-sandbox-pool-infrastructure-economics-when-every-agent-task-gets-its-own-machine|the warm-pool source]], a Firecracker microVM cold boot lands around 110-200ms at the median (p99 past 300ms), a realistic cold environment is tens of seconds, and a memory-snapshot restore lands in single-digit milliseconds, with Lambda SnapStart reporting roughly 3ms at p50. That three-orders-of-magnitude spread is what the pool buys on the fast end.

The bet fails in three directions. Too small, burst traffic falls through to the cold path, and a queue of tasks each waiting 30 seconds is not a latency problem but an outage. Too large, and the fleet keeps machines awake to serve mostly-idle waits; unlike CPU, RAM does not oversubscribe gracefully, so a warm-but-idle pool is nearly pure cost. Too generic, and warmth does not help: a pre-booted Ubuntu image saves about 200ms of kernel boot but not the 40 seconds of npm install that dominates the real start time.

The warm pool works as a fingerprint cache, not a flat pool. The valuable snapshot is a booted VM with the repository's dependency tree already installed, which means keying the cache by environment fingerprint, invalidating when the lockfile changes, retaining by popularity, and ignoring the long tail of environments never worth pre-warming. Suspend/resume pricing, where a parked machine bills like storage instead of compute, makes a large mostly-idle cache affordable.

Turns per turn set the coarse split; concurrency is the fine structure. In [[workload-shape-picks-the-sandbox-turns-per-turn-decide-pool-vendor-and-snapshot|the turns-per-turn evergreen]], the vendor and pool choice follows turn density. The burst-failure mode adds the missing layer: steady turn-dense traffic justifies warmth, while bursty spikes punish both sides of the bet, and the honest fix is snapshot-restore or tolerating the cold path, not a bigger pool. Measure the burst shape and the pool's drain rate, not just the median cold-start number. (see: [[workload-shape-picks-the-sandbox-turns-per-turn-decide-pool-vendor-and-snapshot|turns per turn decide the pool decision]])

## Where it comes from

- [[notes-on-the-warm-sandbox-pool-infrastructure-economics-when-every-agent-task-gets-its-own-machine|The Warm Sandbox Pool: Infrastructure Economics When Every Agent Task Gets Its Own Machine - TianPan.co]]

## What this builds on

- [[workload-shape-picks-the-sandbox-turns-per-turn-decide-pool-vendor-and-snapshot|Workload shape picks the sandbox: turns per turn decide pool, vendor, and snapshot]]
