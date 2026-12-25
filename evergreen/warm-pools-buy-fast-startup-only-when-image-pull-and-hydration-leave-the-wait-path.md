---
type: "evergreen"
title: "Warm pools buy fast startup only when image pull and hydration leave the wait path"
created_at: "2026-12-25T13:11:42Z"
updated_at: "2026-12-25T13:11:42Z"
inputs: ["notes-on-multi-tenant-ai-agent-sandboxing-on-kubernetes-gvisor-kata-warm-pools-and-cold-start", "warm-pools-buy-fast-startup-with-idle-sandbox-capacity"]
provenance_urls: ["https://aiinfrainterviews.com/blog/kubernetes-agent-sandbox-isolation-warm-pools", "https://docs.openhands.dev/cookbook/warm-sandbox-pool", "https://dev.to/aiagentengineering/how-to-sandbox-ai-agents-in-2026-firecracker-gvisor-runtimes-isolation-strategies-14pk"]
refutation_status: "untested"
answers_questions: ["Do warm-pool startup gains survive when cold-start cost is dominated by image pulls across a fleet rather than init scripts?"]
---

# Warm pools buy fast startup only when image pull and hydration leave the wait path

Agent synthesis

Warm pools buy fast startup only when image pull and dependency hydration leave the wait path. A cold start that re-pulls a 1.5 GB toolchain image and reinstalls packages on every turn keeps interactive coding slow no matter how clean the pool is, and a pre-booted image that still re-pulls the toolchain does not help.

According to [[notes-on-multi-tenant-ai-agent-sandboxing-on-kubernetes-gvisor-kata-warm-pools-and-cold-start|the Kubernetes warm-pool source]], a fresh Kata microVM cold start, a 1.5 GB Python/Node image pull and a pip install on every agent turn is what makes interactive coding sluggish, and the fix is a pre-warmed pool over a RuntimeClass such as gVisor for dense fast Python/JS sandboxes or Kata microVMs for kernel-compatible builds. The pool is sized from burst shape, not from average volume: 8 new sessions per second, a 2 second Kata replacement boot and a twofold burst consumes 8 x 2 x 2 = 32 clean sandboxes, leaving 8 in a 40-pod buffer at the example 2 GiB limit, and sustained excess arrivals drain even that.

The security discipline is what keeps the pool worth its speed. Keep sandboxes zero-reuse: bind one sandbox to a single session and destroy it on exit or idle timeout. Default-deny egress blocks RFC 1918 subnets, the Kubernetes API server IPs and the cloud metadata endpoint at 169.254.169.254, with the service-account token disabled and approved registries routed through an audited proxy. Dedicated CPU node pools with taints keep untrusted sandboxes away from GPU inference, databases and control planes, and hard pids, memory and storage limits plus wall-clock timeouts cap a fork bomb to its own sandbox.

In [[warm-pools-buy-fast-startup-with-idle-sandbox-capacity|the warm-pool note]], the pool is a latency win bought with idle capacity. The image-pull angle sharpens it: the win scales with what the pool removes, and that removal includes the 1.5 GB image pull and the dependency hydration, not only boot and init. Size the pool from the burst, keep every sandbox single-session, and treat image pull and hydration as a fixed input to the pool math, not an afterthought.

## Where it comes from

- [[notes-on-multi-tenant-ai-agent-sandboxing-on-kubernetes-gvisor-kata-warm-pools-and-cold-start|Multi-Tenant AI Agent Sandboxing on Kubernetes: gVisor, Kata, Warm Pools and Cold-Start Latency]]

## What this builds on

- [[warm-pools-buy-fast-startup-with-idle-sandbox-capacity|Warm pools buy fast startup with idle sandbox capacity]]
