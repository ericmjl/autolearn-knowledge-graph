---
type: "source-note"
title: "Notes on: Multi-Tenant AI Agent Sandboxing on Kubernetes: gVisor, Kata, Warm Pools and Cold-Start Latency"
raw: "multi-tenant-ai-agent-sandboxing-on-kubernetes-gvisor-kata-warm-pools-and-cold-start"
url: "https://aiinfrainterviews.com/blog/kubernetes-agent-sandbox-isolation-warm-pools"
created_at: "2026-12-25T13:02:35Z"
updated_at: "2026-12-25T13:02:35Z"
---

# Notes on: Multi-Tenant AI Agent Sandboxing on Kubernetes: gVisor, Kata, Warm Pools and Cold-Start Latency

- Source: [[multi-tenant-ai-agent-sandboxing-on-kubernetes-gvisor-kata-warm-pools-and-cold-start]]
- Link: <https://aiinfrainterviews.com/blog/kubernetes-agent-sandbox-isolation-warm-pools>

## What it says

Jonas Weber's 2026-12-12 post lays out how platform teams isolate AI coding agents on shared Kubernetes: gVisor for dense fast sandboxes, Kata microVMs for full kernel compatibility, and a pre-warmed pool of clean sandboxes combined with strict egress and quotas. The central sizing argument is burst-driven: a warm pool must absorb the product of peak session arrival rate, replenishment time, and burst multiplier, and sustained excess arrivals drain any finite pool.

## Claims drawn from this source

- **runc containers share the host kernel.** Running untrusted agent code in ordinary runc pods puts arbitrary user code against a shared host Linux kernel; a single kernel bug, broad egress route or leaked service-account token can turn one prompt injection into a multi-tenant cluster breach.
- **gVisor and Kata are complementary isolation tiers.** gVisor (runsc) gives a user-space kernel boundary, dense bin-packing and strong syscall interception for typical Python, Node or Go coding agents; Kata Containers (microVMs via Firecracker or Cloud Hypervisor) is for agents needing a guest Linux kernel, Docker-in-Docker builds or hardware-virtualized isolation.
- **warm pools combine RuntimeClass with a clean pre-warmed sandbox pool.** Production platforms pair RuntimeClass isolation with a pre-warmed sandbox pool (the pattern standardized in kubernetes-sigs/agent-sandbox), hydrating base language runtimes before claiming a warm pod on session start.
- **cold start includes image pull and install cost.** Cold-starting a fresh Kata microVM, pulling a 1.5 GB Python/Node toolchain image and running pip install on every agent turn makes interactive coding feel sluggish; a warm pool removes that from the wait.
- **four design rules keep the pool fast and safe.** Dedicated CPU node pools with taints; zero reuse after execution (bind strictly to one session then destroy permanently); default-deny egress with metadata-endpoint block; hard CPU, memory, PID and disk quotas (pids.max, ephemeral storage limits, wall-clock timeouts).
- **pool sizing is burst-driven, not average-driven.** Size the pool from peak session arrival rate: 8 new sessions per second at peak, a 2-second Kata replacement boot, and a twofold burst consumes 8 x 2 x 2 = 32 clean sandboxes; a 40-pod buffer leaves 8 for that window, at a 2 GiB container limit each.
- **sustained excess arrivals drain any finite pool.** At 8 sessions per second with 2 second replenishment, a twofold burst consumes 32 sandboxes and leaves eight in a 40-pod buffer; sustained excess arrival drains even that.
- **default-deny egress blocks DNS and package downloads too.** A deny-all NetworkPolicy blocks DNS and package downloads as well as private subnets; only tested paths may be added through a controlled proxy.
