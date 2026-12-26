---
type: "evergreen"
title: "Warm pools hand cold starts back at the burst peak"
created_at: "2026-12-26T18:10:59Z"
updated_at: "2026-12-26T18:10:59Z"
inputs: ["notes-on-snapshot-restore-vs-warm-pools-for-cold-starts", "workload-shape-picks-the-sandbox-turns-per-turn-decide-pool-vendor-and-snapshot"]
provenance_urls: ["https://www.pandastack.ai/blog/snapshot-restore-vs-warm-pools/", "https://www.getqpro.com/blog/sandbox-startup-benchmark-2026", "https://docs.openhands.dev/cookbook/warm-sandbox-pool", "https://dev.to/aiagentengineering/how-to-sandbox-ai-agents-in-2026-firecracker-gvisor-runtimes-isolation-strategies-14pk"]
refutation_status: "untested"
answers_questions: ["Does the workload-shape sandbox rule hold for sparse bursty workloads with long-running jobs, and how do warm pools interact with snapshot caches there?"]
---

# Warm pools hand cold starts back at the burst peak

Agent synthesis

A sparse, bursty agent workload should be shaped by what happens when the burst drains, not by a headline cold-start number. A warm pool hands out a near-instant VM only up to its provisioned size; the request that finds the pool empty falls through to a full cold boot exactly when load is highest, while the idle pool bills peak-sized capacity for the rest of the day. Snapshot-restore keeps no idle VMs at all: a guest is baked once, and every create restores a fresh copy, so the same create path serves an idle host and a loaded host alike, with idle cost rounding to zero.

In [[notes-on-snapshot-restore-vs-warm-pools-for-cold-starts|the PandaStack source note]], the burst asymmetry is explicit: the first spawn of a brand-new template is a real ~3s cold boot, which is the one cost snapshot-restore cannot erase and the one place a thin warm layer still earns its keep, while every later create takes a ~179ms p50 / ~203ms p99 restore bounded by host memory and restore throughput, not by a pre-sized pool. Fork descends from the same restore primitive: snapshot a specific running sandbox and restore it, roughly 400-750ms same-host and 1.2-3.5s cross-host, with a fan-out of N branches sharing the parent's copy-on-write memory, a capability a warm pool cannot offer at all.

In [[workload-shape-picks-the-sandbox-turns-per-turn-decide-pool-vendor-and-snapshot|the workload-shape note]], the per-turn arithmetic is the filter: dense turns justify pools and low-latency vendors, while execution-dominated sparse bursts waste the idle pool in favor of snapshot-restore. The sparse case sharpens the filter further: the workload that fires once a minute and then waits on a long job never sits in the drain-risk zone in steady state, but the hour it fires looks exactly like a burst, so a pool sized for average traffic fails precisely when the job starts rather than when the average looks worst. A pool sized for average traffic pays for that hour and misses the drain, while a snapshot-restore fleet answers the burst with the same path as the idle hour.

Pick snapshot-restore as the steady-state create path, reserve the warm pool for the template-bake step and for a fixed known-ahead set, and report retained capacity under a burst drill rather than the headline startup time.

## Where it comes from

- [[notes-on-snapshot-restore-vs-warm-pools-for-cold-starts|Snapshot-Restore vs Warm Pools for Cold Starts]]

## What this builds on

- [[workload-shape-picks-the-sandbox-turns-per-turn-decide-pool-vendor-and-snapshot|Workload shape picks the sandbox: turns per turn decide pool, vendor, and snapshot]]
