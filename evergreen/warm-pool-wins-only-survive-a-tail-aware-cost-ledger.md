---
type: "evergreen"
title: "Warm-pool wins only survive a tail-aware cost ledger"
created_at: "2027-01-02T14:05:46Z"
updated_at: "2027-01-02T14:05:46Z"
inputs: ["notes-on-gke-agent-sandbox-rl-sdk-understanding-the-45-claim", "warm-pools-buy-fast-startup-with-idle-sandbox-capacity", "bursts-size-the-pool-on-p99-and-success-rate-not-the-median"]
provenance_urls: ["https://musthave.ai/gke-agent-sandbox-rl-sdk-startup-benchmark/", "https://docs.openhands.dev/cookbook/warm-sandbox-pool", "https://dev.to/aiagentengineering/how-to-sandbox-ai-agents-in-2026-firecracker-gvisor-runtimes-isolation-strategies-14pk", "https://bex.co/blog/2026/10/04/superagent-sandbox-benchmark-cold-start-concurrency", "https://tianpan.co/blog/2026/07/02/the-warm-sandbox-pool", "https://www.getqpro.com/blog/sandbox-startup-benchmark-2026"]
refutation_status: "untested"
answers_questions: ["What decides between warm sandbox pools and custom images or JIT provisioning - where is the crossover point for warm-pool startup wins?"]
---

# Warm-pool wins only survive a tail-aware cost ledger

Agent synthesis

Warm-pool wins only survive when the benchmark separates the tail from the average and the adopter keeps a local cost ledger.

The mechanism is a two-timescale measurement. In [[notes-on-gke-agent-sandbox-rl-sdk-understanding-the-45-claim|the 45x-claim source]], average time to first command moved from 44-85 seconds to 1.1-8.8 seconds, while the 45x headline rests on a different comparison, worst-case waits of 450 seconds versus under 10 seconds, on a ten-node gVisor warm pool with image streaming across 500 SWE-bench and 4,578 R2E images. That is a tail fact under company-reported conditions, not an average claim and not a forecast of end-to-end training speed. A batch that cannot advance until its last environment finishes waits on the slowest member, so inspect the slowest runs alongside the median, and the orchestration design sets how much a startup win moves throughput.

The warm-start mechanics come from [[warm-pools-buy-fast-startup-with-idle-sandbox-capacity|the warm-pool note]]: a warm start removes sandbox boot plus the init script from the wait, so the win pays only conversation start, and the price is idle sandbox capacity that sits between uses. The crossover follows from that trade. The pool pays when bursts keep warm members busy and stops paying when idle warm capacity sits unused; a fast median that hides a low completion rate is the same shape of trap.

The prescription is a local ledger before adoption. Compare a cold baseline, a modest pool, and a larger pool on the same image set and schedule, changing one variable at a time, and record the startup median, a high percentile, the maximum wait, failed environment creation, and successful task completion, with warm CPU time, accelerator idle time, and total elapsed time kept separate. Adopt the SDK only when the ledger shows a repeatable benefit that exceeds the extra running cost and operational complexity, and confirm first that sandbox startup is the actual bottleneck rather than aspiration. Warm capacity is a trade-off, not free speed (see: [[bursts-size-the-pool-on-p99-and-success-rate-not-the-median|the p99 pool note]]).

## Where it comes from

- [[notes-on-gke-agent-sandbox-rl-sdk-understanding-the-45-claim|GKE Agent Sandbox RL SDK: Understanding the 45× Claim]]

## What this builds on

- [[warm-pools-buy-fast-startup-with-idle-sandbox-capacity|Warm pools buy fast startup with idle sandbox capacity]]
- [[bursts-size-the-pool-on-p99-and-success-rate-not-the-median|Bursts size the pool on P99 and success rate, not the median]]
