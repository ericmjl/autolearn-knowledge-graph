---
type: "source-note"
title: "Notes on: GKE Agent Sandbox RL SDK: Understanding the 45× Claim"
raw: "gke-agent-sandbox-rl-sdk-understanding-the-45-claim"
url: "https://musthave.ai/gke-agent-sandbox-rl-sdk-startup-benchmark/"
created_at: "2027-01-02T14:01:39Z"
updated_at: "2027-01-02T14:01:39Z"
---

# Notes on: GKE Agent Sandbox RL SDK: Understanding the 45× Claim

- Source: [[gke-agent-sandbox-rl-sdk-understanding-the-45-claim]]
- Link: <https://musthave.ai/gke-agent-sandbox-rl-sdk-startup-benchmark/>

## What it says

The author reads Google's September 29 Agent Sandbox SDK announcement for RL workloads as an infrastructure change rather than a capability jump, and separates the average time-to-first-command gain from the 45x tail-latency headline: average waits fall from 44-85 seconds to 1.1-8.8 seconds, while the 45x headline comes from worst-case waits dropping from roughly 450 seconds to under 10 seconds on a ten-node gVisor warm pool with image streaming and 500 SWE-bench plus 4,578 R2E images. The article warns that those conditions are not reproduced outside Google's report, that batch completion can still be gated by the slowest environment, that warm capacity is a cost trade-off, and that adopters should run a local cost ledger (median, high percentile, max wait, failures, successes, warm CPU, accelerator idle, total elapsed) before adopting.

## Claims drawn from this source

- **The SDK is RL infrastructure, not a 45x capability jump.** Google announced general availability on September 29 of an RL-optimized Agent Sandbox SDK with integrations including Gymnasium, NeMo Gym and OpenHands; the article stresses it is infrastructure for agentic reinforcement-learning workloads, not a new model or a claim that an agent becomes 45 times more capable.
- **Average and tail measurements answer different questions.** In Google's reported tests, average time to first command moved from 44-85 seconds to 1.1-8.8 seconds; the 45x headline comes from a different comparison, a worst-case wait of 450 seconds versus less than 10 seconds, and the author says average and tail should not be combined into one universal speed claim.
- **The headline rests on specific, company-reported conditions.** Google used a ten-node gVisor warm pool with image streaming, testing 500 SWE-bench images and 4,578 R2E images; the result is company-reported and has not been reproduced, and does not establish an equivalent improvement in end-to-end training time, task success, or total cost across clusters.
- **Batch completion can still be gated by the slowest environment.** A batch that cannot advance until its last environment finishes means a better average helps but one long wait can still determine when the batch completes; the author recommends inspecting the slowest runs as well as the median, and noting that a different orchestration design where work proceeds independently would shrink the same startup improvement's effect on throughput.
- **Warm capacity is a trade-off, not free speed.** A ready environment reduces startup delay but maintaining that readiness consumes resources; the article recommends measuring CPU and background cost alongside accelerator idle time, and warns that bursty workloads may leave idle warm capacity unused between runs while steady traffic can leave requests waiting on a pool too small.
- **Change one variable at a time.** The author recommends comparing a cold baseline, a modest pool, and a larger pool using the same images and task schedule, changing one variable at a time so the result has an explanation.
- **Check underlying feature requirements before adopting.** Google's concept documentation lists version and runtime requirements, with preview or regional limits on some underlying snapshot features; an SDK announcement does not make every supporting component generally available, so the exact cluster version, isolation runtime, and feature combination should be checked before preparing a tutorial or production plan.
- **A useful local benchmark has a cost ledger.** The author's benchmark records startup median, a high percentile, the maximum wait, failed environment creation, and successful task completion, and separately warm CPU time, accelerator idle time, and total elapsed time, with enough repetitions to expose slow starts, keeping the same image set, concurrency, and success criteria across variants; the SDK is adopted only when those measurements show a repeatable benefit that exceeds the extra running cost and operational complexity, and a low-volume application should first establish that sandbox startup is actually its bottleneck.
