---
type: "source-note"
title: "Notes on: 0.27s at 37%: What the August Sandbox Burst Benchmark Really Says About Cold-Start Claims"
raw: "0-27s-at-37-what-the-august-sandbox-burst-benchmark-really-says-about-cold-start-claims"
url: "https://bex.co/blog/2026/10/04/superagent-sandbox-benchmark-cold-start-concurrency"
created_at: "2026-12-28T07:01:45Z"
updated_at: "2026-12-28T07:01:45Z"
---

# Notes on: 0.27s at 37%: What the August Sandbox Burst Benchmark Really Says About Cold-Start Claims

- Source: [[0-27s-at-37-what-the-august-sandbox-burst-benchmark-really-says-about-cold-start-claims]]
- Link: <https://bex.co/blog/2026/10/04/superagent-sandbox-benchmark-cold-start-concurrency>

## What it says

Dora Noda writes that the August 21, 2026 ComputeSDK burst benchmark — 100 concurrent creates of one sandbox provider type per row from a 4 vCPU host in Northern Virginia, timed from create() to first successful command — rewards fast paths that fail under load. The fastest median, Daytona at 0.27 seconds, succeeded only 37 of 100 attempts; the row with the 1.61-second median, E2B, completed all 100. Medians hide tails: Runloop's 0.89s median with a 3.27s P95 sits 10ms off Modal's 0.88s median while running 3.3x over a one-second per-tool-call budget at the P95, and no provider's P99 fits a one-second budget. The same vendor flips between four different numbers depending on sequence and harness: Daytona advertises sub-90ms, scored 0.10s sequential on the leaderboard, ~2.1s sequential from an independent harness, and 0.27s at 37% under burst. A second witness, Superagent's agent-experience benchmark (an AI coding agent named Sol live-testing ten providers on August 27, 2026), inverts the speed order: Daytona ranks fifth on usefulness to an actual agent with 'highest maintenance' noted, and the verdict picks E2B for general coding, Modal for execution-heavy tasks, and Freestyle for pauseable full Linux VMs. A four-question decoder (concurrency, where the clock stops, region and image pinning, where the success rate and tail live) and a four-checkpoint harness (create, first command, dependencies, task result, 100 sequential then 100 concurrent) are the recommended lens for any cold-start slide; self-hosted pools should restore snapshots (~125ms class, NumaVM March 2026) and size for burst factor with pool-depletion alerts.

## Claims drawn from this source

- **Fastest median under burst is often a capacity number, not a latency number.** Daytona posts a 0.27-second median in the August burst run but completed only 37 of 100 attempts; a median reached on a third of calls is a capacity number, not a latency number.
- **E2B's 1.61s median with 1.81s P99 is the Firecracker shape: every launch completes.** Every sandbox pays a real microVM-resume cost, but it is nearly constant and all 100 launches complete, unlike the 0.27s container-pool row.
- **Modal is the gVisor-plus-warm-pool shape: cheap resume, tight tail, all 100 completions.** Modal posts an 0.88s median compressing to a 1.08s P99, all 100 completions.
- **Segmenting by isolation technology explains the divergence.** E2B builds on Firecracker microVMs, Modal on gVisor, Daytona on an open-source container runtime; each row reads as an architecture expressing itself.
- **Medians and P95/P99 can rank providers in opposite orders.** Runloop's median (0.89s) and Modal's (0.88s) differ by 10ms but Runloop's P95 (3.27s) is 3.3x Modal's (1.00s); at a one-second budget no provider's P99 fits, not even Modal's 1.08s.
- **The same vendor reports four incomparable numbers under different sequences.** Daytona: sub-90ms on the pricing page, 0.10s sequential on the leaderboard, ~2.1s sequential from an independent March 2026 harness, 0.27s at 37% under burst.
- **The agent-experience benchmark inverts the burst speed order.** Sol live-tested ten providers on August 27, 2026; Daytona ranks fifth on usefulness with 'highest maintenance' noted, and the verdict picks E2B for general coding, Modal for execution-heavy tasks, and Freestyle for pauseable full Linux VMs.
- **A four-question decoder and a four-checkpoint harness are the recommended lens.** Ask at what concurrency, where the clock stops, whether region and image are pinned, and where the success rate and tail live; time create, first command, dependencies, and task result separately, 100 sequential then 100 concurrent, and publish TTI and task time separately.
- **Self-hosted pools should size for the actual burst factor and alert on pool depletion.** Snapshot restore (~125ms bare-to-restore class, ~27ms self-hostable P50) is the mechanism; the 37% row is a warm pool being exhausted, and pool-depletion alerting is the first dashboard metric a pool owner needs.
