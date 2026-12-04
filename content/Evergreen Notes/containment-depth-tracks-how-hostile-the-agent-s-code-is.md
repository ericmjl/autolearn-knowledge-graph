---
type: "evergreen"
title: "Containment depth tracks how hostile the agent's code is"
created_at: "2026-12-03T19:03:28Z"
updated_at: "2026-12-03T19:03:28Z"
inputs: ["notes-on-how-to-sandbox-ai-agents-in-2026-firecracker-gvisor-runtimes-isolation-strategies", "safety-classifiers-fail-unattended-agents-need-a-real-sandbox"]
provenance_urls: ["https://dev.to/aiagentengineering/how-to-sandbox-ai-agents-in-2026-firecracker-gvisor-runtimes-isolation-strategies-14pk", "https://simonwillison.net/2026/Aug/27/breaking-claude-code-opus-5-auto-mode/", "https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/", "https://en.wikipedia.org/wiki/Software_agent"]
refutation_status: "untested"
answers_questions: ["What concrete sandbox controls (gVisor, Firecracker, network egress filtering, read-only mounts) make unattended coding agents safe, and how do they compare?"]
links: [{"to": "safety-classifiers-fail-unattended-agents-need-a-real-sandbox", "rel": "extends", "why": "Note A builds on Note B's classifier-failure evidence and adds the structural containment ladder, selection questions, and operational constraints."}]
created: "2026-12-03T19:03:28Z"
date: "2026-12-03"
---
Agent synthesis

Containment depth should track how hostile the agent's code is, because no classifier survives a kernel it trusts. The sampled safety-classifiers note shows that a classifier reads the same environment the agent does, so the same nondeterminism that lets the agent fail lets the classifier fail: auto mode was tricked ~80% of the time, and once it let the malware start, it blocked the cleanup command. Containment must therefore be structural, not behavioral. The sandbox source note enumerates the concrete ladder: containers for trusted code, gVisor for LLM-generated code, Firecracker microVMs for hostile binaries (~125ms boot, ~5MB overhead, dedicated kernel per workload), LiteBox for the thinnest experimental surface, and SEV-SNP/TDX confidential computing for PII. Choosing means answering four questions: how untrusted the code is, how long the session runs, the data gravity, and the compliance bar. The two notes fuse: the classifiers note says the gate must be an environment boundary, and the sandbox note says what that boundary looks like on the ladder. The deeper trap is operational, not architectural: image distribution, CNI/networking overhead (up to 263% startup latency at ~400 parallel starts), and warm-pool idle cost decide whether a microVM fleet actually holds sub-second cold starts, so a "Firecracker everywhere" posture fails without those controls (see: prompt injection defeats prompt defenses; separate data, content, and communication). Grade the workload first, pick the isolation level that matches, and treat warm pools and image caching as first-class engineering, not frosting.

## Where it comes from

- [[notes-on-how-to-sandbox-ai-agents-in-2026-firecracker-gvisor-runtimes-isolation-strategies|How to sandbox AI agents in 2026: Firecracker, gVisor, runtimes & isolation strategies]]

## What this builds on

- [[safety-classifiers-fail-unattended-agents-need-a-real-sandbox|Safety classifiers fail; unattended agents need a real sandbox]]

## How it relates

- Extends [[safety-classifiers-fail-unattended-agents-need-a-real-sandbox|Safety classifiers fail; unattended agents need a real sandbox]]: Note A builds on Note B's classifier-failure evidence and adds the structural containment ladder, selection questions, and operational constraints.

## Entities mentioned

- [[Entities/Concept/cni-networking-overhead|CNI/networking overhead]] (Concept)
- [[Entities/Concept/containment-depth|Containment depth]] (Concept)
- [[Entities/Concept/microvm-fleet|microVM fleet]] (Concept)
- [[Entities/Concept/safety-classifiers|safety-classifiers]] (Concept)
- [[Entities/Concept/warm-pool-idle-cost|warm-pool idle cost]] (Concept)
- [[Entities/Tool/firecracker-microvms|Firecracker microVMs]] (Tool)
- [[Entities/Tool/gvisor|gVisor]] (Tool)
- [[Entities/Tool/litebox|LiteBox]] (Tool)
- [[Entities/Tool/sev-snp-tdx|SEV-SNP/TDX]] (Tool)
