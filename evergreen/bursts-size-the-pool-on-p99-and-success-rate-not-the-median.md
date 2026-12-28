---
type: "evergreen"
title: "Bursts size the pool on P99 and success rate, not the median"
created_at: "2026-12-28T07:03:35Z"
updated_at: "2026-12-28T07:03:35Z"
inputs: ["notes-on-0-27s-at-37-what-the-august-sandbox-burst-benchmark-really-says-about-cold-start-claims", "warm-pool-sizing-is-a-bet-on-traffic-you-don-t-control"]
provenance_urls: ["https://bex.co/blog/2026/10/04/superagent-sandbox-benchmark-cold-start-concurrency", "https://tianpan.co/blog/2026/07/02/the-warm-sandbox-pool", "https://www.getqpro.com/blog/sandbox-startup-benchmark-2026", "https://docs.openhands.dev/cookbook/warm-sandbox-pool", "https://dev.to/aiagentengineering/how-to-sandbox-ai-agents-in-2026-firecracker-gvisor-runtimes-isolation-strategies-14pk"]
refutation_status: "untested"
answers_questions: ["When bursts outgrow a warm pool, should tasks fall back to cold path or route to a different pool vendor?"]
---

# Bursts size the pool on P99 and success rate, not the median

Agent synthesis

Bursts break the pool, not the median. A cold-start median is a warm-path number, and the pool behind it is a capacity bet.

According to [[notes-on-0-27s-at-37-what-the-august-sandbox-burst-benchmark-really-says-about-cold-start-claims|the burst source]], Daytona posts a 0.27-second median in the August 100-way burst yet completed only 37 of 100 attempts, while E2B's 1.61-second median with a 1.81s P99 completed all 100. Runloop's 0.89s median sits 10ms below Modal's 0.88s, but Runloop's P95 (3.27s) runs 3.3x Modal's (1.00s), and no provider's P99 fits a one-second per-tool-call budget. The isolation layer explains the shapes: Firecracker microVMs pay a near-constant resume cost and every launch completes, gVisor compresses to a tight tail with all 100 completions, and the 0.27s container-pool row is a warm pool exhausted, the fast path exists and there is not enough of it.

The same vendor reports four incomparable numbers depending on the sequence: sub-90ms on the pricing page, 0.10s sequential on the leaderboard, roughly 2.1s sequential from an independent harness, and 0.27s at 37% under burst. An agent-experience benchmark inverts the speed order too, ranking Daytona fifth on usefulness to a coding agent and picking E2B for general coding, Modal for execution-heavy work, and Freestyle for pauseable full Linux VMs. In [[warm-pool-sizing-is-a-bet-on-traffic-you-don-t-control|the warm-pool-sizing evergreen]], burst failure is the third direction of the bet; [[notes-on-0-27s-at-37-what-the-august-sandbox-burst-benchmark-really-says-about-cold-start-claims|the new source]] shows it lands in the success rate and the P99, not the median, and the reviewer of any cold-start slide must ask where it stops the clock, at what concurrency, and with how much of the fleet completing.

Size the pool for the fleet's actual burst factor, alert on pool depletion, publish sequential and concurrent series with P95 and P99, and stop quoting a median without its success rate. A per-tool-call sandbox create cannot sit inside a one-second interaction loop on any measured platform.

## Where it comes from

- [[notes-on-0-27s-at-37-what-the-august-sandbox-burst-benchmark-really-says-about-cold-start-claims|0.27s at 37%: What the August Sandbox Burst Benchmark Really Says About Cold-Start Claims]]

## What this builds on

- [[warm-pool-sizing-is-a-bet-on-traffic-you-don-t-control|Warm-pool sizing is a bet on traffic you don't control]]
