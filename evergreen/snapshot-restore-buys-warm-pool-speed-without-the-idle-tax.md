---
type: "evergreen"
title: "Snapshot-restore buys warm-pool speed without the idle tax"
created_at: "2026-12-15T23:10:56Z"
updated_at: "2026-12-15T23:10:56Z"
inputs: ["notes-on-microvm-snapshotting-warm-starts-no-warm-pool", "warm-pools-buy-fast-startup-with-idle-sandbox-capacity"]
provenance_urls: ["https://www.pandastack.ai/blog/microvm-snapshotting-warm-starts/", "https://docs.openhands.dev/cookbook/warm-sandbox-pool", "https://dev.to/aiagentengineering/how-to-sandbox-ai-agents-in-2026-firecracker-gvisor-runtimes-isolation-strategies-14pk"]
refutation_status: "untested"
answers_questions: ["How should trust levels in a sandboxed agent be priced: what are the concrete operational overheads of a microVM fleet (warm pools, image distribution, CNI latency) and how do they compare against the cost of a trusted single-agent sandbox?"]
---

# Snapshot-restore buys warm-pool speed without the idle tax

Agent synthesis

Snapshot-restore buys warm-pool-class startup without the standing idle bill. A warm pool pays for N machines' worth of RAM and CPU continuously, whether a request arrives or not; a snapshot-restore fleet boots and initializes one guest once, freezes it to disk, and pays only for sandboxes that exist.

The frozen machine holds three artifacts, according to [[notes-on-microvm-snapshotting-warm-starts-no-warm-pool|the PandaStack source note]]: the guest's physical RAM as vm.mem, the VMM's device and CPU state as vm.state, and the rootfs as a copy-on-write image (XFS reflink or dm-snapshot). Restore skips every boot phase: firmware, kernel decompression, device enumeration, userspace startup. It is closer to "map a memory file and unpause the vCPUs" than to "start a computer". On PandaStack the snapshot-load step is about 49ms and unpausing the vCPUs about 6ms, so a create lands at a 179ms p50 and roughly a 203ms p99, against about 3s for a genuine cold boot.

Two details make the economics work. MAP_PRIVATE memory-maps vm.mem lazily: nothing is copied at load time, a read fault maps a 4 KiB page straight from the file, a write fault copies just that one page, and identical read-only pages shared across many guests stay in the host page cache. userfaultfd extends the same on-demand page-in to object storage, so a host can restore a template it never held locally. The rootfs stays local, because copy-on-write disk cloning needs a local block device. A fleet that spawns many sandboxes per minute pays for the working set it touches, not for a full image, and same-template sandboxes share RAM, so resident cost stays sublinear.

That is the direct counterweight to [[warm-pools-buy-fast-startup-with-idle-sandbox-capacity|the warm-pools note]], where the win from a pool scales with the init script and pays off best in the 10-60 second setup range. Snapshot-restore changes the trade for fleets whose turns are dense: the bill stops tracking a peak-sized idle pool and starts tracking real usage. The one-time ~3s bake of a fresh template amortizes across every later restore. Cold-boot rarely, restore constantly; reserve the warm pool for same-host dense bursts where a pre-baked restore does not fit, and do not let a peak-sized idle pool absorb the whole fleet.

## Where it comes from

- [[notes-on-microvm-snapshotting-warm-starts-no-warm-pool|microVM Snapshotting: Warm Starts, No Warm Pool]]

## What this builds on

- [[warm-pools-buy-fast-startup-with-idle-sandbox-capacity|Warm pools buy fast startup with idle sandbox capacity]]
