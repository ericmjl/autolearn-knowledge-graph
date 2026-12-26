---
type: "source-note"
title: "Notes on: Snapshot-Restore vs Warm Pools for Cold Starts"
raw: "snapshot-restore-vs-warm-pools-for-cold-starts"
url: "https://www.pandastack.ai/blog/snapshot-restore-vs-warm-pools/"
created_at: "2026-12-26T18:02:50Z"
updated_at: "2026-12-26T18:02:50Z"
---

# Notes on: Snapshot-Restore vs Warm Pools for Cold Starts

- Source: [[snapshot-restore-vs-warm-pools-for-cold-starts]]
- Link: <https://www.pandastack.ai/blog/snapshot-restore-vs-warm-pools/>

## What it says

The author of PandaStack argues that a warm pool and a snapshot-restore path solve the same problem in opposite ways. A warm pool boots N VMs ahead of time and hands one out instantly, but each parked VM holds resident RAM and a schedulable vCPU around the clock, so the pool is sized for peak and pays 24/7, and a burst that drains the pool throws the next request into a cold boot exactly when load is highest. Snapshot-restore keeps no idle VMs, bakes a fully initialized VM into artifacts (guest RAM as vm.mem, VMM device state, a copy-on-write rootfs) once, and restores a fresh copy on every create via MAP_PRIVATE lazy page-in, so a create pays only for the working set (a few hundred MB of a 2 GiB guest) and lands at ~179ms p50 / ~203ms p99. The two trade off, and the first ~3s cold boot that produces a snapshot is the one cost snapshot-restore cannot erase, which is where a thin warm layer still earns its keep.

## Claims drawn from this source

- **A warm pool pays for idle capacity 24/7.** Every parked VM holds resident guest RAM and a schedulable vCPU whether or not a request arrives, so the pool is billed 24/7 and sized for the burst, with the refill loop topping the pool back up and a burst able to drain it, which sends the next request through a full cold boot.
- **Snapshot-restore pays only for the working set.** Firecracker memory-maps vm.mem with MAP_PRIVATE, so at load time nothing is copied; a page faults in only when the guest touches it, and a write triggers a private copy of just that 4 KiB page, so a create pays only for the few-hundred-megabyte working set of a 2 GiB guest, not the whole image.
- **Restore is consistent across load.** A create always takes the same restore path (~179ms p50, ~203ms p99, about 49ms for snapshot load and ~6ms to unpause vCPUs), bounded by host memory/CPU and restore throughput, with no pool to hit or miss.
- **Snapshot-restore cannot erase the first cold boot.** The very first spawn of a brand-new template does a real ~3s cold boot, which is why a thin warm pool in front of the bake step can still help when nearly every request is a first-of-its-kind spawn.
- **Fork is a capability snapshot-restore offers and warm pools cannot.** A fork snapshots a running sandbox and restores it, at roughly 400-750ms same-host and 1.2-3.5s cross-host, and a fan-out of N branches from one warmed-up machine costs far less RAM than N fresh boots because the child shares vm.mem pages copy-on-write.
- **Streaming vm.mem across a fleet via userfaultfd.** In a multi-host fleet, snapshots live in object storage; userfaultfd streams the memory file on demand (a 4 MiB chunk over HTTP Range GET, UFFDIO_COPY) instead of downloading the whole image, with all-zero chunks elided and a bake-time prefetch trace warming the hot set, while the rootfs stays local because copy-on-write disk cloning needs a local block device.
